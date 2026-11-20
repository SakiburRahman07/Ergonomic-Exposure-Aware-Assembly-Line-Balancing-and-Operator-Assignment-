"""v6: re-run M1 / M3(0.10) / M4(0.05) / M4(0.10) on the 1,000 v3 crews under each scoring variant (held-out evaluation)."""
import os as _os; _os.makedirs('results/stage9_measurement', exist_ok=True)  # clean-checkout safety (v4 audit)
import importlib.util, json, sys, time
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, '.'); sys.path.insert(0, 'src')
from src.ergo import v4tools as V
from src.ergo.dp_solver import ExactDPSolver
_s = importlib.util.spec_from_file_location('m19', 'src/19_v5_m4.py'); m19 = importlib.util.module_from_spec(_s); _s.loader.exec_module(m19)

def run(variant):
    V.INST = f'results/stage9_measurement/instances_{variant}.csv'; V._INST = None
    D = V.build(0); solver = ExactDPSolver(V.dag_closure(0))
    crews = [c['crew_indices'] for c in json.load(open('results/stage4_dp/crew_definitions.json'))]
    assert D['n'] == 25
    rows = []
    for cid, crew in enumerate(crews):
        t, e, h = D['t'][crew], D['e'][crew], D['h'][crew]
        base = V.solve_m1_m3(solver, t, e, (0.10,)); x1, y1, cm1 = base['M1']
        al = {'M1': (x1, y1), 'M3_0.10': base['M3_0.10'][:2], 'M4_0.05': m19.solve_cost(solver, t, e, h, 1.05 * cm1, 'm4'), 'M4_0.10': m19.solve_cost(solver, t, e, h, 1.10 * cm1, 'm4')}
        for m, a in al.items():
            ev = V.evaluate(a[0], [crew[j] for j in a[1]], D)
            dose = ev['HAE_pooled'] * sum(D['Hd'][crew[a[1][s]], [o for o in range(17) if a[0][o] == s]].sum() for s in range(6))
            rows.append(dict(variant=variant, crew_id=cid, method=m, E_max=ev['E_max'], dose=dose, HAE_pooled=ev['HAE_pooled'], C_held=ev['C_held']))
    return rows

if __name__ == '__main__':
    t0 = time.time(); names = ['base', 'mu0', 'neck', 'mean', 'core', 'best']
    with ProcessPoolExecutor(max_workers=6) as ex: res = list(ex.map(run, names))
    df = pd.DataFrame([r for p in res for r in p]); df.to_parquet('results/stage9_measurement/v6_variants.parquet')
    crews = np.array([c['crew_indices'] for c in json.load(open('results/stage4_dp/crew_definitions.json'))]); out = []
    for v in names:
        d = df[df.variant == v]; P = {c: d.pivot(index='crew_id', columns='method', values=c) for c in ['E_max', 'dose', 'HAE_pooled']}
        m1 = P['E_max']['M1'].mean()
        for m in ['M3_0.10', 'M4_0.05', 'M4_0.10']:
            row = dict(variant=v, method=m, M1_Emax=round(m1, 3))
            for c in ['E_max', 'dose', 'HAE_pooled']:
                r = V.pigeonhole(crews, 25, (P[c][m] - P[c]['M1']).to_numpy(), B=2000); row[c] = f"{r['point']:+.3f} [{r['ci'][0]:+.3f},{r['ci'][1]:+.3f}]"
            out.append(row)
    pd.DataFrame(out).to_csv('results/stage9_measurement/v6_summary.csv', index=False)
    print(pd.DataFrame(out).to_string(index=False), round(time.time() - t0), 's')
