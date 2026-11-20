"""v4 Part A: same 1,000 crews / primary DAG / seed-0 split as v3, with
(1) a TRUE variance-smoothing baseline (M2v), (2) ablations of M3(0.10): exposure-agnostic-operator (pooled E, task partition only),
operator-matching-only, shuffled-E placebo, (3) empirical-Bayes shrinkage of the train matrices, (4) camera-neutralised exposure.
Every variant is evaluated on the SAME held-out data with the analytic (noise-free) equivalent of the DES posture metrics.
Output: results/stage8_v4/partA_per_crew.parquet"""
import os as _os; _os.makedirs('results/stage8_v4', exist_ok=True)  # clean-checkout safety (v4 audit)
import json, sys, time
import numpy as np, pandas as pd
sys.path.insert(0, '.')
from src.ergo import v4tools as V
from src.ergo.dp_solver import ExactDPSolver

D = V.build(0)
pos = {o: i for i, o in enumerate(D['elig'])}
solver = ExactDPSolver(V.dag_closure(0))
crews = [c['crew_indices'] for c in json.load(open('results/stage4_dp/crew_definitions.json'))]
assert [D['elig'][i] for i in crews[0]] == json.load(open('results/stage4_dp/crew_definitions.json'))[0]['operator_ids']

t_all, e_all = D['t'], D['e']
t_sh = V.eb_shrink(t_all, D['nt'], D['tsd'])
e_sh = V.eb_shrink(e_all, D['nt'], D['esd'])
e_pool = np.tile(e_all.mean(axis=0), (D['n'], 1))           # operator-agnostic exposure (task effect only)
shift = V.camera_shift(D)
e_cam = e_all - shift[:, None]
print('camera shift per operator (min,max):', shift.min().round(3), shift.max().round(3))
rows = []

def train_eval(x, y, t, e):
    Tm = np.array([sum(t[y[s], a] for a in range(17) if x[a] == s) for s in range(6)])
    Em = np.array([sum(t[y[s], a] * e[y[s], a] for a in range(17) if x[a] == s) for s in range(6)]) / Tm
    return Em.max(), Tm.max()

def rec(cid, name, x, y_loc, crew, cam=False, ref_t=t_all, ref_e=e_all):
    y_glob = [crew[j] for j in y_loc]
    ev = V.evaluate(x, y_glob, D, cam_shift=shift if cam else None)
    te, tc = train_eval(x, y_glob, t_all, e_cam if cam else e_all)
    rows.append(dict(crew_id=cid, method=name, E_max=ev['E_max'], HAE_worst=ev['HAE_worst'], HAE_pooled=ev['HAE_pooled'],
                     C_held=ev['C_held'], E_train=te, C_train=tc))

t0 = time.time()
for cid, crew in enumerate(crews):
    t, e = t_all[crew], e_all[crew]
    eps = (0.0, 0.05, 0.10, 0.20)
    R = V.solve_m1_m3(solver, t, e, eps)
    x1, y1, cm1 = R['M1']
    rec(cid, 'M1', x1, y1, crew)
    for ep in eps:
        x, y, _ = R['M3_%.2f' % ep]
        rec(cid, 'M3_%.2f' % ep, x, y, crew)
    TT, EE = V.tables(solver, t, e)
    p = solver.run_pass(TT, EE, obj_mode=0)
    x2, y2 = solver.reconstruct_allocation(*p[2:]); rec(cid, 'M2_sumT2', x2, y2, crew)
    x2v, y2v, _ = V.solve_m2_variance(solver, t, e); rec(cid, 'M2_variance', x2v, y2v, crew)
    # ablation: exposure not operator specific (task partition + speed-based operator choice only)
    xp, yp, _ = V.solve_m1_m3(solver, t, e, (0.10,), e_for_obj=e_pool[crew])['M3_0.10']; rec(cid, 'ABL_taskonly_poolE', xp, yp, crew)
    # ablation: keep M1 partition, re-match operators only
    xo, yo = V.opmatch_only(t, e, x1, cm1, 0.10)
    if yo is not None: rec(cid, 'ABL_opmatch_only', xo, yo, crew)
    # placebo: shuffle exposure across operators within each operation (destroys real signal, keeps selection mechanics)
    rng = np.random.default_rng(7000 + cid)
    e_perm = e_all.copy()
    for w in range(17): e_perm[:, w] = e_all[rng.permutation(D['n']), w]
    xs, ys, _ = V.solve_m1_m3(solver, t, e, (0.10,), e_for_obj=e_perm[crew])['M3_0.10']; rec(cid, 'PLACEBO_shuffledE', xs, ys, crew)
    # empirical-Bayes shrinkage of both matrices
    Rs = V.solve_m1_m3(solver, t_sh[crew], e_sh[crew], (0.10,))
    rec(cid, 'M1_shrunk', Rs['M1'][0], Rs['M1'][1], crew)
    # M3 with shrunk exposure optimised under REAL-t cap would mix scales; use shrunk t consistently
    rec(cid, 'M3_0.10_shrunk', Rs['M3_0.10'][0], Rs['M3_0.10'][1], crew)
    # camera-neutralised exposure (optimise AND evaluate on camera-adjusted RULA)
    Rc = V.solve_m1_m3(solver, t, e_cam[crew], (0.10,))
    rec(cid, 'CAM_M1', Rc['M1'][0], Rc['M1'][1], crew, cam=True)
    rec(cid, 'CAM_M3_0.10', Rc['M3_0.10'][0], Rc['M3_0.10'][1], crew, cam=True)
    if cid % 100 == 0: print(cid, round(time.time() - t0, 1), 's', flush=True)

df = pd.DataFrame(rows)
df.to_parquet('results/stage8_v4/partA_per_crew.parquet')
print(df.groupby('method')[['E_max', 'HAE_worst', 'HAE_pooled', 'C_held', 'E_train', 'C_train']].mean().round(4).to_string())
