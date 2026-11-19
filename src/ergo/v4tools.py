"""PROPOSAL_AMENDED_v4 toolkit (additive; the frozen v3 solver and results are not modified).

Provides
- build(): train/held-out matrices for ANY split seed straight from operation_instances.csv
- analytic held-out evaluation of an allocation (noise-free equivalent of the DES posture metrics;
  posture metrics do not depend on queueing, see METHODOLOGY v4 section 1)
- lean exact-DP wrappers: M1, M3(eps), variance-smoothing M2v, operator-matching-only ablation
- empirical-Bayes shrinkage of the train matrices, camera neutralisation
- operator-level pigeonhole bootstrap for means and ratios, plus Holm adjustment
"""
import itertools
import math
import os
import sys

import numpy as np
import pandas as pd

from .dp_solver import ExactDPSolver

INST = "results/stage2_scoring/operation_instances.csv"
_S_DAG = None


def s_dag():
    global _S_DAG
    if _S_DAG is None:
        sys.path.insert(0, "stage0/scripts")
        old = sys.argv
        sys.argv = [old[0], "stage0/labels"]
        import split_dag_v3 as m  # reads labels at import
        sys.argv = old
        _S_DAG = m
    return _S_DAG


# ----------------------------------------------------------------------------- data
_INST = None


def instances():
    global _INST
    if _INST is None:
        df = pd.read_csv(INST)
        df = df[(df["scorable_cov50"] == True) & df["rula_primary"].notna()].copy()
        df["hae"] = df["al3_fraction"] + df["al4_fraction"]
        _INST = df
    return _INST


def op_names():
    df = pd.read_csv(INST, usecols=["operation_index", "operation_name"]).drop_duplicates()
    return df.sort_values("operation_index")["operation_name"].astype(str).tolist()


def build(seed=0, rula_col="rula_primary", min_ops=17):
    """Return dict with eligible operators and train/held matrices for split `seed`."""
    df = instances().copy()
    if rula_col != "rula_primary":
        df["rula_primary"] = df[rula_col]
        df = df[df["rula_primary"].notna()]
    if seed == 0:
        df["part"] = np.where(df["split"] == "train", "train", "held")
    else:
        tr, he = s_dag().split(seed)
        trs = set(tr)
        df["part"] = np.where(df["trial"].isin(trs), "train", "held")
    n_ops = 17
    cnt = df.groupby(["operator", "part", "operation_index"]).size().unstack("operation_index")
    elig = []
    for a in sorted(df["operator"].unique()):
        ok = True
        for part in ("train", "held"):
            try:
                row = cnt.loc[(a, part)]
            except KeyError:
                ok = False
                break
            if row.reindex(range(n_ops)).isna().any():
                ok = False
        if ok:
            elig.append(int(a))
    n = len(elig)
    pos = {a: i for i, a in enumerate(elig)}
    out = dict(seed=seed, elig=elig, n=n, n_ops=n_ops, camera={})
    for nm, shape in (("t", None), ("e", None), ("h", None), ("nt", None), ("tsd", None), ("esd", None),
                      ("Hd", None), ("Hdr", None), ("Hdh", None), ("nh", None)):
        out[nm] = np.zeros((n, n_ops))
    tr = df[(df["part"] == "train") & df["operator"].isin(elig)]
    he = df[(df["part"] == "held") & df["operator"].isin(elig)]
    for (a, w), g in tr.groupby(["operator", "operation_index"]):
        i = pos[int(a)]
        out["t"][i, w] = g["duration_seconds"].mean()
        out["e"][i, w] = g["rula_primary"].mean()
        out["nt"][i, w] = len(g)
        out["h"][i, w] = g["hae"].mean()
        out["tsd"][i, w] = g["duration_seconds"].std(ddof=1) if len(g) > 1 else np.nan
        out["esd"][i, w] = g["rula_primary"].std(ddof=1) if len(g) > 1 else np.nan
    for (a, w), g in he.groupby(["operator", "operation_index"]):
        i = pos[int(a)]
        d, r, h = g["duration_seconds"].to_numpy(), g["rula_primary"].to_numpy(), g["hae"].to_numpy()
        out["Hd"][i, w] = d.mean()
        out["Hdr"][i, w] = (d * r).mean()
        out["Hdh"][i, w] = (d * h).mean()
        out["nh"][i, w] = len(g)
    cam = df.drop_duplicates("operator").set_index("operator")["camera"].astype(str)
    out["camera"] = [cam[a] for a in elig]
    return out


def dag_closure(seed=0, min_count=None):
    m = s_dag()
    tr, _ = m.split(seed)
    B = m.before_matrix(tr)
    need = len(tr) if min_count is None else min_count
    return m.closure(B >= need)


# ----------------------------------------------------------------------------- evaluation
def evaluate(x, y, D, cam_shift=None):
    """Analytic held-out posture/time metrics of allocation x (station of op), y (operator index per station).
    D: dict from build(). cam_shift: optional per-operator RULA offset subtracted from held-out RULA."""
    x = np.asarray(x)
    Tn = np.zeros(6)
    Te = np.zeros(6)
    Th = np.zeros(6)
    for s in range(6):
        ops = np.where(x == s)[0]
        a = y[s]
        Tn[s] = D["Hd"][a, ops].sum()
        Te[s] = D["Hdr"][a, ops].sum() - (0 if cam_shift is None else cam_shift[a] * D["Hd"][a, ops].sum())
        Th[s] = D["Hdh"][a, ops].sum()
    return dict(E_max=float((Te / Tn).max()), HAE_worst=float((Th / Tn).max()),
                HAE_pooled=float(Th.sum() / Tn.sum()), C_held=float(Tn.max()), station_E=Te / Tn)


# ----------------------------------------------------------------------------- DP wrappers
def tables(solver, t, e):
    return solver.precompute_station_tables(t, e)


def _bs_T(solver, TT, EE, cand_T, **kw):
    lo, hi, best = 0, len(cand_T) - 1, -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if solver.run_pass(TT, EE, max_T=cand_T[mid], obj_mode=0, **kw) is not None:
            best, hi = mid, mid - 1
        else:
            lo = mid + 1
    return best


def solve_m1_m3(solver, t, e, eps_list=(0.10,), e_for_obj=None):
    """Exact M1 and M3(eps) (same lexicographic rules as ExactDPSolver.solve_crew).
    e_for_obj lets ablations optimise a different exposure matrix than t-matrix."""
    TT, EE = tables(solver, t, e if e_for_obj is None else e_for_obj)
    cand_T, cand_E = np.unique(TT), np.unique(EE)
    i = _bs_T(solver, TT, EE, cand_T)
    cap1 = cand_T[i]
    p = solver.run_pass(TT, EE, max_T=cap1, obj_mode=0)
    x1, y1 = solver.reconstruct_allocation(*p[2:])
    cm1 = max(sum(t[y1[s], a] for a in range(solver.n_ops) if x1[a] == s) for s in range(6))
    res = {"M1": (x1, y1, cm1)}
    for eps in eps_list:
        tcap = (1 + eps) * cm1
        lo, hi, best = 0, len(cand_E) - 1, -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if solver.run_pass(TT, EE, max_T=tcap, max_E=cand_E[mid], obj_mode=1) is not None:
                best, hi = mid, mid - 1
            else:
                lo = mid + 1
        ecap = cand_E[best]
        ct = cand_T[cand_T <= tcap + 1e-9]
        lo, hi, bt = 0, len(ct) - 1, -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if solver.run_pass(TT, EE, max_T=ct[mid], max_E=ecap, obj_mode=0) is not None:
                bt, hi = mid, mid - 1
            else:
                lo = mid + 1
        p = solver.run_pass(TT, EE, max_T=ct[bt], max_E=ecap, obj_mode=0)
        x3, y3 = solver.reconstruct_allocation(*p[2:])
        res["M3_%.2f" % eps] = (x3, y3, None)
    return res


def solve_m2_variance(solver, t, e, step=0.05, polish=6):
    """TRUE workload smoothing: minimise sum_s (T_s - mean T)^2  (= min over tau, allocation of sum_s (T_s - tau)^2).
    For fixed tau the DP is exact. Scan tau on a dense grid; the allocation g(tau) obeys
    var(g) <= var* + 6*(mean(T*) - tau)^2, so the best grid result is within 1.5*step^2 of optimal; then polish by
    alternating tau <- mean(T) (monotone). v4 audit: v1 (5 starts) was suboptimal on 2 of 8 crews; this version is checked
    against full enumeration in tests/verify_m2v_fullscale.py."""
    TT, EE = tables(solver, t, e)
    p0 = solver.run_pass(TT, EE, obj_mode=0)
    x0, y0 = solver.reconstruct_allocation(*p0[2:])
    cm1 = max(sum(t[y0[s], a] for a in range(solver.n_ops) if x0[a] == s) for s in range(6))
    lo = 0.5 * t.min(axis=0).sum() / 6.0
    hi = 2.0 * cm1

    def stats(x, y):
        T = np.array([sum(t[y[s], a] for a in range(solver.n_ops) if x[a] == s) for s in range(6)])
        return T, float(((T - T.mean()) ** 2).sum())

    best, seen = None, set()
    for tau in np.arange(lo, hi, step):
        q = solver.run_pass(np.abs(TT - tau), EE, obj_mode=0)
        x, y = solver.reconstruct_allocation(*q[2:])
        key = (tuple(x), tuple(y))
        if key in seen:
            continue
        seen.add(key)
        T, var = stats(x, y)
        cur = (var, x, y, T.max())
        for _ in range(polish):
            q = solver.run_pass(np.abs(TT - T.mean()), EE, obj_mode=0)
            x2, y2 = solver.reconstruct_allocation(*q[2:])
            T2, var2 = stats(x2, y2)
            if var2 < cur[0] - 1e-12:
                cur = (var2, x2, y2, T2.max()); T = T2
            else:
                break
        if best is None or cur[0] < best[0] - 1e-12:
            best = cur
    return best[1], best[2], best[3]


def opmatch_only(t, e, x1, y1_cmax, eps=0.10):
    """Keep M1's task partition; choose the operator permutation (720) that minimises train E_max s.t. C<=(1+eps)C1."""
    x1 = np.asarray(x1)
    Tm = np.zeros((6, 6))
    Em = np.zeros((6, 6))
    for s in range(6):
        ops = np.where(x1 == s)[0]
        for w in range(6):
            Tm[s, w] = t[w, ops].sum()
            Em[s, w] = (t[w, ops] * e[w, ops]).sum() / Tm[s, w]
    cap = (1 + eps) * y1_cmax
    best = None
    for perm in itertools.permutations(range(6)):
        T = Tm[range(6), perm]
        if T.max() > cap + 1e-9:
            continue
        E = Em[range(6), perm]
        key = (round(E.max(), 9), round(T.max(), 9))
        if best is None or key < best[0]:
            best = (key, perm)
    return x1, list(best[1]) if best else None


# ----------------------------------------------------------------------------- matrix transforms
def additive_parts(m):
    """mu_w (operation mean over operators), alpha_a (operator mean deviation), residual."""
    mu = m.mean(axis=0)
    alpha = (m - mu).mean(axis=1)
    return mu, alpha, m - mu - alpha[:, None]


def eb_shrink(mean, n, sd):
    """Two-way empirical-Bayes shrinkage of cell means towards mu_w + alpha_a (interaction shrunk only).
    Within variance per operation is pooled from the instance SDs; interaction variance by method of moments."""
    mu, alpha, r = additive_parts(mean)
    out = np.empty_like(mean)
    for w in range(mean.shape[1]):
        ok = (n[:, w] >= 2) & np.isfinite(sd[:, w])
        s2 = float(np.sum((n[ok, w] - 1) * sd[ok, w] ** 2) / max(1.0, np.sum(n[ok, w] - 1))) if ok.any() else float(np.nanmean(sd ** 2))
        tau2 = max(float(np.var(r[:, w], ddof=1) - np.mean(s2 / n[:, w])), 1e-4)
        lam = tau2 / (tau2 + s2 / n[:, w])
        out[:, w] = mu[w] + alpha + lam * r[:, w]
    return out


def camera_shift(D):
    """Per-operator RULA offset = mean operator effect of the operator's camera minus grand mean of operator effects.
    Removes ALL between-camera differences (including any genuine one) -> deliberately conservative."""
    _, alpha, _ = additive_parts(D["e"])
    cams = np.array(D["camera"])
    shift = np.zeros(D["n"])
    for c in np.unique(cams):
        shift[cams == c] = alpha[cams == c].mean() - alpha.mean()
    return shift


# ----------------------------------------------------------------------------- inference
def pigeonhole(crews, n_ops, num, den=None, B=2000, seed=2026):
    """Operator-level pigeonhole bootstrap of sum(W num)/sum(W den) (den=1 -> weighted mean).
    Returns point, 95% percentile CI, SE, two-sided bootstrap p, replicate array."""
    crews = np.asarray(crews)
    rng = np.random.default_rng(seed)
    M = rng.multinomial(n_ops, np.ones(n_ops) / n_ops, size=B).astype(np.int32)
    W = M[:, crews].prod(axis=2).astype(float)
    num = np.asarray(num, float)
    den = np.ones_like(num) if den is None else np.asarray(den, float)
    d = W @ den
    ok = d > 0
    st = (W @ num)[ok] / d[ok]
    pt = num.sum() / den.sum()
    lo, hi = np.percentile(st, [2.5, 97.5])
    p = 2 * min((st >= 0).mean(), (st <= 0).mean())
    return dict(point=float(pt), ci=[float(lo), float(hi)], se=float(st.std(ddof=1)),
                p=float(max(p, 1.0 / ok.sum())), n_valid=int(ok.sum()), rep=st)


def holm(pvals):
    """Holm-Bonferroni adjusted p-values (dict name->p)."""
    names = sorted(pvals, key=lambda k: pvals[k])
    m = len(names)
    adj, run = {}, 0.0
    for i, k in enumerate(names):
        run = max(run, min(1.0, (m - i) * pvals[k]))
        adj[k] = run
    return adj
