"""Sensitivity of M4(0.10) to the barrier exponent p in (E/5)^p (the paper uses p = 8): p in {2, 4, 8, 16, 32}.
Seed-0 split, 1,000 v3 crews, original scoring, held-out evaluation, operator pigeonhole CIs.
Output: results/stage9_measurement/m4_exponent_sensitivity.csv"""
import os as _os; _os.makedirs('results/stage9_measurement', exist_ok=True)
import json, sys, time
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, '.'); sys.path.insert(0, 'src')
from src.ergo import v4tools as V
from src.ergo.dp_solver import ExactDPSolver
PS = (2, 4, 8, 16, 32)


def solve(solver, t, e, h, cap, p):
    TT, EE = V.tables(solver, t, e); _, HH = V.tables(solver, t, h); dose = HH * TT
    c = np.where(TT <= cap + 1e-9, np.sqrt((EE / 5.0) ** p + dose / 5.0), np.inf)
    q = solver.run_pass(c, EE, obj_mode=0); return solver.reconstruct_allocation(*q[2:])


def work(cids):
    D = V.build(0); solver = ExactDPSolver(V.dag_closure(0)); crews = [c['crew_indices'] for c in json.load(open('results/stage4_dp/crew_definitions.json'))]; rows = []
    for cid in cids:
        crew = crews[cid]; t, e, h = D['t'][crew], D['e'][crew], D['h'][crew]; x1, y1, cm1 = V.solve_m1_m3(solver, t, e, (0.10,))['M1']
        al = {'M1': (x1, y1)}; al.update({f'M4_p{p}': solve(solver, t, e, h, 1.10 * cm1, p) for p in PS})
        for m, a in al.items():
            ev = V.evaluate(a[0], [crew[j] for j in a[1]], D)
            dose = ev['HAE_pooled'] * sum(D['Hd'][crew[a[1][s]], [o for o in range(17) if a[0][o] == s]].sum() for s in range(6))
            rows.append(dict(crew_id=cid, method=m, E_max=ev['E_max'], dose=dose, HAE_pooled=ev['HAE_pooled'], C_held=ev['C_held']))
    return rows


if __name__ == '__main__':
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=10) as ex: df = pd.DataFrame([r for p in ex.map(work, [list(range(i, 1000, 10)) for i in range(10)]) for r in p])
    crews = np.array([c['crew_indices'] for c in json.load(open('results/stage4_dp/crew_definitions.json'))]); P = {c: df.pivot(index='crew_id', columns='method', values=c) for c in ['E_max', 'dose', 'HAE_pooled']}; out = []
    for p in PS:
        m = f'M4_p{p}'; row = dict(exponent=p)
        for c, sc in (('E_max', 1), ('dose', 1), ('HAE_pooled', 100)):
            r = V.pigeonhole(crews, 25, (P[c][m] - P[c]['M1']).to_numpy(), B=2000); row[c] = f"{r['point']*sc:+.3f} [{r['ci'][0]*sc:+.3f}, {r['ci'][1]*sc:+.3f}]"
        row['HAE_rel_pct'] = round(100 * (P['HAE_pooled'][m].mean() / P['HAE_pooled']['M1'].mean() - 1), 1); out.append(row)
    pd.DataFrame(out).to_csv('results/stage9_measurement/m4_exponent_sensitivity.csv', index=False); print(pd.DataFrame(out).to_string(index=False), round(time.time() - t0), 's')
