"""Add M2 (sum-of-squares smoothing) to the cross-fit run (same crews, same CRN uniforms as 19_v5_m4.py) -> results/stage8_v4/v5_m2.parquet"""
import os as _os; _os.makedirs('results/stage8_v4', exist_ok=True)  # clean-checkout safety (v4 audit)
import importlib.util, sys, time
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, '.'); sys.path.insert(0, 'src')
from src.ergo import v4tools as V
from src.ergo.dp_solver import ExactDPSolver
_s = importlib.util.spec_from_file_location('m19', 'src/19_v5_m4.py'); m19 = importlib.util.module_from_spec(_s); _s.loader.exec_module(m19)

def one_split(seed, n_crews=300, reps=5):
    sim = m19.sim07(); D = V.build(seed); solver = ExactDPSolver(V.dag_closure(seed)); P = m19.pools_for(D, seed)
    rng = np.random.default_rng(5000 + seed); seen = set(); crews = []
    while len(crews) < n_crews:
        c = tuple(sorted(rng.choice(D['n'], 6, replace=False).tolist()))
        if c not in seen: seen.add(c); crews.append(c)
    rows = []
    for cid, crew in enumerate(crews):
        crew = list(crew); t, e = D['t'][crew], D['e'][crew]
        TT, EE = V.tables(solver, t, e); p = solver.run_pass(TT, EE, obj_mode=0); a = solver.reconstruct_allocation(*p[2:])
        tp = []
        for r in range(reps):
            U = np.random.default_rng(777000 + seed * 100000 + cid * 10 + r).random((2200, 17)); st = np.zeros((2200, 6))
            for w in range(17):
                d = P[(crew[a[1][a[0][w]]], w)]; st[:, a[0][w]] += d[(U[:, w] * len(d)).astype(int)]
            tp.append(sim.fast_sim_core(st, B=2, warmup_jobs=200, measured_jobs=2000)[0])
        ev = V.evaluate(a[0], [crew[j] for j in a[1]], D)
        dose = ev['HAE_pooled'] * sum(D['Hd'][crew[a[1][s]], [o for o in range(17) if a[0][o] == s]].sum() for s in range(6))
        rows.append(dict(split=seed, crew_id=cid, crew=[D['elig'][j] for j in crew], method='M2', E_max=ev['E_max'], dose=dose, HAE_pooled=ev['HAE_pooled'], C_held=ev['C_held'], thr=float(np.mean(tp))))
    return rows
if __name__ == '__main__':
    with ProcessPoolExecutor(max_workers=10) as ex: res = list(ex.map(one_split, range(10)))
    pd.DataFrame([r for p in res for r in p]).to_parquet('results/stage8_v4/v5_m2.parquet'); print('ok')
