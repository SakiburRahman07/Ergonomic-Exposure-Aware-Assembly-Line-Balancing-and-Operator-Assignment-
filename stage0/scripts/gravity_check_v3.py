"""Preliminary check of the camera-tilt convention on whatever trials are already downloaded.
Convention under test: sensor frame x right, y down, z forward (depth camera). World: x right, y up, z toward camera (right-handed).
R = Rx(180deg - alpha) = [[1,0,0],[0,-cos a,-sin a],[0,sin a,-cos a]]  (alpha = +17 deg camera pitched DOWN).
Trunk flexion (forward lean positive; operator FACES the camera, so forward = toward camera = +z_world) = atan2(+z_w, y_w) for v = neck - pelvis.
Lateral bend = atan2(x_w, y_w) (positive = toward the camera's right = the operator's left)."""
import json, glob, os, sys
import numpy as np
R_ROOT = r"E:/ieom"
def R(alpha_deg):
    a = np.radians(alpha_deg); c, s = np.cos(a), np.sin(a)
    return np.array([[1, 0, 0], [0, -c, -s], [0, s, -c]])
man = {}
for l in open(R_ROOT + "/data/skeleton_manifest.jsonl"):
    d = json.loads(l)
    if d.get("status") == "ok": man[d["trial"]] = d["cam"]
rows = []
for t, cam in sorted(man.items()):
    z = np.load("%s/data/skeleton_npz/%s.npz" % (R_ROOT, t)); pos, conf, pres = z["pos"], z["conf"], z["present"]
    lab = np.array([list(map(int, l.split())) for l in open("%s/stage0/labels/%s.txt" % (R_ROOT, t)) if l.strip()])
    act = lab[:, 1]; nz = np.nonzero(act != 0)[0]
    lead = np.arange(0, nz[0])                    # leading transition frames (before first operation)
    ok = pres & (conf[:, 0] == 2) & (conf[:, 3] == 2)
    v = pos[:, 3, :] - pos[:, 0, :]               # neck - pelvis (sensor frame, mm)
    def flex(alpha, idx):
        idx = idx[ok[idx]]
        w = (R(alpha) @ v[idx].T).T
        return np.degrees(np.arctan2(w[:, 2], w[:, 1])), np.degrees(np.arctan2(w[:, 0], w[:, 1]))
    allf = np.arange(len(act))
    row = dict(trial=t, cam=cam, n_lead=len(lead))
    for a in (0, 11, 17, 23):
        f, _ = flex(a, lead) if len(lead) > 5 else (np.array([np.nan]), None)
        row["lead_flex_a%d" % a] = float(np.nanmedian(f))
    f, lat = flex(17, allf)
    row["all_flex_a17_median"] = float(np.median(f)); row["all_flex_a17_p5_p95"] = [float(x) for x in np.percentile(f, [5, 95])]
    row["all_lateral_a17_median"] = float(np.median(lat))
    rows.append(row)
for r in rows: print(json.dumps(r))
by = {}
for r in rows: by.setdefault(r["cam"], []).append(r["lead_flex_a17"] if "lead_flex_a17" in r else r["lead_flex_a17"])
for cam, v in by.items(): print("camera", cam, "n trials", len(v), "median leading-segment trunk flexion with alpha=17:", round(float(np.nanmedian(v)), 1))
