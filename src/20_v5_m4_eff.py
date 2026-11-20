"""v5: variance-aware (throughput-aware) cycle cap and zero-slack M4. See PROPOSAL_AMENDED_v5_PREDECLARATION.md."""
import os as _os; _os.makedirs('results/stage8_v4', exist_ok=True)  # clean-checkout safety (v4 audit)
import sys, time
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, '.'); sys.path.insert(0, 'src')
from src.ergo import v4tools as V
from src.ergo.dp_solver import ExactDPSolver
import importlib.util
_s = importlib.util.spec_from_file_location('m19', 'src/19_v5_m4.py'); m19 = importlib.util.module_from_spec(_s); _s.loader.exec_module(m19)
KAPPA = 1.0

def op_cv(D):
    cv = np.zeros(17)
    for w in range(17):
        ok = (D['nt'][:, w] >= 2) & np.isfinite(D['tsd'][:, w]) & (D['t'][:, w] > 0)
        r = (D['tsd'][ok, w] / D['t'][ok, w]) ** 2; k = D['nt'][ok, w] - 1
        cv[w] = np.sqrt((r * k).sum() / k.sum())
    return cv

def eff_table(solver, t, cv, TT):
    VAR = np.zeros_like(TT)
    for tr, ops in enumerate(solver.trans_ops):
        for w in range(solver.n_workers): VAR[tr, w] = sum((cv[a] * t[w, a]) ** 2 for a in ops)
    return TT + KAPPA * np.sqrt(VAR)

def solve_eff(solver, t, e, h, cv, eps, kind):
    TT, EE = V.tables(solver, t, e); _, HH = V.tables(solver, t, h); TE = eff_table(solver, t, cv, TT)
    cand = np.unique(TE); lo, hi, best = 0, len(cand) - 1, -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if solver.run_pass(TE, EE, max_T=cand[mid], obj_mode=0) is not None: best, hi = mid, mid - 1
        else: lo = mid + 1
    c_eff = cand[best]
    if kind == 'm1':
        p = solver.run_pass(TE, EE, max_T=c_eff, obj_mode=0)
    else:
        dose = HH * TT; c = (EE / 5.0) ** 8 + dose / 5.0
        c = np.where(TE <= (1 + eps) * c_eff + 1e-9, np.sqrt(c), np.inf); p = solver.run_pass(c, EE, obj_mode=0)
    return solver.reconstruct_allocation(*p[2:])

def one_split(seed, n_crews=300, reps=5):
    sim = m19.sim07(); D = V.build(seed); solver = ExactDPSolver(V.dag_closure(seed)); P = m19.pools_for(D, seed); cv = op_cv(D)
    rng = np.random.default_rng(5000 + seed); seen = set(); crews = []
    while len(crews) < n_crews:
        c = tuple(sorted(rng.choice(D['n'], 6, replace=False).tolist()))
        if c not in seen: seen.add(c); crews.append(c)
    rows = []
    for cid, crew in enumerate(crews):
        crew = list(crew); t, e, h = D['t'][crew], D['e'][crew], D['h'][crew]
        base = V.solve_m1_m3(solver, t, e, (0.10,)); x1, y1, cm1 = base['M1']
        al = {'M1': (x1, y1), 'M1eff': solve_eff(solver, t, e, h, cv, 0, 'm1'),
              'M4_0.00': m19.solve_cost(solver, t, e, h, cm1, 'm4'), 'M4_0.05': m19.solve_cost(solver, t, e, h, 1.05 * cm1, 'm4'),
              'M4eff_0.05': solve_eff(solver, t, e, h, cv, .05, 'm4'), 'M4eff_0.10': solve_eff(solver, t, e, h, cv, .10, 'm4')}
        tp = {m: [] for m in al}
        for r in range(reps):
            U = np.random.default_rng(777000 + seed * 100000 + cid * 10 + r).random((2200, 17))
            for m, a in al.items():
                st = np.zeros((2200, 6))
                for w in range(17):
                    d = P[(crew[a[1][a[0][w]]], w)]; st[:, a[0][w]] += d[(U[:, w] * len(d)).astype(int)]
                tp[m].append(sim.fast_sim_core(st, B=2, warmup_jobs=200, measured_jobs=2000)[0])
        for m, a in al.items():
            ev = V.evaluate(a[0], [crew[j] for j in a[1]], D)
            dose = ev['HAE_pooled'] * sum(D['Hd'][crew[a[1][s]], [o for o in range(17) if a[0][o] == s]].sum() for s in range(6))
            rows.append(dict(split=seed, crew_id=cid, crew=[D['elig'][j] for j in crew], method=m, E_max=ev['E_max'], dose=dose,
                             HAE_pooled=ev['HAE_pooled'], C_held=ev['C_held'], thr=float(np.mean(tp[m]))))
    return rows

if __name__ == '__main__':
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=10) as ex: res = list(ex.map(one_split, range(10)))
    df = pd.DataFrame([r for p in res for r in p]); df.to_parquet('results/stage8_v4/v5_m4_eff.parquet')
    print(df.groupby('method')[['E_max', 'dose', 'HAE_pooled', 'C_held', 'thr']].mean().round(5).to_string(), round(time.time() - t0), 's')
