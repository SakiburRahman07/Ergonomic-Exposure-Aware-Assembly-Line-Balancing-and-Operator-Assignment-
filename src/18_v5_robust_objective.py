"""v5: noise-aware / smooth objectives, repeated cross-fitting (see PROPOSAL_AMENDED_v5_PREDECLARATION.md)."""
import os as _os; _os.makedirs('results/stage8_v4', exist_ok=True)  # clean-checkout safety (v4 audit)
import sys, time
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, '.')
from src.ergo import v4tools as V
from src.ergo.dp_solver import ExactDPSolver

def pooled_se(D, mean, sd_key):
    """SE of a cell mean = pooled within-operation SD / sqrt(n)."""
    sd = D[sd_key]; n = D['nt']; out = np.zeros_like(mean)
    for w in range(17):
        ok = (n[:, w] >= 2) & np.isfinite(sd[:, w])
        s2 = np.sum((n[ok, w] - 1) * sd[ok, w] ** 2) / max(1, np.sum(n[ok, w] - 1))
        out[:, w] = np.sqrt(s2) / np.sqrt(n[:, w])
    return out

def hae_sd(D, seed):
    """within-op SD of hae (train instances) -> need instance data."""
    df = V.instances().copy()
    if seed == 0: tr = df[df['split'] == 'train']
    else: tr = df[df['trial'].isin(set(V.s_dag().split(seed)[0]))]
    tr = tr[tr['operator'].isin(D['elig'])]
    pos = {a: i for i, a in enumerate(D['elig'])}
    sd = np.full((D['n'], 17), np.nan)
    for (a, w), g in tr.groupby(['operator', 'operation_index']):
        if len(g) > 1: sd[pos[int(a)], w] = g['hae'].std(ddof=1)
    return sd

def solve_sum(solver, t, e_obj, cap, kind, h=None):
    TT, EE = V.tables(solver, t, e_obj)
    if kind == 'pow8': c = EE ** 4                     # (E^4)^2 = E^8
    elif kind == 'dose': c = np.sqrt(EE * TT)          # station dose = E*T with e_obj=hae
    c = np.where(TT <= cap + 1e-9, c, np.inf)
    p = solver.run_pass(c, EE, obj_mode=0)
    if p is None: return None
    return solver.reconstruct_allocation(*p[2:])

def one_split(seed, n_crews=300):
    D = V.build(seed); solver = ExactDPSolver(V.dag_closure(seed))
    se_e = pooled_se(D, D['e'], 'esd'); se_h = np.where(np.isfinite(hae_sd(D, seed)), 0, 0)  # placeholder
    sdh = hae_sd(D, seed); n = D['nt']; se_h = np.zeros_like(D['h'])
    for w in range(17):
        ok = (n[:, w] >= 2) & np.isfinite(sdh[:, w])
        s2 = np.sum((n[ok, w] - 1) * sdh[ok, w] ** 2) / max(1, np.sum(n[ok, w] - 1)); se_h[:, w] = np.sqrt(s2) / np.sqrt(n[:, w])
    rng = np.random.default_rng(5000 + seed); seen = set(); crews = []
    while len(crews) < n_crews:
        c = tuple(sorted(rng.choice(D['n'], 6, replace=False).tolist()))
        if c not in seen: seen.add(c); crews.append(c)
    rows = []
    for cid, crew in enumerate(crews):
        crew = list(crew); t = D['t'][crew]; e = D['e'][crew]; h = D['h'][crew]
        eu = {k: (D['e'] + k * se_e)[crew] for k in (0.5, 1.0, 1.5)}; hu = (D['h'] + se_h)[crew]
        base = V.solve_m1_m3(solver, t, e, (0.10,)); x1, y1, cm1 = base['M1']; cap = 1.10 * cm1
        allocs = {'M1': (x1, y1), 'R0': base['M3_0.10'][:2]}
        for k in (0.5, 1.0, 1.5): allocs['R1_k%.1f' % k] = V.solve_m1_m3(solver, t, e, (0.10,), e_for_obj=eu[k])['M3_0.10'][:2]
        allocs['R2'] = solve_sum(solver, t, e, cap, 'pow8'); allocs['R3'] = solve_sum(solver, t, eu[1.0], cap, 'pow8')
        allocs['R4'] = solve_sum(solver, t, h, cap, 'dose'); allocs['R5'] = solve_sum(solver, t, hu, cap, 'dose')
        for m, a in allocs.items():
            if a is None: continue
            ev = V.evaluate(a[0], [crew[j] for j in a[1]], D)
            rows.append(dict(split=seed, crew_id=cid, crew=[D['elig'][j] for j in crew], method=m, E_max=ev['E_max'], HAE_pooled=ev['HAE_pooled'],
                             dose=ev['HAE_pooled'] * sum(D['Hd'][crew[a[1][s]], [o for o in range(17) if a[0][o] == s]].sum() for s in range(6)), C_held=ev['C_held']))
    return rows

if __name__ == '__main__':
    t0 = time.time()
    with ProcessPoolExecutor(max_workers=10) as ex: res = list(ex.map(one_split, range(10)))
    df = pd.DataFrame([r for part in res for r in part]); df.to_parquet('results/stage8_v4/v5_crossfit.parquet')
    print(df.groupby('method')[['E_max', 'dose', 'HAE_pooled', 'C_held']].mean().round(4).to_string(), round(time.time() - t0), 's')
