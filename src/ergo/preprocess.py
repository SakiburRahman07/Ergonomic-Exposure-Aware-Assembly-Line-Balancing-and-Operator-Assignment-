"""Confidence valid-mask, gap interpolation (<=5 frames, never across absent/ambiguous frames) and Savitzky-Golay smoothing
of contiguous valid runs (runs shorter than the window are left unsmoothed). Absent and ambiguous frames stay missing."""
import numpy as np
from scipy.signal import savgol_filter
from . import config as C


def valid_mask(conf, present, pos, thr_code):
    return present[:, None] & (conf >= thr_code) & np.isfinite(pos).all(-1)


def _runs(b):
    """start/end (exclusive) of runs where b is True"""
    d = np.diff(np.concatenate([[0], b.astype(np.int8), [0]]))
    return np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]


def interpolate_and_smooth(pos, valid, present, joints, max_gap=C.MAX_GAP, win=C.SG_WINDOW, poly=C.SG_POLY):
    """returns pos2 (copy), valid2, stats dict. Only `joints` are processed; others are set invalid."""
    T = len(pos)
    pos2 = pos.astype(np.float64).copy()
    valid2 = np.zeros_like(valid)
    n_interp = n_unsmoothed_frames = n_smoothed_frames = 0
    for j in joints:
        v = valid[:, j].copy()
        s, e = _runs(~v)
        for a, b in zip(s, e):
            if a > 0 and b < T and (b - a) <= max_gap and v[a - 1] and v[b] and present[a:b].all():
                for k in range(3):
                    pos2[a:b, j, k] = np.interp(np.arange(a, b), [a - 1, b], [pos2[a - 1, j, k], pos2[b, j, k]])
                v[a:b] = True
                n_interp += b - a
        valid2[:, j] = v
        s, e = _runs(v)
        for a, b in zip(s, e):
            if b - a >= win:
                pos2[a:b, j] = savgol_filter(pos2[a:b, j], win, poly, axis=0, mode="interp")
                n_smoothed_frames += b - a
            else:
                n_unsmoothed_frames += b - a
    pos2[~valid2] = np.nan
    return pos2, valid2, dict(interpolated_joint_frames=int(n_interp), smoothed_joint_frames=int(n_smoothed_frames),
                              unsmoothed_joint_frames=int(n_unsmoothed_frames))
