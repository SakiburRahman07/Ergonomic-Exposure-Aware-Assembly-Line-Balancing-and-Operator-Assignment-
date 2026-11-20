"""v4 Part A2: empirical-Bayes shrinkage of the EXPOSURE matrix only (durations/cycle-time cap stay raw, so the
throughput-side constraint is identical to v3 and the comparison is at matched cycle-time slack).
Appends method 'M3_0.10_shrunkE' (and eps 0.05/0.20) to partA_per_crew.parquet."""
import os as _os; _os.makedirs('results/stage8_v4', exist_ok=True)  # clean-checkout safety (v4 audit)
import json, sys
import numpy as np, pandas as pd
sys.path.insert(0, '.')
from src.ergo import v4tools as V
from src.ergo.dp_solver import ExactDPSolver
D = V.build(0); solver = ExactDPSolver(V.dag_closure(0))
crews = [c['crew_indices'] for c in json.load(open('results/stage4_dp/crew_definitions.json'))]
e_sh = V.eb_shrink(D['e'], D['nt'], D['esd'])
print('mean |E - E_shrunk|', np.abs(D['e'] - e_sh).mean().round(3), ' interaction sd raw vs shrunk', V.additive_parts(D['e'])[2].std().round(3), V.additive_parts(e_sh)[2].std().round(3))
rows = []
for cid, crew in enumerate(crews):
    t, e = D['t'][crew], D['e'][crew]
    R = V.solve_m1_m3(solver, t, e, (0.05, 0.10, 0.20), e_for_obj=e_sh[crew])
    for k, (x, y, _) in R.items():
        if k == 'M1': continue
        yg = [crew[j] for j in y]; ev = V.evaluate(x, yg, D)
        Tm = np.array([sum(t[y[s], a] for a in range(17) if x[a] == s) for s in range(6)])
        rows.append(dict(crew_id=cid, method=k + '_shrunkE', E_max=ev['E_max'], HAE_worst=ev['HAE_worst'], HAE_pooled=ev['HAE_pooled'],
                         C_held=ev['C_held'], E_train=np.nan, C_train=Tm.max()))
A = pd.read_parquet('results/stage8_v4/partA_per_crew.parquet')
A = A[~A.method.str.endswith('shrunkE')]
pd.concat([A, pd.DataFrame(rows)]).to_parquet('results/stage8_v4/partA_per_crew.parquet')
print(pd.DataFrame(rows).groupby('method')[['E_max', 'HAE_worst', 'C_held', 'C_train']].mean().round(4))
