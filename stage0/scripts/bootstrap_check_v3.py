"""Design check of the operator-level pigeonhole bootstrap on synthetic data (known dependence, known effect).
Truth: Delta_c = mu + sum_{o in c} a_o + e_c ; a_o ~ N(0,sa^2) per operator (fresh each dataset), e_c ~ N(0,se^2).
Estimand = mu (mean over the operator superpopulation). Compares pigeonhole CI vs naive crew bootstrap CI."""
import numpy as np, sys, itertools
def run(n_ops, K, B=1000, nsets=300, sa=0.3, se=0.5, mu=-1.0, seed=1):
    rng = np.random.default_rng(seed)
    cov_p = cov_n = 0; npos_all = []; ess_all = []; degen = 0; widths_p = []; widths_n = []
    for _ in range(nsets):
        a = rng.normal(0, sa, n_ops)
        crews = np.array([rng.choice(n_ops, 6, replace=False) for _ in range(K)])
        delta = mu + a[crews].sum(1) + rng.normal(0, se, K)
        M = rng.multinomial(n_ops, np.ones(n_ops) / n_ops, size=B)          # B x n_ops multiplicities
        W = M[:, crews].prod(axis=2).astype(float)                          # B x K weights
        den = W.sum(1)
        bad = den == 0
        degen += bad.sum()
        stat = np.where(bad, np.nan, (W * delta).sum(1) / np.where(bad, 1, den))
        npos_all.append((W > 0).sum(1)); ess_all.append(np.where(bad, 0, den ** 2 / np.where(bad, 1, (W ** 2).sum(1))))
        lo, hi = np.nanpercentile(stat, [2.5, 97.5]); cov_p += (lo <= mu <= hi); widths_p.append(hi - lo)
        idx = rng.integers(0, K, (B, K)); sn = delta[idx].mean(1)
        lo, hi = np.percentile(sn, [2.5, 97.5]); cov_n += (lo <= mu <= hi); widths_n.append(hi - lo)
    npos = np.concatenate(npos_all); ess = np.concatenate(ess_all)
    return dict(n_ops=n_ops, crews=K, cover_pigeonhole=cov_p / nsets, cover_naive_crew=cov_n / nsets,
                pos_crews_median=float(np.median(npos)), pos_crews_p5=float(np.percentile(npos, 5)), pos_crews_min=int(npos.min()),
                ESS_median=float(np.median(ess)), ESS_p5=float(np.percentile(ess, 5)),
                degenerate_replicates=int(degen), of=int(nsets * B), width_pigeon=float(np.mean(widths_p)), width_naive=float(np.mean(widths_n)))
for n_ops in (41, 30, 20):
    for K in (300, 1000, 3000):
        print(run(n_ops, K), flush=True)
