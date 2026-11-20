"""v4 Part E: Gate G7' EXTENDED.
v3's G7' used only additive operator effects. The real per-crew outcome is a non-additive function of crew composition
(a min-max optimisation over the crew). Here the DGP is calibrated to the REAL per-crew Delta E_max (primary contrast) and adds
pairwise operator-by-operator terms b_{oo'} (crew composition interaction) taking a share f of the non-additive residual variance.
Estimators compared: pigeonhole percentile CI (v3), Hajek-projection (first-order U-statistic) t-interval with n-1 df, naive crew bootstrap.
Output: results/stage8_v4/g7_extended.json"""
import os as _os; _os.makedirs('results/stage8_v4', exist_ok=True)  # clean-checkout safety (v4 audit)
import itertools, json, sys, time
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
from scipy import stats

def calibrate():
    p = pd.read_parquet('results/stage6_bootstrap/paired_differences.parquet')
    d = p['M3_0.10_minus_M1_PRIMARY_Delta_E_max'].to_numpy()
    crews = np.array([c['crew_indices'] for c in json.load(open('results/stage4_dp/crew_definitions.json'))])
    Z = np.zeros((len(d), 25)); 
    for i, c in enumerate(crews): Z[i, c] = 1
    X = np.hstack([np.ones((len(d), 1)), Z])
    beta, *_ = np.linalg.lstsq(X, d, rcond=None)
    res = d - X @ beta
    a = beta[1:] - beta[1:].mean()
    return dict(mu=float(d.mean()), sd_total=float(d.std()), sa=float(a.std(ddof=1)), sr=float(res.std()))

def hajek(crews, delta, n):
    th = delta.mean(); h = np.zeros(n)
    for o in range(n): h[o] = delta[(crews == o).any(axis=1)].mean() - th
    se = 6 * h.std(ddof=1) / np.sqrt(n)
    q = stats.t.ppf(0.975, n - 1)
    return th - q * se, th + q * se

def cell(args):
    f, cal, n_ds, B, K, seed = args
    n = 25; rng = np.random.default_rng(seed)
    sa, sr = cal['sa'], cal['sr']
    sb = np.sqrt(f * sr ** 2 / 15.0); se_ = np.sqrt((1 - f) * sr ** 2); mu = cal['mu']
    cov = dict(pigeonhole=0, hajek=0, naive=0); widths = dict(pigeonhole=[], hajek=[], naive=[])
    for _ in range(n_ds):
        a = rng.normal(0, sa, n)
        bm = rng.normal(0, sb, (n, n)); bm = np.triu(bm, 1); bm = bm + bm.T
        crews = np.array([rng.choice(n, 6, replace=False) for _ in range(K)])
        pr = list(itertools.combinations(range(6), 2))
        inter = sum(bm[crews[:, i], crews[:, j]] for i, j in pr)
        delta = mu + a[crews].sum(1) + inter + rng.normal(0, se_, K)
        M = rng.multinomial(n, np.ones(n) / n, size=B).astype(np.int32)
        W = M[:, crews].prod(axis=2).astype(float); den = W.sum(1); ok = den > 0
        st = (W @ delta)[ok] / den[ok]; lo, hi = np.percentile(st, [2.5, 97.5])
        cov['pigeonhole'] += lo <= mu <= hi; widths['pigeonhole'].append(hi - lo)
        lo, hi = hajek(crews, delta, n); cov['hajek'] += lo <= mu <= hi; widths['hajek'].append(hi - lo)
        nm = delta[rng.integers(0, K, (B, K))].mean(1); lo, hi = np.percentile(nm, [2.5, 97.5])
        cov['naive'] += lo <= mu <= hi; widths['naive'].append(hi - lo)
    return dict(share_interaction=f, n_datasets=n_ds, B=B, sa=sa, sr=sr, sb=float(sb), se=float(se_),
                coverage={k: v / n_ds for k, v in cov.items()}, mean_width={k: float(np.mean(v)) for k, v in widths.items()})

if __name__ == '__main__':
    cal = calibrate(); print('calibration', cal)
    t0 = time.time()
    tasks = [(f, cal, 500, 1000, 1000, 5150 + int(f * 10)) for f in (0.0, 0.5, 1.0)]
    # extra: stronger operator effects than observed (pessimistic) with all residual interaction
    tasks.append((1.0, dict(cal, sa=cal['sa'] * 2), 500, 1000, 1000, 5199))
    with ProcessPoolExecutor(max_workers=4) as ex: res = list(ex.map(cell, tasks))
    for r in res: print(r)
    json.dump(dict(calibration=cal, cells=res, runtime_s=time.time() - t0), open('results/stage8_v4/g7_extended.json', 'w'), indent=1)
