"""v5 M4 composite objective + CRN throughput on every cross-fit split."""
import os as _os; _os.makedirs('results/stage8_v4', exist_ok=True)  # clean-checkout safety (v4 audit)
import importlib.util, sys, time
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, '.'); sys.path.insert(0, 'src')
from src.ergo import v4tools as V
from src.ergo.dp_solver import ExactDPSolver

def sim07():
    spec = importlib.util.spec_from_file_location('sim07', 'src/07_run_simpy.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def solve_sum(solver, t, cost_fn, cap):
    TT, EE = cost_fn[0], cost_fn[1]
    return None

def solve_cost(solver, t, e, h, cap, kind):
    TT, EE = V.tables(solver, t, e); _, HH = V.tables(solver, t, h); dose = HH * TT
    if kind == 'pow8': c = EE ** 8
    elif kind == 'dose': c = dose
    elif kind == 'm4': c = (EE / 5.0) ** 8 + dose / 5.0
    c = np.where(TT <= cap + 1e-9, np.sqrt(c), np.inf)
    p = solver.run_pass(c, EE, obj_mode=0)
    return None if p is None else solver.reconstruct_allocation(*p[2:])

def pools_for(D, seed):
    df = V.instances().copy()
    he = df[df['split'] != 'train'] if seed == 0 else df[~df['trial'].isin(set(V.s_dag().split(seed)[0]))]
    pos = {a: i for i, a in enumerate(D['elig'])}; P = {}
    for (a, w), g in he[he['operator'].isin(D['elig'])].groupby(['operator', 'operation_index']):
        P[(pos[int(a)], w)] = g['duration_seconds'].to_numpy()
    return P

def one_split(seed, n_crews=300, reps=5):
    sim = sim07(); D = V.build(seed); solver = ExactDPSolver(V.dag_closure(seed)); P = pools_for(D, seed)
    rng = np.random.default_rng(5000 + seed); seen = set(); crews = []
    while len(crews) < n_crews:
        c = tuple(sorted(rng.choice(D['n'], 6, replace=False).tolist()))
        if c not in seen: seen.add(c); crews.append(c)
    rows = []
    for cid, crew in enumerate(crews):
        crew = list(crew); t, e, h = D['t'][crew], D['e'][crew], D['h'][crew]
        base = V.solve_m1_m3(solver, t, e, (0.10,)); x1, y1, cm1 = base['M1']
        al = {'M1': (x1, y1), 'R0': base['M3_0.10'][:2]}
        for nm, kind, eps in (('R2', 'pow8', .10), ('R4', 'dose', .10), ('M4_0.05', 'm4', .05), ('M4_0.10', 'm4', .10)):
            al[nm] = solve_cost(solver, t, e, h, (1 + eps) * cm1, kind)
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
    df = pd.DataFrame([r for p in res for r in p]); df.to_parquet('results/stage8_v4/v5_m4.parquet')
    print(df.groupby('method')[['E_max', 'dose', 'HAE_pooled', 'C_held', 'thr']].mean().round(5).to_string(), round(time.time() - t0), 's')
