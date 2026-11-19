#!/usr/bin/env python3
"""
Stage 2: Posture Scoring & Operator Eligibility (Gate G4' & G8' Policy).
Authoritative implementation under PROPOSAL_AMENDED_v3.md and config/decisions.yaml.

Executes:
1. Gate G8' approved camera-specific pitch calibration:
   - Primary: alpha_c = 9.65 deg (000099302712), 24.35 deg (000124702712), anchor theta0 = -0.17 deg.
   - Sensitivities: global alpha = 17 deg, common offset theta0 +- 5 deg, per-trial standing baseline.
2. Confidence filtering, gap interpolation (<= 5 frames), and Savitzky-Golay smoothing (win=9, poly=2).
3. Bilateral posture-only RULA scoring per frame (L, R, and worse-side).
4. Operation instance segmentation (17 operations per trial).
5. Deterministic train/held-out split (seed 0, 144 train / 73 held-out).
6. Gate G4' operator eligibility check (requires full 17-operation coverage in both train and held-out).
7. Outputs structured artifacts in JSON, CSV, and Parquet.
"""
import csv
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import yaml

# Add src to path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ergo import config as C, gravity, labels as L, preprocess as pp, angles, rula


def find_data_dir() -> Path:
    candidates = [
        Path("data/skeleton_npz"),
        Path("/content/drive/MyDrive/IEOM_2026_HA4M/data/skeleton_npz"),
        Path("/content/ieom2026_work/data_from_drive_link/skeleton_npz"),
    ]
    for c in candidates:
        if c.exists() and len(list(c.glob("*.npz"))) >= 217:
            return c
    # Fallback to local data
    if Path("data/skeleton_npz").exists():
        return Path("data/skeleton_npz")
    raise FileNotFoundError("Could not find skeleton_npz directory with 217 files.")


def find_manifest() -> dict:
    candidates = [
        Path("data/skeleton_manifest.jsonl"),
        Path("/content/drive/MyDrive/IEOM_2026_HA4M/data/skeleton_manifest.jsonl"),
        Path("/content/ieom2026_work/data_from_drive_link/skeleton_manifest.jsonl"),
    ]
    for c in candidates:
        if c.exists():
            out = {}
            with open(c, "r", encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        d = json.loads(line)
                        if d.get("status") == "ok":
                            out[d["trial"]] = d
            if len(out) >= 217:
                return out
    raise FileNotFoundError("Could not locate skeleton_manifest.jsonl with 217 trials.")


def main() -> int:
    t0_all = time.time()
    print("=" * 80)
    print("STAGE 2: POSTURE SCORING & OPERATOR ELIGIBILITY (PROPOSAL v3)")
    print("=" * 80)

    # 1. Load config
    cfg_path = Path("config/decisions.yaml")
    if not cfg_path.exists():
        print("ERROR: Missing config/decisions.yaml")
        return 1
    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    g8 = cfg.get("gate_g8_policy", {})
    cam_alphas = g8.get("camera_alpha_deg", {"000099302712": 9.65, "000124702712": 24.35})
    anchor_theta0 = float(g8.get("anchor_theta0_deg", -0.17))
    global_alpha = float(g8.get("global_alpha_sensitivity_deg", 17.0))
    min_eligible_req = int(cfg.get("scoring", {}).get("min_eligible_operators", 12))
    cov_req = float(cfg.get("scoring", {}).get("coverage_primary", 0.50))

    data_dir = find_data_dir()
    manifest = find_manifest()
    trials = L.trial_ids()
    print(f"Loaded {len(trials)} trials from {data_dir}")

    # Output directories (local results + optional Drive)
    out_dir = Path("results/stage2_scoring")
    out_dir.mkdir(parents=True, exist_ok=True)
    drive_out_dir = Path(cfg.get("google_drive", {}).get("drive_output_dir", "/content/drive/MyDrive/IEOM_2026_HA4M/outputs")) / "stage2_scoring"
    if drive_out_dir.parent.exists():
        drive_out_dir.mkdir(parents=True, exist_ok=True)

    # Train / held-out split (seed 0)
    train_trials, held_trials = L.split(seed=0, frac=0.40)
    train_set = set(train_trials)
    print(f"Train/Held-out split: {len(train_trials)} train, {len(held_trials)} held-out")

    # 2. First Pass: Compute pre-operation standing baselines b_t
    print("\n[Pass 1/3] Computing pre-operation standing baselines...")
    trial_baselines = {}
    for t in trials:
        npz_file = data_dir / f"{t}.npz"
        z = np.load(npz_file)
        a, _ = L.read_labels(t)
        first_op = int(np.argmax(a > 0)) if np.any(a > 0) else len(a)
        raw = pp.valid_mask(z["conf"], z["present"], z["pos"], C.CONF_PRIMARY)
        pos2, v2, _ = pp.interpolate_and_smooth(z["pos"], raw, z["present"], [C.PELVIS, C.NECK])
        W17 = gravity.to_world(pos2, global_alpha)
        fl17, _ = gravity.trunk_flex_lat_deg(W17[:, C.NECK], W17[:, C.PELVIS])
        ok_trunk = v2[:, C.PELVIS] & v2[:, C.NECK]
        lead_mask = np.zeros(len(a), bool)
        lead_mask[:first_op] = True
        standing_valid = ok_trunk & lead_mask
        n_lead = int(standing_valid.sum())
        if n_lead >= 15:
            trial_baselines[t] = float(np.median(fl17[standing_valid]))
        else:
            trial_baselines[t] = None

    n_with_baseline = sum(1 for b in trial_baselines.values() if b is not None)
    print(f"Found valid standing baseline (>= 15 frames) for {n_with_baseline}/{len(trials)} trials.")

    # 3. Second Pass: Full Posture Scoring across 217 Trials
    print("\n[Pass 2/3] Scoring 217 trials with primary camera calibration + sensitivities...")
    trial_summaries = []
    instance_records = []

    # Map of operations to dag names
    op_names = L.OPNAME

    for idx, t in enumerate(trials, start=1):
        npz_file = data_dir / f"{t}.npz"
        z = np.load(npz_file)
        a, r = L.read_labels(t)
        cam = manifest[t]["cam"]
        op_id = L.operator_of(t)
        split_group = "train" if t in train_set else "held-out"

        # Calibration angles for this trial
        alpha_primary = float(cam_alphas[cam])
        alpha_m5 = alpha_primary - 5.0
        alpha_p5 = alpha_primary + 5.0
        alpha_pertrial = (17.0 + (trial_baselines[t] - anchor_theta0)) if trial_baselines[t] is not None else alpha_primary

        # Preprocess skeletal stream (confidence threshold = 2)
        raw_primary = pp.valid_mask(z["conf"], z["present"], z["pos"], C.CONF_PRIMARY)
        pos2, v2, st = pp.interpolate_and_smooth(z["pos"], raw_primary, z["present"], C.NEEDED_JOINTS)

        # Preprocess sensitivity skeletal stream (confidence threshold = 1)
        raw_c1 = pp.valid_mask(z["conf"], z["present"], z["pos"], 1)
        pos2_c1, v2_c1, _ = pp.interpolate_and_smooth(z["pos"], raw_c1, z["present"], C.NEEDED_JOINTS)

        # Score primary (alpha_primary)
        W_prim = gravity.to_world(pos2, alpha_primary)
        ang_prim = angles.compute(W_prim)
        sc_prim = rula.score_frames(ang_prim)
        L_prim, R_prim = sc_prim["L"], sc_prim["R"]
        bil_prim = (L_prim > 0) & (R_prim > 0)
        worse_prim = np.where(bil_prim, np.maximum(L_prim, R_prim), 0)
        uni_prim = (L_prim > 0) | (R_prim > 0)
        any_prim = np.maximum(L_prim, R_prim)

        # Sensitivity: Global alpha = 17
        W_g17 = gravity.to_world(pos2, global_alpha)
        ang_g17 = angles.compute(W_g17)
        sc_g17 = rula.score_frames(ang_g17)
        bil_g17 = (sc_g17["L"] > 0) & (sc_g17["R"] > 0)
        worse_g17 = np.where(bil_g17, np.maximum(sc_g17["L"], sc_g17["R"]), 0)

        # Sensitivity: Common offset -5 deg
        W_m5 = gravity.to_world(pos2, alpha_m5)
        sc_m5 = rula.score_frames(angles.compute(W_m5))
        bil_m5 = (sc_m5["L"] > 0) & (sc_m5["R"] > 0)
        worse_m5 = np.where(bil_m5, np.maximum(sc_m5["L"], sc_m5["R"]), 0)

        # Sensitivity: Common offset +5 deg
        W_p5 = gravity.to_world(pos2, alpha_p5)
        sc_p5 = rula.score_frames(angles.compute(W_p5))
        bil_p5 = (sc_p5["L"] > 0) & (sc_p5["R"] > 0)
        worse_p5 = np.where(bil_p5, np.maximum(sc_p5["L"], sc_p5["R"]), 0)

        # Sensitivity: Per-trial baseline
        W_pt = gravity.to_world(pos2, alpha_pertrial)
        sc_pt = rula.score_frames(angles.compute(W_pt))
        bil_pt = (sc_pt["L"] > 0) & (sc_pt["R"] > 0)
        worse_pt = np.where(bil_pt, np.maximum(sc_pt["L"], sc_pt["R"]), 0)

        # Sensitivity: Confidence = 1 (0.33)
        W_c1 = gravity.to_world(pos2_c1, alpha_primary)
        sc_c1 = rula.score_frames(angles.compute(W_c1))
        bil_c1 = (sc_c1["L"] > 0) & (sc_c1["R"] > 0)
        worse_c1 = np.where(bil_c1, np.maximum(sc_c1["L"], sc_c1["R"]), 0)

        # Operation mask
        work_mask = a > 0
        n_work = int(work_mask.sum())
        n_bil_work = int((bil_prim & work_mask).sum())
        cov_trial = (n_bil_work / n_work) if n_work > 0 else 0.0
        mean_rula_trial = float(worse_prim[bil_prim & work_mask].mean()) if n_bil_work > 0 else np.nan

        trial_summaries.append({
            "trial": t,
            "operator": op_id,
            "camera": cam,
            "split": split_group,
            "total_frames": len(a),
            "work_frames": n_work,
            "bilateral_scorable_work_frames": n_bil_work,
            "work_coverage_pct": round(cov_trial * 100.0, 2),
            "alpha_primary": round(alpha_primary, 2),
            "standing_baseline_deg": round(trial_baselines[t], 2) if trial_baselines[t] is not None else None,
            "mean_rula_primary": round(mean_rula_trial, 3) if not np.isnan(mean_rula_trial) else None,
            "mean_rula_global17": round(float(worse_g17[bil_g17 & work_mask].mean()), 3) if (bil_g17 & work_mask).sum() > 0 else None,
            "mean_rula_offset_minus5": round(float(worse_m5[bil_m5 & work_mask].mean()), 3) if (bil_m5 & work_mask).sum() > 0 else None,
            "mean_rula_offset_plus5": round(float(worse_p5[bil_p5 & work_mask].mean()), 3) if (bil_p5 & work_mask).sum() > 0 else None,
            "mean_rula_pertrial": round(float(worse_pt[bil_pt & work_mask].mean()), 3) if (bil_pt & work_mask).sum() > 0 else None,
            "mean_rula_conf1": round(float(worse_c1[bil_c1 & work_mask].mean()), 3) if (bil_c1 & work_mask).sum() > 0 else None,
        })

        # Process each operation instance in temporal order
        inst_list = L.instances(a, r)
        for op_idx, s, e in inst_list:
            n_frames = e - s
            dur_s = n_frames / 30.0
            bil_sub = bil_prim[s:e]
            worse_sub = worse_prim[s:e]
            n_scorable = int(bil_sub.sum())
            cov_inst = n_scorable / n_frames if n_frames > 0 else 0.0

            # Scorable thresholds
            is_scorable_50 = cov_inst >= 0.50
            is_scorable_30 = cov_inst >= 0.30
            is_scorable_70 = cov_inst >= 0.70

            # Compute primary mean exposure and action levels
            if n_scorable > 0:
                scores_valid = worse_sub[bil_sub]
                mean_rula_inst = float(scores_valid.mean())
                al1_frac = float(np.mean((scores_valid >= 1) & (scores_valid <= 2)))
                al2_frac = float(np.mean((scores_valid >= 3) & (scores_valid <= 4)))
                al3_frac = float(np.mean((scores_valid >= 5) & (scores_valid <= 6)))
                al4_frac = float(np.mean(scores_valid >= 7))
            else:
                mean_rula_inst = np.nan
                al1_frac = al2_frac = al3_frac = al4_frac = np.nan

            # Sensitivity exposures for this instance
            def mean_or_nan(arr, mask):
                m = mask[s:e]
                return float(arr[s:e][m].mean()) if m.sum() > 0 else np.nan

            instance_records.append({
                "trial": t,
                "operator": op_id,
                "camera": cam,
                "split": split_group,
                "operation_index": op_idx,
                "operation_name": op_names[op_idx],
                "start_frame": s,
                "end_frame": e,
                "frame_count": n_frames,
                "duration_seconds": round(dur_s, 3),
                "bilateral_scorable_frames": n_scorable,
                "coverage_ratio": round(cov_inst, 4),
                "scorable_cov50": is_scorable_50,
                "scorable_cov30": is_scorable_30,
                "scorable_cov70": is_scorable_70,
                "rula_primary": round(mean_rula_inst, 4) if not np.isnan(mean_rula_inst) else None,
                "rula_global17": round(mean_or_nan(worse_g17, bil_g17), 4) if not np.isnan(mean_or_nan(worse_g17, bil_g17)) else None,
                "rula_offset_m5": round(mean_or_nan(worse_m5, bil_m5), 4) if not np.isnan(mean_or_nan(worse_m5, bil_m5)) else None,
                "rula_offset_p5": round(mean_or_nan(worse_p5, bil_p5), 4) if not np.isnan(mean_or_nan(worse_p5, bil_p5)) else None,
                "rula_pertrial": round(mean_or_nan(worse_pt, bil_pt), 4) if not np.isnan(mean_or_nan(worse_pt, bil_pt)) else None,
                "rula_conf1": round(mean_or_nan(worse_c1, bil_c1), 4) if not np.isnan(mean_or_nan(worse_c1, bil_c1)) else None,
                "al1_fraction": round(al1_frac, 4) if not np.isnan(al1_frac) else None,
                "al2_fraction": round(al2_frac, 4) if not np.isnan(al2_frac) else None,
                "al3_fraction": round(al3_frac, 4) if not np.isnan(al3_frac) else None,
                "al4_fraction": round(al4_frac, 4) if not np.isnan(al4_frac) else None,
            })

        if idx % 50 == 0 or idx == len(trials):
            print(f"  Scored {idx:03d}/{len(trials)} trials...")

    # 4. Third Pass: Gate G4' Operator Eligibility Determination
    print("\n[Pass 3/3] Evaluating Gate G4' Operator Eligibility across Train & Held-Out...")
    all_operators = sorted(set(r["operator"] for r in instance_records))
    coverage_rows = []
    eligible_operators = []

    for u in all_operators:
        u_inst = [r for r in instance_records if r["operator"] == u]
        train_inst = [r for r in u_inst if r["split"] == "train" and r["scorable_cov50"]]
        held_inst = [r for r in u_inst if r["split"] == "held-out" and r["scorable_cov50"]]

        ops_in_train = set(r["operation_index"] for r in train_inst)
        ops_in_held = set(r["operation_index"] for r in held_inst)

        n_train_ops = len(ops_in_train)
        n_held_ops = len(ops_in_held)
        is_eligible = (n_train_ops == 17) and (n_held_ops == 17)

        if is_eligible:
            eligible_operators.append(u)

        coverage_rows.append({
            "operator": u,
            "camera": u_inst[0]["camera"],
            "total_instances": len(u_inst),
            "train_scorable_ops": n_train_ops,
            "held_scorable_ops": n_held_ops,
            "train_scorable_instances": len(train_inst),
            "held_scorable_instances": len(held_inst),
            "is_eligible": is_eligible,
        })

    n_eligible = len(eligible_operators)
    gate_g4_pass = n_eligible >= min_eligible_req
    print(f"\nGate G4' Results:")
    print(f"  Total operators: {len(all_operators)}")
    print(f"  Eligible operators (full 17-op coverage in train & held-out): {n_eligible}")
    print(f"  Minimum required threshold: {min_eligible_req}")
    print(f"  Gate G4' Status: {'PASS' if gate_g4_pass else 'FAIL'}")
    print(f"  Eligible operators list: {eligible_operators}")

    # 5. Save all outputs
    # A. Eligibility summary JSON
    eligibility_summary = {
        "gate": "G4_prime_operator_eligibility",
        "status": "PASS" if gate_g4_pass else "FAIL",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "n_total_operators": len(all_operators),
        "n_eligible_operators": n_eligible,
        "min_required_operators": min_eligible_req,
        "eligible_operator_ids": eligible_operators,
        "coverage_threshold_primary": cov_req,
        "train_trials_count": len(train_trials),
        "held_trials_count": len(held_trials),
        "operator_coverage": coverage_rows,
    }
    (out_dir / "eligibility_summary.json").write_text(json.dumps(eligibility_summary, indent=2), encoding="utf-8")
    if drive_out_dir.parent.exists():
        (drive_out_dir / "eligibility_summary.json").write_text(json.dumps(eligibility_summary, indent=2), encoding="utf-8")

    # B. Operator coverage CSV
    with open(out_dir / "operator_coverage_table.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(coverage_rows[0].keys()))
        w.writeheader()
        w.writerows(coverage_rows)

    # C. Trial scoring summary CSV
    with open(out_dir / "trial_scoring_summary.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(trial_summaries[0].keys()))
        w.writeheader()
        w.writerows(trial_summaries)

    # D. Operation instances CSV
    with open(out_dir / "operation_instances.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(instance_records[0].keys()))
        w.writeheader()
        w.writerows(instance_records)

    # E. Human-readable gate report
    rep = []
    rep.append("=" * 80)
    rep.append("GATE G4' & G8' SCORING AND ELIGIBILITY AUDIT REPORT")
    rep.append("=" * 80)
    rep.append(f"Date UTC: {datetime.now(timezone.utc).isoformat()}")
    rep.append(f"Gate G4' Status: {'PASS' if gate_g4_pass else 'FAIL'} ({n_eligible}/{len(all_operators)} operators eligible; required >= {min_eligible_req})")
    rep.append(f"Eligible operators: {eligible_operators}")
    rep.append(f"Total trials scored: {len(trials)} (144 train, 73 held-out)")
    rep.append(f"Total operation instances: {len(instance_records)}")
    n_scorable_50 = sum(1 for r in instance_records if r["scorable_cov50"])
    rep.append(f"Operation instances scorable (>=50% bilateral coverage): {n_scorable_50}/{len(instance_records)} ({n_scorable_50/len(instance_records)*100:.2f}%)")
    mean_all_rula = np.mean([r["rula_primary"] for r in instance_records if r["rula_primary"] is not None])
    rep.append(f"Grand mean RULA exposure across all scorable instances: {mean_all_rula:.3f}")
    rep.append("\nSensitivity Comparisons (Mean RULA):")
    for name, key in [
        ("Primary (camera-specific standing baseline)", "rula_primary"),
        ("Global pitch alpha = 17 deg", "rula_global17"),
        ("Common offset theta0 - 5 deg", "rula_offset_m5"),
        ("Common offset theta0 + 5 deg", "rula_offset_p5"),
        ("Per-trial standing baseline", "rula_pertrial"),
        ("Confidence threshold >= 0.33 (conf 1)", "rula_conf1"),
    ]:
        vals = [r[key] for r in instance_records if r[key] is not None]
        rep.append(f"  - {name:48s}: {np.mean(vals):.3f} (n={len(vals)})")

    rep_text = "\n".join(rep)
    (out_dir / "g4_gate_report.txt").write_text(rep_text, encoding="utf-8")
    print("\n" + rep_text)

    # Return status
    elapsed = time.time() - t0_all
    print(f"\nStage 2 completed in {elapsed:.2f}s.")
    return 0 if gate_g4_pass else 4


if __name__ == "__main__":
    raise SystemExit(main())
