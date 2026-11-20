"""Reproduces results/stage8_v4/final_method_table.csv (M1-M4 cross-fit table) and the v5 contrasts quoted in the paper:
M4 eps sweep incl. zero slack, M4eff (variance-aware cap) and M1eff. Inputs: v5_m4.parquet, v5_m2.parquet, v5_m4_eff.parquet, v5_crossfit.parquet."""
import os as _os; _os.makedirs('results/stage8_v4', exist_ok=True)  # clean-checkout safety (v4 audit)
import sys, numpy as np, pandas as pd, json
sys.path.insert(0, '.')
from src.ergo import v4tools as V

def stack(df):
    ids = sorted({o for c in df.crew for o in c}); ix = {o: i for i, o in enumerate(ids)}; n = len(ids)
    base = df[df.method == 'M1'].set_index(['split', 'crew_id']); crews = np.array([[ix[o] for o in c] for c in base.crew])
    P = {c: df.pivot_table(index=['split', 'crew_id'], columns='method', values=c).loc[base.index] for c in ['E_max', 'dose', 'HAE_pooled', 'thr', 'C_held'] if c in df.columns}
    return crews, n, P

def contrast(crews, n, P, col, a, b, ratio=False):
    d = (P[col][a] - P[col][b]).to_numpy(); r = V.pigeonhole(crews, n, d, den=P[col][b].to_numpy() if ratio else None, B=2000)
    return dict(est=r['point'], lo=r['ci'][0], hi=r['ci'][1], helped=float(np.mean(d < -1e-9)), harmed=float(np.mean(d > 1e-9)))

out = {}
df = pd.concat([pd.read_parquet('results/stage8_v4/v5_m4.parquet'), pd.read_parquet('results/stage8_v4/v5_m2.parquet')])
df = df[df.method.isin(['M1', 'M2', 'R0', 'M4_0.05', 'M4_0.10'])].copy(); df['method'] = df.method.replace({'R0': 'M3_0.10'})
crews, n, P = stack(df); rows = []
for m in ['M1', 'M2', 'M3_0.10', 'M4_0.05', 'M4_0.10']:
    row = dict(method=m, E_max=round(P['E_max'][m].mean(), 3), dose=round(P['dose'][m].mean(), 1), HAE_pooled=round(100 * P['HAE_pooled'][m].mean(), 1), thr=round(P['thr'][m].mean(), 5))
    if m != 'M1':
        for c, s in (('E_max', 1), ('dose', 1), ('HAE_pooled', 100)):
            r = contrast(crews, n, P, c, m, 'M1'); row['d_' + c] = f"{r['est']*s:+.3f} [{r['lo']*s:+.3f}, {r['hi']*s:+.3f}]"
            if c == 'E_max': row['helped'] = f"{r['helped']*100:.0f}% / {r['harmed']*100:.0f}%"
        r = contrast(crews, n, P, 'thr', m, 'M1', True); row['d_thr'] = f"{r['est']*100:+.1f}% [{r['lo']*100:+.1f}, {r['hi']*100:+.1f}]"
    rows.append(row)
pd.DataFrame(rows).to_csv('results/stage8_v4/final_method_table.csv', index=False)
# eff / zero-slack addendum
d2 = pd.read_parquet('results/stage8_v4/v5_m4_eff.parquet'); crews, n, P = stack(d2); add = {}
for a in ['M1eff', 'M4_0.00', 'M4_0.05', 'M4eff_0.05', 'M4eff_0.10']:
    add[a] = {c: contrast(crews, n, P, c, a, 'M1', c == 'thr') for c in ['E_max', 'dose', 'HAE_pooled', 'thr']}
for a in ['M4eff_0.05', 'M4eff_0.10']: add[a + '_vs_M1eff'] = {c: contrast(crews, n, P, c, a, 'M1eff', c == 'thr') for c in ['E_max', 'dose', 'thr']}
json.dump(add, open('results/stage8_v4/v5_eff_contrasts.json', 'w'), indent=1)
# v5 robust-objective contrasts (R0..R5)
d3 = pd.read_parquet('results/stage8_v4/v5_crossfit.parquet'); crews, n, P = stack(d3); rob = {}
for a in ['R0', 'R1_k1.0', 'R2', 'R3', 'R4', 'R5']: rob[a + '_vs_M1'] = {c: contrast(crews, n, P, c, a, 'M1') for c in ['E_max', 'dose']}
for a in ['R1_k1.0', 'R2', 'R3', 'R4']: rob[a + '_vs_R0'] = {c: contrast(crews, n, P, c, a, 'R0') for c in ['E_max', 'dose']}
json.dump(rob, open('results/stage8_v4/v5_robust_contrasts.json', 'w'), indent=1); print('ok')
