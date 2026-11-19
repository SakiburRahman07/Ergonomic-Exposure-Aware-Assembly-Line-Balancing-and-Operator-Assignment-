"""Joint angles from world-frame positions (vector dot-product method). Body frame at each frame:
u = unit(neck - pelvis) (trunk axis, up), l = shoulder line (L - R) made orthogonal to u (operator's LEFT), f = l x u
(operator's FORWARD; = +z_w when upright because the operator faces the camera). NaN wherever a required joint is invalid.
Absolute (gravity) quantities: trunk flexion / lateral bend only; everything else is relative to the trunk axis."""
import numpy as np
from . import config as C
from .gravity import trunk_flex_lat_deg

deg = np.degrees


def _dot(a, b):
    return (a * b).sum(-1)


def _unit(v):
    with np.errstate(invalid="ignore", divide="ignore"):
        return v / np.linalg.norm(v, axis=-1, keepdims=True)


def body_frame(P):
    u = _unit(P[:, C.NECK] - P[:, C.PELVIS])
    l0 = P[:, C.SHOULDER["L"]] - P[:, C.SHOULDER["R"]]
    l = _unit(l0 - _dot(l0, u)[:, None] * u)
    return u, l, np.cross(l, u)


def _yaw(vec, u, l, f):
    vp = vec - _dot(vec, u)[:, None] * u
    return deg(np.arctan2(_dot(vp, f), _dot(vp, l)))


def _angle_between(a, b):
    with np.errstate(invalid="ignore", divide="ignore"):
        c = _dot(a, b) / (np.linalg.norm(a, axis=-1) * np.linalg.norm(b, axis=-1))
    return deg(np.arccos(np.clip(c, -1, 1)))


def compute(P):
    """P: (T,32,3) world frame (mm), NaN where invalid. Returns dict of (T,) float arrays."""
    u, l, f = body_frame(P)
    out = {}
    out["trunk_flex"], out["trunk_lat"] = trunk_flex_lat_deg(P[:, C.NECK], P[:, C.PELVIS])
    out["trunk_twist"] = _yaw(P[:, C.HIP["L"]] - P[:, C.HIP["R"]], u, l, f)
    n = P[:, C.HEAD] - P[:, C.NECK]
    out["neck_flex"] = deg(np.arctan2(_dot(n, f), _dot(n, u)))
    out["neck_lat"] = deg(np.arctan2(_dot(n, l), _dot(n, u)))
    out["neck_twist"] = _yaw(P[:, C.EAR["L"]] - P[:, C.EAR["R"]], u, l, f)
    mid = (P[:, C.SHOULDER["L"]] + P[:, C.SHOULDER["R"]]) / 2
    for s, o in (("L", 1.0), ("R", -1.0)):
        S, E, W, H = P[:, C.SHOULDER[s]], P[:, C.ELBOW[s]], P[:, C.WRIST[s]], P[:, C.HANDTIP[s]]
        a = E - S
        out["ua_flex_" + s] = deg(np.arctan2(_dot(a, f), -_dot(a, u)))
        out["ua_abd_" + s] = deg(np.arctan2(o * _dot(a, l), np.hypot(_dot(a, f), _dot(a, u))))
        out["la_flex_" + s] = 180.0 - _angle_between(S - E, W - E)
        w = W - S
        fo_out = deg(np.arctan2(o * _dot(w, l), np.hypot(_dot(w, f), _dot(w, u))))
        across = o * _dot(W - mid, l) < 0
        with np.errstate(invalid="ignore"):
            flag = (across | (fo_out >= C.ABD_DEG)).astype(float)
        flag[~np.isfinite(fo_out) | ~np.isfinite(_dot(W - mid, l))] = np.nan
        out["fa_flag_" + s] = flag
        out["wrist_bend_" + s] = _angle_between(W - E, H - W)
    return out
