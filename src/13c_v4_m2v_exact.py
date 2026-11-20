"""Recompute M2_variance for all 1,000 crews with the audited (near-exact) solver and replace the rows in partA_per_crew.parquet."""
import os as _os; _os.makedirs('results/stage8_v4', exist_ok=True)  # clean-checkout safety (v4 audit)
import json, sys
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, '.')
from src.ergo import v4tools as V
from src.ergo.dp_solver import ExactDPSolver

def work(cids):
    D = V.build(0); solver = ExactDPSolver(V.dag_closure(0)); crews = [c['crew_indices'] for c in json.load(open('results/stage4_dp/crew_definitions.json'))]; out = []
    for cid in cids:
        crew = crews[cid]; x, y, _ = V.solve_m2_variance(solver, D['t'][crew], D['e'][crew]); ev = V.evaluate(x, [crew[j] for j in y], D)
        t = D['t'][crew]; T = np.array([sum(t[y[s], a] for a in range(17) if x[a] == s) for s in range(6)])
        out.append(dict(crew_id=cid, method='M2_variance', E_max=ev['E_max'], HAE_worst=ev['HAE_worst'], HAE_pooled=ev['HAE_pooled'], C_held=ev['C_held'], E_train=np.nan, C_train=T.max()))
    return out
if __name__ == '__main__':
    with ProcessPoolExecutor(max_workers=10) as ex: res = [r for p in ex.map(work, [list(range(i, 1000, 20)) for i in range(20)]) for r in p]
    A = pd.read_parquet('results/stage8_v4/partA_per_crew.parquet'); old = A[A.method == 'M2_variance'].E_max.mean()
    A = pd.concat([A[A.method != 'M2_variance'], pd.DataFrame(res)]); A.to_parquet('results/stage8_v4/partA_per_crew.parquet')
    print('M2_variance mean E_max old', round(old, 4), 'new', round(pd.DataFrame(res).E_max.mean(), 4))
