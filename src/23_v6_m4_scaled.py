import os as _os; _os.makedirs('results/stage9_measurement', exist_ok=True)  # clean-checkout safety (v4 audit)
import importlib.util, json, sys, time
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, '.'); sys.path.insert(0, 'src')
from src.ergo import v4tools as V
from src.ergo.dp_solver import ExactDPSolver

def solve_scaled(solver, t, e, h, cap, E1, D1):
    TT, EE = V.tables(solver, t, e); _, HH = V.tables(solver, t, h); dose = HH * TT
    c = (EE / E1) ** 8 + dose / (D1 / 6.0)
    c = np.where(TT <= cap + 1e-9, np.sqrt(c), np.inf)
    p = solver.run_pass(c, EE, obj_mode=0)
    return solver.reconstruct_allocation(*p[2:])

def run(variant):
    V.INST = f'results/stage9_measurement/instances_{variant}.csv'; V._INST = None
    D = V.build(0); solver = ExactDPSolver(V.dag_closure(0))
    crews = [c['crew_indices'] for c in json.load(open('results/stage4_dp/crew_definitions.json'))]; rows = []
    for cid, crew in enumerate(crews):
        t, e, h = D['t'][crew], D['e'][crew], D['h'][crew]
        x1, y1, cm1 = V.solve_m1_m3(solver, t, e, (0.10,))['M1']
        T = np.array([t[y1[s], [o for o in range(17) if x1[o] == s]].sum() for s in range(6)])
        E = np.array([(t[y1[s], ops] * e[y1[s], ops]).sum() for s, ops in enumerate([[o for o in range(17) if x1[o] == s] for s in range(6)])]) / T
        Dz = sum((t[y1[s], ops] * h[y1[s], ops]).sum() for s, ops in enumerate([[o for o in range(17) if x1[o] == s] for s in range(6)]))
        for eps in (0.05, 0.10):
            x, y = solve_scaled(solver, t, e, h, (1 + eps) * cm1, E.max(), Dz)
            ev = V.evaluate(x, [crew[j] for j in y], D)
            dose = ev['HAE_pooled'] * sum(D['Hd'][crew[y[s]], [o for o in range(17) if x[o] == s]].sum() for s in range(6))
            rows.append(dict(variant=variant, crew_id=cid, method=f'M4s_{eps:.2f}', E_max=ev['E_max'], dose=dose, HAE_pooled=ev['HAE_pooled'], C_held=ev['C_held']))
    return rows

if __name__ == '__main__':
    t0 = time.time(); names = ['base', 'mu0', 'neck', 'mean', 'core', 'best']
    with ProcessPoolExecutor(max_workers=6) as ex: res = list(ex.map(run, names))
    new = pd.DataFrame([r for p in res for r in p]); old = pd.read_parquet('results/stage9_measurement/v6_variants.parquet')
    df = pd.concat([old[~old.method.str.startswith('M4s')], new]); df.to_parquet('results/stage9_measurement/v6_variants.parquet')
    crews = np.array([c['crew_indices'] for c in json.load(open('results/stage4_dp/crew_definitions.json'))]); out = []
    for v in names:
        d = df[df.variant == v]; P = {c: d.pivot(index='crew_id', columns='method', values=c) for c in ['E_max', 'dose', 'HAE_pooled']}
        for m in ['M4_0.05', 'M4s_0.05', 'M4_0.10', 'M4s_0.10']:
            row = dict(variant=v, method=m)
            for c in ['E_max', 'dose', 'HAE_pooled']:
                r = V.pigeonhole(crews, 25, (P[c][m] - P[c]['M1']).to_numpy(), B=2000); row[c] = f"{r['point']:+.3f} [{r['ci'][0]:+.3f},{r['ci'][1]:+.3f}]"
            row['HAE_rel%'] = round(100 * (P['HAE_pooled'][m].mean() / P['HAE_pooled']['M1'].mean() - 1), 1)
            out.append(row)
    pd.DataFrame(out).to_csv('results/stage9_measurement/v6_m4s_summary.csv', index=False)
    print(pd.DataFrame(out).to_string(index=False), round(time.time() - t0), 's')
