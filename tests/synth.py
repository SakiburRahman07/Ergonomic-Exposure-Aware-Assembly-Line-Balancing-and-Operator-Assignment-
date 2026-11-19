"""Synthetic skeleton generator (world frame: x = operator's left = camera right, y up, z toward camera = operator forward)."""
import numpy as np
from ergo import config as C
from ergo import gravity


def d(angle_deg, u, f):
    a = np.deg2rad(angle_deg)
    return -np.cos(a) * u + np.sin(a) * f


def skeleton(phi=0.0, neck=5.0, neck_lat=0.0, neck_yaw=0.0, trunk_yaw=0.0, arms=None):
    """arms: {'L': dict(ua=, abd=, eps=, delta=), 'R': ...}; ua = upper-arm flexion (deg), abd = outward abduction (deg),
    eps = elbow flexion (deg), delta = wrist bend (deg, sagittal). Returns (32,3) world positions (mm)."""
    arms = arms or {}
    P = np.full((32, 3), np.nan)
    ph = np.deg2rad(phi)
    l = np.array([1.0, 0, 0]); u = np.array([0, np.cos(ph), np.sin(ph)]); f = np.array([0, -np.sin(ph), np.cos(ph)])
    P[C.PELVIS] = 0
    P[C.NECK] = 500 * u
    nd = np.deg2rad(neck); nl = np.deg2rad(neck_lat)
    P[C.HEAD] = P[C.NECK] + 80 * (np.cos(nd) * np.cos(nl) * u + np.sin(nd) * f + np.sin(nl) * l)
    ny = np.deg2rad(neck_yaw)
    ear_dir = np.cos(ny) * l + np.sin(ny) * f
    P[C.EAR["L"]] = P[C.HEAD] + 100 * ear_dir; P[C.EAR["R"]] = P[C.HEAD] - 100 * ear_dir
    ty = np.deg2rad(trunk_yaw)
    hip_dir = np.cos(ty) * l + np.sin(ty) * f
    P[C.HIP["L"]] = 90 * hip_dir; P[C.HIP["R"]] = -90 * hip_dir
    for s, o in (("L", 1.0), ("R", -1.0)):
        a = dict(ua=0.0, abd=0.0, eps=90.0, delta=0.0); a.update(arms.get(s, {}))
        S = 450 * u + o * 190 * l
        P[C.SHOULDER[s]] = S
        ab = np.deg2rad(a["abd"])
        dirn = np.cos(ab) * d(a["ua"], u, f) + np.sin(ab) * o * l   # abduction tilts outward
        E = S + 270 * dirn
        P[C.ELBOW[s]] = E
        W = E + 225 * d(a["ua"] + a["eps"], u, f)
        P[C.WRIST[s]] = W
        P[C.HANDTIP[s]] = W + 100 * d(a["ua"] + a["eps"] + a["delta"], u, f)
    return P


def sensor_frame(Pw, alpha=17.0):
    return gravity.to_sensor(Pw, alpha)
