"""Gravity-INDEPENDENT coverage diagnostics (run because G8' failed and scoring was therefore stopped).
Joint availability = confidence valid-mask + gap rule (<=5 frames, never across absent/ambiguous frames) for the joints each RULA side needs.
This is NOT a posture score and NOT an eligibility determination: with G8' failed the trunk term is not established.
Outputs: stage2/joint_coverage.csv, stage2/availability_by_trial.csv, stage2/availability_by_operator.csv, stage2/joint_availability_report.txt
Run: python -I -X utf8 src/02_joint_availability.py
"""
import csv, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ergo import config as C, labels as L, preprocess as pp

ROOT = "E:/ieom"
NAMES = "PELVIS SPINE_NAVAL SPINE_CHEST NECK CLAVICLE_LEFT SHOULDER_LEFT ELBOW_LEFT WRIST_LEFT HAND_LEFT HANDTIP_LEFT THUMB_LEFT CLAVICLE_RIGHT SHOULDER_RIGHT ELBOW_RIGHT WRIST_RIGHT HAND_RIGHT HANDTIP_RIGHT THUMB_RIGHT HIP_LEFT KNEE_LEFT ANKLE_LEFT FOOT_LEFT HIP_RIGHT KNEE_RIGHT ANKLE_RIGHT FOOT_RIGHT HEAD NOSE EYE_LEFT EAR_LEFT EYE_RIGHT EAR_RIGHT".split()
man = {}
for l in open(ROOT + "/data/skeleton_manifest.jsonl"):
    d = json.loads(l)
    if d.get("status") == "ok":
        man[d["trial"]] = d
GB = [C.PELVIS, C.NECK, C.HEAD, C.SHOULDER["L"], C.SHOULDER["R"], C.HIP["L"], C.HIP["R"], C.EAR["L"], C.EAR["R"]]
ARM = {s: [C.SHOULDER[s], C.ELBOW[s], C.WRIST[s], C.HANDTIP[s]] for s in "LR"}
train, held = L.split(0)
trainset = set(train)
trials = L.trial_ids()


def analyse(thr):
    rows, joint_acc = [], {j: np.zeros(4) for j in C.NEEDED_JOINTS}      # [frames, raw valid, valid after gap rule, present]
    inst = {}                                                              # trial -> list of (op, bilateral fraction, n frames)
    for t in trials:
        z = np.load("%s/data/skeleton_npz/%s.npz" % (ROOT, t))
        a, r = L.read_labels(t)
        raw = pp.valid_mask(z["conf"], z["present"], z["pos"], thr)
        pos2, v2, st = pp.interpolate_and_smooth(z["pos"], raw, z["present"], C.NEEDED_JOINTS)
        B = v2[:, GB].all(1)
        Lok, Rok = B & v2[:, ARM["L"]].all(1), B & v2[:, ARM["R"]].all(1)
        opf = a > 0
        n = int(opf.sum())
        bil, uni_L, uni_R = Lok & Rok, Lok & ~Rok, Rok & ~Lok
        none = ~(Lok | Rok)
        for j in C.NEEDED_JOINTS:
            joint_acc[j] += [n, int((raw[:, j] & opf).sum()), int((v2[:, j] & opf).sum()), int((z["present"] & opf).sum())]
        rows.append(dict(trial=t, operator=L.operator_of(t), camera=man[t]["cam"], split="train" if t in trainset else "held-out",
                         op_frames=n, absent_op_frames=int((~z["present"] & opf).sum()),
                         bilateral_pct=100 * (bil & opf).sum() / n, unilateral_L_pct=100 * (uni_L & opf).sum() / n,
                         unilateral_R_pct=100 * (uni_R & opf).sum() / n, unscorable_pct=100 * (none & opf).sum() / n,
                         groupB_pct=100 * (B & opf).sum() / n))
        inst[t] = [(op, float(bil[s:e].mean()), e - s) for op, s, e in L.instances(a, r)]
    return rows, joint_acc, inst


def eligibility(inst, frac=0.5):
    """operator eligible (conditionally) iff for every one of the 17 operations >= 1 TRAIN instance has >= frac bilateral frames"""
    by = {}
    for t in trials:
        by.setdefault(L.operator_of(t), []).append(t)
    elig, missing = [], {}
    for u, ts in sorted(by.items()):
        defined = set()
        for t in ts:
            if t in trainset:
                defined |= {op for op, f, n in inst[t] if f >= frac}
        miss = sorted(set(range(17)) - defined)
        if not miss:
            elig.append(u)
        missing[u] = miss
    return elig, missing


rep = []
P = lambda *a: rep.append(" ".join(str(x) for x in a))
res = {}
for thr, label in ((2, "confidence 0.67 (primary)"), (1, "confidence >= 0.33 (sensitivity)")):
    rows, jacc, inst = analyse(thr)
    res[thr] = (rows, jacc, inst)
    P("=== %s ===" % label)
    P("joint (operation frames only: action != 0)      present%%  raw-valid%%  after-gap-rule%%")
    for j in C.NEEDED_JOINTS:
        f, rv, v2, pr = jacc[j]
        P("  %2d %-14s %7.2f %9.2f %12.2f" % (j, NAMES[j], 100 * pr / f, 100 * rv / f, 100 * v2 / f))
    tot = sum(r["op_frames"] for r in rows)
    w = lambda k: sum(r[k] * r["op_frames"] for r in rows) / tot
    P("frame-weighted over operation frames: bilateral %.2f%%, left-only %.2f%%, right-only %.2f%%, unscorable (neither side) %.2f%%, shared group-B joints available %.2f%%" %
      (w("bilateral_pct"), w("unilateral_L_pct"), w("unilateral_R_pct"), w("unscorable_pct"), w("groupB_pct")))
    for cam in sorted({r["camera"] for r in rows}):
        rr = [r for r in rows if r["camera"] == cam]; tt = sum(r["op_frames"] for r in rr)
        P("   camera %s: bilateral %.2f%%  unilateral %.2f%%  unscorable %.2f%%  (%d trials)" % (cam,
          sum(r["bilateral_pct"] * r["op_frames"] for r in rr) / tt, sum((r["unilateral_L_pct"] + r["unilateral_R_pct"]) * r["op_frames"] for r in rr) / tt,
          sum(r["unscorable_pct"] * r["op_frames"] for r in rr) / tt, len(rr)))
    for frac in (0.3, 0.5, 0.7):
        elig, missing = eligibility(inst, frac)
        P("   joint-availability-conditional eligible operators (coverage threshold %d%%): %d of %d" % (round(100 * frac), len(elig), len(missing)))
    ninst = sum(len(v) for v in inst.values()); nlow = sum(1 for v in inst.values() for op, f, n in v if f < 0.5)
    P("   operation instances with < 50%% bilateral frames: %d of %d (%.2f%%)" % (nlow, ninst, 100 * nlow / ninst))
    P("")
    if thr == 2:
        elig, missing = eligibility(inst, 0.5)
        P("   operators NOT eligible at 50%% (operation indices missing): %s" % {u: [L.OPNAME[i] for i in m] for u, m in missing.items() if m})
        P("")
        with open(ROOT + "/stage2/availability_by_trial.csv", "w", newline="") as f:
            wr = csv.DictWriter(f, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(rows)
        ops = {}
        for r in rows:
            ops.setdefault(r["operator"], []).append(r)
        with open(ROOT + "/stage2/availability_by_operator.csv", "w", newline="") as f:
            wr = csv.writer(f)
            wr.writerow(["operator", "cameras", "n_trials", "n_train", "n_heldout", "op_frames", "absent_op_frames", "bilateral_pct", "unilateral_pct", "unscorable_pct", "cond_eligible_50", "missing_ops_50"])
            for u, rr in sorted(ops.items()):
                tt = sum(r["op_frames"] for r in rr)
                wr.writerow([u, "/".join(sorted({r["camera"] for r in rr})), len(rr), sum(r["split"] == "train" for r in rr), sum(r["split"] == "held-out" for r in rr), tt,
                             sum(r["absent_op_frames"] for r in rr), round(sum(r["bilateral_pct"] * r["op_frames"] for r in rr) / tt, 2),
                             round(sum((r["unilateral_L_pct"] + r["unilateral_R_pct"]) * r["op_frames"] for r in rr) / tt, 2),
                             round(sum(r["unscorable_pct"] * r["op_frames"] for r in rr) / tt, 2), u in elig, " ".join(L.OPNAME[i] for i in missing[u])])
        with open(ROOT + "/stage2/joint_coverage.csv", "w", newline="") as f:
            wr = csv.writer(f); wr.writerow(["joint", "name", "present_pct", "raw_valid_pct", "after_gap_rule_pct"])
            for j in C.NEEDED_JOINTS:
                fq, rv, v2, pr = jacc[j]; wr.writerow([j, NAMES[j], round(100 * pr / fq, 3), round(100 * rv / fq, 3), round(100 * v2 / fq, 3)])
# operator <-> camera layout (is the camera confounded with the operator?)
by = {}
for t in trials:
    by.setdefault(L.operator_of(t), set()).add(man[t]["cam"])
P("operator -> camera(s): %d operators use one camera, %d use both" % (sum(len(v) == 1 for v in by.values()), sum(len(v) == 2 for v in by.values())))
P("operators per camera: " + str({c: sum(c in v for v in by.values()) for c in sorted({x for v in by.values() for x in v})}))
open(ROOT + "/stage2/joint_availability_report.txt", "w", encoding="utf8").write("\n".join(rep) + "\n")
print("\n".join(rep))
