"""U11: verify the Azure Kinect joint-index map against (a) the official SDK table (parent list, fetched from Microsoft docs),
(b) the data itself: bone lengths of every (parent,child) pair are stable and anatomically sized; left/right ordering of joints
in the camera frame (operator faces camera => operator-left has larger camera x); vertical ordering of joints.
Run: python -I -X utf8 stage2/joint_map_check.py
"""
import glob, numpy as np, json, os
NAMES = "PELVIS SPINE_NAVAL SPINE_CHEST NECK CLAVICLE_LEFT SHOULDER_LEFT ELBOW_LEFT WRIST_LEFT HAND_LEFT HANDTIP_LEFT THUMB_LEFT CLAVICLE_RIGHT SHOULDER_RIGHT ELBOW_RIGHT WRIST_RIGHT HAND_RIGHT HANDTIP_RIGHT THUMB_RIGHT HIP_LEFT KNEE_LEFT ANKLE_LEFT FOOT_LEFT HIP_RIGHT KNEE_RIGHT ANKLE_RIGHT FOOT_RIGHT HEAD NOSE EYE_LEFT EAR_LEFT EYE_RIGHT EAR_RIGHT".split()
PARENT = [-1,0,1,2,2,4,5,6,7,8,7,2,11,12,13,14,15,14,0,18,19,20,0,22,23,24,3,26,26,26,26,26]  # official table (Microsoft docs, body-joints)
files = sorted(glob.glob("data/skeleton_npz/*.npz"))
rng = np.random.default_rng(0)
sel = [files[i] for i in rng.choice(len(files), 40, replace=False)]
P, C = [], []
for f in sel:
    z = np.load(f); m = z["present"]
    P.append(z["pos"][m][::10]); C.append(z["conf"][m][::10])
P = np.concatenate(P); C = np.concatenate(C)
good = (C == 2).all(axis=1)
print("sampled frames", len(P), "all-joints-conf0.67 frames", int(good.sum()))
L = {}
print("\nbone  (parent->child)   median length mm [p5,p95]  CV")
for j in range(1, 32):
    ok = (C[:, j] == 2) & (C[:, PARENT[j]] == 2)
    d = np.linalg.norm(P[ok, j] - P[ok, PARENT[j]], axis=1)
    L[j] = d
    print("%-22s %6.0f [%5.0f,%5.0f]  %.2f" % (NAMES[PARENT[j]] + "->" + NAMES[j], np.median(d), *np.percentile(d, [5, 95]), d.std() / d.mean()))
print("\nleft/right: median(x_left - x_right) in camera frame (positive => operator faces camera, left joint at camera-right)")
for a, b in ((5, 12), (6, 13), (7, 14), (18, 22), (28, 30), (29, 31)):
    ok = (C[:, a] == 2) & (C[:, b] == 2)
    print("  %-16s - %-16s : %+7.0f mm  (frac positive %.3f)" % (NAMES[a], NAMES[b], np.median(P[ok, a, 0] - P[ok, b, 0]), ((P[ok, a, 0] - P[ok, b, 0]) > 0).mean()))
print("\nvertical order (camera y is DOWN): median y relative to PELVIS (mm; negative = above pelvis)")
for j in (1, 2, 3, 26, 5, 12, 6, 13, 7, 14, 18, 22, 19, 23):
    ok = (C[:, j] == 2) & (C[:, 0] == 2)
    print("  %-14s %+7.0f" % (NAMES[j], np.median(P[ok, j, 1] - P[ok, 0, 1])))
print("\nconfidence code distribution per joint over ALL sampled present frames (0=out,1=0.33,2=0.67):")
for j in range(32):
    print("  %2d %-14s  %5.1f%% / %5.1f%% / %5.1f%%" % (j, NAMES[j], *[100 * (C[:, j] == k).mean() for k in range(3)]))
