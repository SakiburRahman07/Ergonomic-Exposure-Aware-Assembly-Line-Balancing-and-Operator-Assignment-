"""Posture-only RULA (McAtamney & Corlett 1993), per side. Output code 0 = unscorable (never a default value).
Terms a skeleton cannot observe are fixed assumptions from config (muscle use, force, wrist twist, legs, shoulder raised,
arm supported, wrist deviation)."""
import numpy as np
from . import config as C

# Table A[upper arm 1-6][lower arm 1-3][wrist 1-4][wrist twist 1-2]
_A = {
 (1,1):[1,2,2,2,2,3,3,3],(1,2):[2,2,2,2,3,3,3,3],(1,3):[2,3,3,3,3,3,4,4],
 (2,1):[2,3,3,3,3,4,4,4],(2,2):[3,3,3,3,3,4,4,4],(2,3):[3,4,4,4,4,4,5,5],
 (3,1):[3,3,4,4,4,4,5,5],(3,2):[3,4,4,4,4,4,5,5],(3,3):[4,4,4,4,4,5,5,5],
 (4,1):[4,4,4,4,4,5,5,5],(4,2):[4,4,4,4,4,5,5,5],(4,3):[4,4,4,5,5,5,6,6],
 (5,1):[5,5,5,5,5,6,6,7],(5,2):[5,6,6,6,6,7,7,7],(5,3):[6,6,6,7,7,7,7,8],
 (6,1):[7,7,7,7,7,8,8,9],(6,2):[8,8,8,8,8,9,9,9],(6,3):[9,9,9,9,9,9,9,9]}
TABLE_A = np.zeros((7, 4, 5, 3), np.int8)
for (ua, la), v in _A.items():
    for w in range(4):
        for t in range(2):
            TABLE_A[ua, la, w + 1, t + 1] = v[2 * w + t]
# Table B[neck 1-6][trunk 1-6][legs 1-2]
_B = {1:[1,3,2,3,3,4,5,5,6,6,7,7],2:[2,3,2,3,4,5,5,5,6,7,7,7],3:[3,3,3,4,4,5,5,6,6,7,7,7],
      4:[5,5,5,6,6,7,7,7,7,7,8,8],5:[7,7,7,7,7,8,8,8,8,8,8,8],6:[8,8,8,8,8,8,8,9,9,9,9,9]}
TABLE_B = np.zeros((7, 7, 3), np.int8)
for n, v in _B.items():
    for t in range(6):
        for g in range(2):
            TABLE_B[n, t + 1, g + 1] = v[2 * t + g]
# Table C[score C 1-8][score D 1-7]
_C = [[1,2,3,3,4,5,5],[2,2,3,4,4,5,5],[3,3,3,4,4,5,6],[3,3,3,4,5,6,6],[4,4,4,5,6,7,7],[4,4,5,6,6,7,7],[5,5,6,6,7,7,7],[5,5,6,7,7,7,7]]
TABLE_C = np.zeros((9, 8), np.int8)
for r in range(8):
    for c in range(7):
        TABLE_C[r + 1, c + 1] = _C[r][c]


def _ok(*xs):
    m = np.ones(len(xs[0]), bool)
    for x in xs:
        m &= np.isfinite(x)
    return m


def upper_arm(flex, abd):
    base = np.select([flex < -20, flex <= 20, flex <= 45, flex <= 90], [2, 1, 2, 3], 4)
    s = base + (abd >= C.ABD_DEG).astype(int) + C.SHOULDER_RAISED - C.ARM_SUPPORTED
    return np.where(_ok(flex, abd), np.clip(s, 1, 6), 0)


def lower_arm(flex, fa_flag):
    base = np.where((flex >= 60) & (flex <= 100), 1, 2)
    return np.where(_ok(flex, fa_flag), np.clip(base + (fa_flag > 0).astype(int), 1, 3), 0)


def wrist(bend):
    s = np.select([bend <= C.WRIST_NEUTRAL_DEG, bend <= 15], [1, 2], 3) + C.WRIST_DEVIATION
    return np.where(_ok(bend), np.clip(s, 1, 4), 0)


def neck(flex, lat, twist):
    base = np.select([flex < 0, flex <= 10, flex <= 20], [4, 1, 2], 3)
    s = base + (np.abs(twist) >= C.ADJ_DEG).astype(int) + (np.abs(lat) >= C.ADJ_DEG).astype(int)
    return np.where(_ok(flex, lat, twist), np.clip(s, 1, 6), 0)


def trunk(flex, lat, twist, abs_ok):
    """standing operator: 0-20 flexion (and extension up to 20) -> 2; 20-60 -> 3; >60 -> 4; extension > 20 -> 3 (assumption).
    If the camera failed gate G8' the absolute trunk angle is unscorable (abs_ok False) -> 0."""
    base = np.select([flex < -20, flex <= 20, flex <= 60], [3, 2, 3], 4)
    s = base + (np.abs(twist) >= C.ADJ_DEG).astype(int) + (np.abs(lat) >= C.ADJ_DEG).astype(int)
    m = _ok(flex, lat, twist) & bool(abs_ok)
    return np.where(m, np.clip(s, 1, 6), 0)


def grand(ua, la, wr, nk, tr, legs=None):
    """component scores (0 = unscorable) -> RULA grand score (0 = unscorable)"""
    legs = C.LEGS if legs is None else legs
    okA, okB = (ua > 0) & (la > 0) & (wr > 0), (nk > 0) & (tr > 0)
    A = TABLE_A[np.clip(ua, 0, 6), np.clip(la, 0, 3), np.clip(wr, 0, 4), C.WRIST_TWIST] + C.MUSCLE_USE + C.FORCE_LOAD
    B = TABLE_B[np.clip(nk, 0, 6), np.clip(tr, 0, 6), legs] + C.MUSCLE_USE + C.FORCE_LOAD
    g = TABLE_C[np.clip(A, 1, 8), np.clip(B, 1, 7)]
    return np.where(okA & okB, g, 0).astype(np.int8)


def score_frames(ang, trunk_abs_ok=True):
    """ang: dict from angles.compute. Returns dict of int8 arrays: L, R (grand), components."""
    nk = neck(ang["neck_flex"], ang["neck_lat"], ang["neck_twist"])
    tr = trunk(ang["trunk_flex"], ang["trunk_lat"], ang["trunk_twist"], trunk_abs_ok)
    out = {"neck": nk, "trunk": tr}
    for s in "LR":
        ua = upper_arm(ang["ua_flex_" + s], ang["ua_abd_" + s])
        la = lower_arm(ang["la_flex_" + s], ang["fa_flag_" + s])
        wr = wrist(ang["wrist_bend_" + s])
        out["ua_" + s], out["la_" + s], out["wr_" + s] = ua, la, wr
        out[s] = grand(ua, la, wr, nk, tr)
    return out
