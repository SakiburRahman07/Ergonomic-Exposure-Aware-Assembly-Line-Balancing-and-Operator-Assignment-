"""Agreement between human RULA ratings and the Kinect-skeleton RULA scores.
Inputs : validation/skeleton_key_PRIVATE.csv (from 26_expert_validation_pack.py) and validation/ratings/rater_*.csv (filled sheets).
Output : validation/validation_results.json and a printed report.

PRE-DECLARED acceptance criteria (written before any real rating exists; reported whatever the outcome):
  C1  grand score (worse side): skeleton within +-1 of the rater (or rater mean) in >= 80% of items
  C2  |mean signed bias (skeleton - rater)| <= 0.5 RULA points, 95% bootstrap CI over items reported
  C3  binary 'RULA >= 5' (high action level): Cohen's kappa >= 0.60
  C4  no camera shows |bias| > 1.0
If >= 2 raters: inter-rater quadratic-weighted kappa and ICC(2,1) are reported as the ceiling for any skeleton-vs-human agreement.
"""
import glob, json, os, sys
import numpy as np, pandas as pd

PAIRS = {'neck': ('neck_1to6', 'sk_neck'), 'trunk': ('trunk_1to6', 'sk_trunk'), 'upper_arm_L': ('upper_arm_L_1to6', 'sk_ua_L'), 'upper_arm_R': ('upper_arm_R_1to6', 'sk_ua_R'),
         'lower_arm_L': ('lower_arm_L_1to3', 'sk_la_L'), 'lower_arm_R': ('lower_arm_R_1to3', 'sk_la_R'), 'wrist_L': ('wrist_L_1to4', 'sk_wr_L'), 'wrist_R': ('wrist_R_1to4', 'sk_wr_R'),
         'grand_L': ('grand_L_1to7', 'sk_grand_L'), 'grand_R': ('grand_R_1to7', 'sk_grand_R')}


def qwk(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float); ok = np.isfinite(a) & np.isfinite(b); a, b = a[ok].astype(int), b[ok].astype(int)
    if len(a) < 3: return np.nan
    lo, hi = min(a.min(), b.min()), max(a.max(), b.max()); k = hi - lo + 1
    O = np.zeros((k, k)); [O.__setitem__((x - lo, y - lo), O[x - lo, y - lo] + 1) for x, y in zip(a, b)]
    W = np.array([[(i - j) ** 2 for j in range(k)] for i in range(k)], float) / max(1, (k - 1) ** 2)
    E = np.outer(O.sum(1), O.sum(0)) / O.sum(); den = (W * E).sum()
    return float(1 - (W * O).sum() / den) if den > 0 else np.nan


def cohen_kappa(a, b):
    a, b = np.asarray(a, bool), np.asarray(b, bool); po = (a == b).mean(); pe = a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean())
    return float((po - pe) / (1 - pe)) if pe < 1 else np.nan


def icc21(M):
    """two-way random, single rater, absolute agreement. M: items x raters (complete cases)."""
    M = M[np.isfinite(M).all(1)]; n, k = M.shape
    if n < 3 or k < 2: return np.nan
    gm = M.mean(); msr = k * ((M.mean(1) - gm) ** 2).sum() / (n - 1); msc = n * ((M.mean(0) - gm) ** 2).sum() / (k - 1)
    sse = ((M - M.mean(1, keepdims=True) - M.mean(0, keepdims=True) + gm) ** 2).sum(); mse = sse / ((n - 1) * (k - 1))
    return float((msr - mse) / (msr + (k - 1) * mse + k * (msc - mse) / n))


def boot_ci(x, B=4000, seed=0):
    x = np.asarray(x, float); x = x[np.isfinite(x)]; rng = np.random.default_rng(seed)
    m = [rng.choice(x, len(x)).mean() for _ in range(B)]; return [float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))]


def analyze(key, raters):
    """key: DataFrame (skeleton key); raters: list of DataFrames (item_id + rating columns)."""
    key = key.set_index('item_id'); out = {'n_items': int(len(key)), 'n_raters': len(raters)}
    R = [r.set_index('item_id').reindex(key.index) for r in raters]
    for r in R:
        for c, _ in PAIRS.values(): r[c] = pd.to_numeric(r[c], errors='coerce')
        r['grand_worst'] = r[['grand_L_1to7', 'grand_R_1to7']].max(axis=1, skipna=True)
    key['sk_grand'] = key[['sk_grand_L', 'sk_grand_R']].max(axis=1)
    if len(R) >= 2:
        out['inter_rater'] = {n: {'qwk': qwk(R[0][c], R[1][c]), 'icc21': icc21(np.c_[R[0][c], R[1][c]].astype(float))} for n, (c, _) in PAIRS.items()}
        out['inter_rater']['grand_worst'] = {'qwk': qwk(R[0].grand_worst, R[1].grand_worst), 'icc21': icc21(np.c_[R[0].grand_worst, R[1].grand_worst].astype(float))}
    ref = pd.concat([r.grand_worst for r in R], axis=1).mean(axis=1)            # rater mean (or the single rater)
    d = key.sk_grand - ref; ok = d.notna(); res = {}
    res['grand_worst'] = {'n': int(ok.sum()), 'bias_sk_minus_rater': float(d.mean()), 'bias_ci95': boot_ci(d), 'within_1_pct': float(100 * (d.abs() <= 1)[ok].mean()),
                          'exact_pct': float(100 * (d.abs() < 0.5)[ok].mean()), 'qwk_vs_rounded_rater': qwk(key.sk_grand[ok], np.rint(ref[ok])),
                          'spearman': float(pd.Series(key.sk_grand[ok]).corr(pd.Series(ref[ok]), method='spearman')),
                          'kappa_RULA_ge5': cohen_kappa(key.sk_grand[ok] >= 5, ref[ok] >= 4.5)}
    comp = {}
    for n, (c, s) in PAIRS.items():
        rm = pd.concat([r[c] for r in R], axis=1).mean(axis=1); dd = key[s] - rm; o = dd.notna()
        comp[n] = {'n': int(o.sum()), 'bias': float(dd.mean()), 'within_1_pct': float(100 * (dd.abs() <= 1)[o].mean()), 'qwk': qwk(key[s][o], np.rint(rm[o]))}
    res['components'] = comp
    by = {}
    for g, col in (('camera', 'camera'), ('kind', 'kind')):
        for v, idx in key.groupby(col).groups.items(): by[f'{g}={v}'] = {'n': int(d[idx].notna().sum()), 'bias': float(d[idx].mean()), 'within_1_pct': float(100 * (d[idx].abs() <= 1)[d[idx].notna()].mean())}
    res['subgroups'] = by; out['skeleton_vs_human'] = res
    g = res['grand_worst']; cam_bias = [v['bias'] for k, v in by.items() if k.startswith('camera=')]
    out['criteria'] = {'C1_within1_ge_80pct': bool(g['within_1_pct'] >= 80), 'C2_abs_bias_le_0.5': bool(abs(g['bias_sk_minus_rater']) <= 0.5),
                       'C3_kappa_RULA_ge5_ge_0.60': bool(g['kappa_RULA_ge5'] >= 0.60), 'C4_no_camera_bias_gt_1': bool(all(abs(b) <= 1.0 for b in cam_bias))}
    out['all_criteria_met'] = bool(all(out['criteria'].values())); return out


def main():
    vdir = sys.argv[1] if len(sys.argv) > 1 else 'validation'
    key = pd.read_csv(f'{vdir}/skeleton_key_PRIVATE.csv', dtype={'camera': str}); files = sorted(glob.glob(f'{vdir}/ratings/rater_*.csv'))
    if not files: print(f'No filled sheets found in {vdir}/ratings/ (expected rater_*.csv).'); sys.exit(2)
    res = analyze(key, [pd.read_csv(f) for f in files]); json.dump(res, open(f'{vdir}/validation_results.json', 'w'), indent=1, default=float)
    g = res['skeleton_vs_human']['grand_worst']
    print(f"raters {res['n_raters']}, items {res['n_items']} | grand (worse side): bias {g['bias_sk_minus_rater']:+.2f} {g['bias_ci95']}, within +-1: {g['within_1_pct']:.0f}%, kappa(RULA>=5) {g['kappa_RULA_ge5']:.2f}")
    print('criteria:', res['criteria'], '| ALL MET' if res['all_criteria_met'] else '| NOT all met (report as is)')


if __name__ == '__main__':
    main()
