import numpy as np, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ergo import preprocess as pp


def mk(T=60):
    pos = np.zeros((T, 32, 3)); t = np.arange(T)
    pos[:, 3, 0] = 2.0 * t; pos[:, 3, 1] = 100.0
    return pos, np.ones((T, 32), bool), np.ones(T, bool)


def test_valid_mask_thresholds():
    c = np.array([[0] * 32, [1] * 32, [2] * 32], np.uint8)
    pos = np.zeros((3, 32, 3)); pres = np.ones(3, bool)
    assert pp.valid_mask(c, pres, pos, 2).sum(1).tolist() == [0, 0, 32]
    assert pp.valid_mask(c, pres, pos, 1).sum(1).tolist() == [0, 32, 32]
    pres2 = np.array([True, False, True]); assert pp.valid_mask(c, pres2, pos, 1)[1].sum() == 0   # absent frame never valid
    pos[2, 5, 0] = np.nan; assert not pp.valid_mask(c, pres, pos, 2)[2, 5]


def test_gap_rule():
    pos, valid, present = mk(80)
    valid[10:15, 3] = False      # gap of 5 -> interpolated
    valid[30:36, 3] = False      # gap of 6 -> NOT interpolated
    valid[50:52, 3] = False; present[51] = False; valid[51, :] = False   # gap containing an absent frame -> NOT interpolated
    pos2, v2, st = pp.interpolate_and_smooth(pos, valid, present, [3])
    assert v2[10:15, 3].all() and not v2[30:36, 3].any() and not v2[50:52, 3].any()
    assert np.allclose(pos2[10:15, 3, 0], 2.0 * np.arange(10, 15), atol=1e-6)      # linear, and SG keeps a line exactly
    assert np.isnan(pos2[30:36, 3]).all() and st["interpolated_joint_frames"] == 5
    assert not v2[:, 4].any()                                                      # joints not requested are invalid


def test_savgol_exact_on_quadratic_and_short_runs_untouched():
    T = 40; t = np.arange(T, dtype=float)
    pos = np.zeros((T, 32, 3)); pos[:, 3, 0] = 0.5 * t ** 2 - 3 * t + 7
    valid = np.ones((T, 32), bool); present = np.ones(T, bool)
    valid[20:, 3] = False; valid[28:33, 3] = True      # run of 5 (< window 9): unsmoothed
    noisy = pos.copy(); noisy[28:33, 3, 0] += np.array([3, -2, 1, 4, -3])
    pos2, v2, st = pp.interpolate_and_smooth(noisy, valid, present, [3])
    assert np.allclose(pos2[:20, 3, 0], pos[:20, 3, 0], atol=1e-6)                  # poly-2 SG reproduces a quadratic
    assert np.allclose(pos2[28:33, 3, 0], noisy[28:33, 3, 0]) and st["unsmoothed_joint_frames"] == 5
