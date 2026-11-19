import numpy as np, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src")); sys.path.insert(0, os.path.dirname(__file__))
from ergo import gravity as g
from synth import skeleton, sensor_frame


def test1_orthonormal_proper():
    for a in (0, 11, 17, 23):
        R = g.R(a)
        assert np.abs(R.T @ R - np.eye(3)).max() < 1e-9 and abs(np.linalg.det(R) - 1) < 1e-9


def test2_up_and_forward_vectors():
    a = np.deg2rad(17)
    assert np.abs(g.R(17) @ np.array([0, -np.cos(a), -np.sin(a)]) - [0, 1, 0]).max() < 1e-9
    assert np.abs(g.R(17) @ np.array([0, -np.sin(a), np.cos(a)]) - [0, 0, -1]).max() < 1e-9


def _flex_lat(neck_w, alpha_used=17.0, alpha_true=17.0):
    pel = np.zeros(3)
    pc, nc = sensor_frame(pel, alpha_true), sensor_frame(neck_w, alpha_true)
    return g.trunk_flex_lat_deg(g.to_world(nc, alpha_used), g.to_world(pc, alpha_used))


def test3_upright():
    f, l = _flex_lat(np.array([0, 500.0, 0]))
    assert abs(f) < 1e-6 and abs(l) < 1e-6


def test4_flexed_mirrored_lateral():
    c, s = np.cos(np.deg2rad(30)), np.sin(np.deg2rad(30))
    f, l = _flex_lat(np.array([0, 500 * c, 500 * s])); assert abs(f - 30) < 1e-6 and abs(l) < 1e-6
    f, l = _flex_lat(np.array([0, 500 * c, -500 * s])); assert abs(f + 30) < 1e-6
    c, s = np.cos(np.deg2rad(15)), np.sin(np.deg2rad(15))
    f, l = _flex_lat(np.array([500 * s, 500 * c, 0])); assert abs(l - 15) < 1e-6 and abs(f) < 1e-6


def test5_sign_discrimination():
    neck = np.array([0, 500.0, 0])
    for wrong, expect in ((-17.0, 34.0), (0.0, 17.0)):
        f, _ = _flex_lat(neck, alpha_used=wrong)
        assert abs(abs(f) - expect) < 0.5, (wrong, f)      # a wrong sign / missing correction FAILS the upright test


def test6_rotation_invariance():
    rng = np.random.default_rng(1)
    p = rng.normal(size=(3, 3))
    def ang(q):
        a, b = q[0] - q[1], q[2] - q[1]
        return np.degrees(np.arccos(a @ b / np.linalg.norm(a) / np.linalg.norm(b)))
    assert abs(ang(p) - ang(g.to_world(p, 17.0))) < 1e-9


def test7_lean20():
    c, s = np.cos(np.deg2rad(20)), np.sin(np.deg2rad(20))
    neck_w = np.array([0, 500 * c, 500 * s]); nc = sensor_frame(neck_w)
    pitch = np.degrees(np.arctan2(-nc[2], -nc[1]))       # angle from sensor -y axis toward -z
    assert abs(pitch - 37) < 1e-6
    f, _ = g.trunk_flex_lat_deg(g.to_world(nc, 17.0), np.zeros(3)); assert abs(f - 20) < 1e-6
