"""v4 inference over Parts A-D with operator-level pigeonhole bootstrap, Holm adjustment within declared families,
ratio-of-means throughput, proportion of crews helped/harmed. Output: results/stage8_v4/v4_inference.json"""
import os as _os; _os.makedirs('results/stage8_v4', exist_ok=True)  # clean-checkout safety (v4 audit)
import json, sys
import numpy as np, pandas as pd
sys.path.insert(0, '.')
from src.ergo import v4tools as V

OUT = {}
crews25 = np.array([c['crew_indices'] for c in json.load(open('results/stage4_dp/crew_definitions.json'))])

def contrast(df, a, b, col, crews, n, key=None, B=2000):
    pa = df[df.method == a].set_index('crew_id')[col].sort_index(); pb = df[df.method == b].set_index('crew_id')[col].sort_index()
    d = (pa - pb).to_numpy()
    r = V.pigeonhole(crews, n, d, B=B)
    helped = V.pigeonhole(crews, n, (d < -1e-9).astype(float), B=B); harmed = V.pigeonhole(crews, n, (d > 1e-9).astype(float), B=B)
    return dict(contrast=f'{a} - {b}', metric=col, mean=r['point'], ci=r['ci'], se=r['se'], p=r['p'],
                frac_helped=helped['point'], frac_helped_ci=helped['ci'], frac_harmed=harmed['point'], frac_harmed_ci=harmed['ci'])

# ---------------- Part A
A = pd.read_parquet('results/stage8_v4/partA_per_crew.parquet')
OUT['A_means'] = A.groupby('method')[['E_max', 'HAE_worst', 'HAE_pooled', 'C_held', 'E_train', 'C_train']].mean().round(4).to_dict('index')
fam1 = [contrast(A, f'M3_{e}', 'M1', 'E_max', crews25, 25) for e in ('0.00', '0.05', '0.10', '0.20')]
adj = V.holm({c['contrast']: c['p'] for c in fam1})
for c in fam1: c['p_holm'] = adj[c['contrast']]
OUT['A_primary_family_holm'] = fam1
sp = [('M2_sumT2', 'M1'), ('M2_variance', 'M1'), ('M3_0.10', 'M2_variance'), ('M3_0.10', 'ABL_taskonly_poolE'), ('M3_0.10', 'ABL_opmatch_only'),
      ('ABL_taskonly_poolE', 'M1'), ('ABL_opmatch_only', 'M1'), ('PLACEBO_shuffledE', 'M1'), ('M3_0.10_shrunk', 'M1'),
      ('M3_0.10_shrunk', 'M1_shrunk'), ('M3_0.10_shrunkE', 'M1'), ('M3_0.05_shrunkE', 'M1'), ('M3_0.20_shrunkE', 'M1'), ('M3_0.10_shrunkE', 'M3_0.10'), ('CAM_M3_0.10', 'CAM_M1')]
OUT['A_ablations'] = [contrast(A, a, b, 'E_max', crews25, 25) for a, b in sp]
OUT['A_HAE'] = [contrast(A, 'M3_0.10', 'M1', c, crews25, 25) for c in ('HAE_pooled', 'HAE_worst')]
# in-sample (train) optimism: train-matrix E_max gain vs held-out gain
OUT['A_optimism_M3_0.10'] = dict(
    train_gain=float((A[A.method == 'M3_0.10'].E_train.mean() - A[A.method == 'M1'].E_train.mean())),
    heldout_gain=float(A[A.method == 'M3_0.10'].E_max.mean() - A[A.method == 'M1'].E_max.mean()))
# operator-attribution table: is any single operator driving the result? leave-one-operator-out
d = (A[A.method == 'M3_0.10'].set_index('crew_id').E_max - A[A.method == 'M1'].set_index('crew_id').E_max).sort_index().to_numpy()
loo = []
for o in range(25):
    keep = ~(crews25 == o).any(axis=1); loo.append(float(d[keep].mean()))
OUT['A_leave_one_operator_out_dE'] = dict(min=min(loo), max=max(loo), per_operator=loo)

# ---------------- Part B/C
Bd = pd.read_parquet('results/stage8_v4/partB_seeds.parquet'); rows = []
for g, df in Bd.groupby('group'):
    crews = np.array(df[df.method == 'M1'].sort_values('crew_id').crew.tolist()); n = int(df.n_pool.iloc[0])
    for e in ('0.05', '0.10', '0.20'):
        c = contrast(df, f'M3_{e}', 'M1', 'E_max', crews, n, B=1000)
        c.update(group=g, n_pool=n, train_gain=float(df[df.method == f'M3_{e}'].E_train.mean() - df[df.method == 'M1'].E_train.mean()))
        rows.append(c)
OUT['B_heldout_by_split_or_dag'] = rows
Cd = pd.read_parquet('results/stage8_v4/partC_within_camera.parquet'); rows = []
for g, df in Cd.groupby('group'):
    crews = np.array(df[df.method == 'M1'].sort_values('crew_id').local.tolist()); n = int(df.pool_cam.iloc[0])
    c = contrast(df, 'M3_0.10', 'M1', 'E_max', crews, n, B=1000); c.update(group=g, n_pool=n, n_crews=len(crews)); rows.append(c)
OUT['C_within_camera'] = rows

# ---------------- Part D
D = pd.read_parquet('results/stage8_v4/partD_crn_throughput.parquet'); rows = []
for B in (1, 2, 5):
    for m in ('M2', 'M3_0.00', 'M3_0.05', 'M3_0.10', 'M3_0.20'):
        s = D[D.B == B]; a = s[s.method == m].set_index('crew_id').throughput.sort_index().to_numpy(); b = s[s.method == 'M1'].set_index('crew_id').throughput.sort_index().to_numpy()
        r = V.pigeonhole(crews25, 25, a - b, den=b, B=2000)
        rel = (a / b - 1)
        rows.append(dict(B=B, method=m, ratio_of_means_change=r['point'], ci=r['ci'], mean_of_crew_rel_change=float(rel.mean()),
                         median_crew_rel_change=float(np.median(rel)), p5=float(np.percentile(rel, 5)), p95=float(np.percentile(rel, 95))))
OUT['D_throughput_CRN'] = rows
w = D[(D.B == 2)].pivot(index='crew_id', columns='method', values='wip')
OUT['D_mean_wip_B'] = D.groupby(['method', 'B']).wip.mean().round(3).unstack().to_dict('index')
json.dump(OUT, open('results/stage8_v4/v4_inference.json', 'w'), indent=1, default=float)
print('written')
