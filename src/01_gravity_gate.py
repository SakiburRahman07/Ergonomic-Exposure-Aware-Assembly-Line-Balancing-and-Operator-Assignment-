"""G1' (data integrity) and G8' (per-camera gravity check). Run: python -I -X utf8 src/01_gravity_gate.py
Outputs: stage2/g1_report.txt, stage2/missing_frames_per_trial.csv, stage2/gravity_by_trial.csv,
         stage2/gravity_gate_report.txt, data/gravity_gate.json
G8' (v3 s5b): per camera serial, the median over trials of the per-trial median TRUNK flexion (neck - pelvis, world frame,
alpha = 17) in the LEADING (pre-start standing) segment must lie within +-10 deg of vertical, and the two cameras must differ by <= 6 deg.
"""
import csv, json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from ergo import config as C, gravity, labels as L, preprocess as pp

ROOT = "E:/ieom"
man = {}
for l in open(ROOT + "/data/skeleton_manifest.jsonl"):
    d = json.loads(l)
    if d.get("status") == "ok":
        man[d["trial"]] = d
trials = L.trial_ids()
rep = []
P = lambda *a: rep.append(" ".join(str(x) for x in a))

# ------------------------------------------------------------------ G1'
bad, tot_rows, tot_pres, tot_amb = [], 0, 0, 0
rows = []
for t in trials:
    z = np.load("%s/data/skeleton_npz/%s.npz" % (ROOT, t))
    a, r = L.read_labels(t)
    m = man[t]
    ok = (z["pos"].shape == (len(a), 32, 3) and int(z["present"].sum()) == m["frames_present"] and len(a) == m["label_rows"]
          and m["frames_present"] + m["frames_absent"] == len(a))
    if not ok:
        bad.append(t)
    amb = m.get("ambiguous_frames", [])
    tot_rows += len(a); tot_pres += int(z["present"].sum()); tot_amb += len(amb)
    rows.append(dict(trial=t, operator=L.operator_of(t), camera=m["cam"], label_rows=len(a), frames_present=m["frames_present"],
                     frames_absent=m["frames_absent"], ambiguous=len(amb), ambiguous_frame_indices=" ".join(map(str, amb)),
                     absent_pct=round(100 * m["frames_absent"] / len(a), 3), files_beyond_labels=m["files_beyond_labels"]))
with open(ROOT + "/stage2/missing_frames_per_trial.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
P("G1': %d npz loaded; shapes/present-counts/manifest consistent for all: %s; inconsistent trials: %s" % (len(trials), not bad, bad))
P("   label rows %d = frames present %d + absent %d  (of the absent, ambiguous = %d)" % (tot_rows, tot_pres, tot_rows - tot_pres, tot_amb))
G1 = (not bad) and tot_rows == 642268 and tot_rows == tot_pres + sum(r["frames_absent"] for r in rows)
P("G1' PASS" if G1 else "G1' FAIL")

# ------------------------------------------------------------------ G8'
cams = sorted({man[t]["cam"] for t in trials})
out_rows = []
for t in trials:
    z = np.load("%s/data/skeleton_npz/%s.npz" % (ROOT, t))
    a, _ = L.read_labels(t)
    valid = pp.valid_mask(z["conf"], z["present"], z["pos"], C.CONF_PRIMARY)
    first_op = int(np.argmax(a > 0))
    row = dict(trial=t, camera=man[t]["cam"], n_leading=first_op)
    work = a > 0
    for al in (11, 17, 23):
        pos2, v2, _ = pp.interpolate_and_smooth(z["pos"], valid, z["present"], [C.PELVIS, C.NECK])
        W = gravity.to_world(pos2, al)
        fl, la = gravity.trunk_flex_lat_deg(W[:, C.NECK], W[:, C.PELVIS])
        okf = v2[:, C.PELVIS] & v2[:, C.NECK]
        lead = np.zeros(len(a), bool); lead[:first_op] = True
        for nm, m in (("lead", lead), ("work", work)):
            mm = m & okf
            row["%s_n_a%d" % (nm, al)] = int(mm.sum())
            row["%s_flex_a%d" % (nm, al)] = float(np.median(fl[mm])) if mm.sum() >= 5 else None
            row["%s_lat_a%d" % (nm, al)] = float(np.median(la[mm])) if mm.sum() >= 5 else None
    out_rows.append(row)
keys = list(out_rows[0])
with open(ROOT + "/stage2/gravity_by_trial.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(out_rows)

P("\nG8' per camera (trial-level medians; a trial contributes if it has >= 5 valid leading frames)")
res = {}
for cam in cams:
    rr = [r for r in out_rows if r["camera"] == cam]
    n_tr = len(rr)
    info = dict(n_trials=n_tr)
    for al in (11, 17, 23):
        v = [r["lead_flex_a%d" % al] for r in rr if r["lead_flex_a%d" % al] is not None]
        lt = [r["lead_lat_a%d" % al] for r in rr if r["lead_lat_a%d" % al] is not None]
        wv = [r["work_flex_a%d" % al] for r in rr if r["work_flex_a%d" % al] is not None]
        wl = [r["work_lat_a%d" % al] for r in rr if r["work_lat_a%d" % al] is not None]
        info["a%d" % al] = dict(n_with_leading=len(v), lead_flex_median=float(np.median(v)), lead_flex_p5_p95=[float(x) for x in np.percentile(v, [5, 95])],
                                lead_lat_median=float(np.median(lt)), work_flex_median=float(np.median(wv)), work_lat_median=float(np.median(wl)))
    res[cam] = info
    i = info["a17"]
    P("  camera %s: %d trials (%d with a usable leading segment)" % (cam, n_tr, i["n_with_leading"]))
    for al in (11, 17, 23):
        j = info["a%d" % al]
        P("     alpha=%2d  leading trunk flexion median %+5.1f deg (p5 %+5.1f, p95 %+5.1f) | leading lateral median %+5.1f | working flexion median %+5.1f, working lateral median %+5.1f" %
          (al, j["lead_flex_median"], *j["lead_flex_p5_p95"], j["lead_lat_median"], j["work_flex_median"], j["work_lat_median"]))
med = {c: res[c]["a17"]["lead_flex_median"] for c in cams}
within = {c: abs(med[c]) <= 10.0 for c in cams}
diff = max(med.values()) - min(med.values())
G8 = all(within.values()) and diff <= 6.0
for c in cams:
    P("  camera %s: |median| <= 10 deg: %s (median %+.2f)" % (c, within[c], med[c]))
P("  camera difference %.2f deg (<= 6.0 required)" % diff)
P("G8' per-camera tilt check: " + ("PASS" if G8 else "FAIL"))
P("  lateral (roll-sensitive) medians at alpha=17: " + ", ".join("%s %+.1f deg" % (c, res[c]["a17"]["lead_lat_median"]) for c in cams) + "  -> trunk side-bend flagged roll-uncorrected")
json.dump(dict(G1=bool(G1), G8=bool(G8), cameras=res, camera_trunk_abs_ok={c: bool(within[c]) for c in cams}, camera_diff=float(diff)),
          open(ROOT + "/data/gravity_gate.json", "w"), indent=1)
open(ROOT + "/stage2/gravity_gate_report.txt", "w", encoding="utf8").write("\n".join(rep) + "\n")
open(ROOT + "/stage2/g1_report.txt", "w", encoding="utf8").write("\n".join(rep[:4]) + "\n")
print("\n".join(rep))
