"""Operator rotation study v2 (replaces the conclusions of simulate_dynamic_rotation.py / simulate_rotation_intervals.py).

Why v2: the v1 'rotation' staffed stations with cyclically shifted workers while keeping task sets optimised for the ORIGINAL
operator-station pairs. A fixed, non-rotating mismatched assignment loses as much throughput (28-45%), so v1's throughput collapse
was an operator-station MISMATCH effect, not a rotation effect. v1 also labelled job counts as hours (2,000 jobs ~ 11 h, not 8 h),
omitted the peak-exposure results, and reported no uncertainty.

v2 compares, on the SAME crews with COMMON random numbers (shared U[job, operation]):
  M1_static      : v3 min-cycle-time allocation
  M3_static      : v3 M3(0.10) allocation
  naive_rotation : M3 partition, cyclic worker offsets per period (the v1 policy)
  ergo_rotation_eXX : M3 partition, per-period worker permutations chosen on TRAIN data among those whose train C_max <= (1+XX%)*C_max(M1),
                   greedily minimising the worst worker's average exposure (rotation that respects a throughput cap; XX = 10, 25, 50)
  mismatch_static: M3 partition with each fixed cyclic offset 1..5, averaged (control: mismatch without rotation)
Periods are defined by job counts (4 x 500 measured jobs after a 200-job warm-up); elapsed hours are MEASURED from the simulation.
Outcomes per crew: throughput, peak worker shift-average exposure E, pooled share of time at RULA>=5 (HAE), measured shift hours.
Inference: operator-level pigeonhole bootstrap over crews.
Output: results/experiments/rotation_v2_per_crew.parquet, rotation_v2_summary.json
"""
import os as _os; _os.makedirs('results/experiments', exist_ok=True)
import importlib.util, itertools, json, sys, time
import numpy as np, pandas as pd
sys.path.insert(0, '.')
from src.ergo import v4tools as V

spec = importlib.util.spec_from_file_location('s07', 'src/07_run_simpy.py'); s07 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s07)
POOLS = json.load(open('results/stage3_segments/heldout_evaluation_pools.json'))
MM = json.load(open('results/stage3_segments/train_optimization_matrices.json'))
OPN = MM['operation_names']; ELIG = MM['eligible_operators']; T_TR = np.array(MM['t_train_matrix_seconds']); E_TR = np.array(MM['E_train_matrix_rula'])
CREWS = json.load(open('results/stage4_dp/crew_definitions.json'))
A = pd.read_parquet('results/stage4_dp/dp_allocations_1000crews.parquet'); A = A[A.dag == 'primary_train_seed0_100']
PERMS = list(itertools.permutations(range(6)))
WARM, MEAS, K, EPS, REPS, NCREW = 200, 2000, 4, 0.10, 10, 300
PER = MEAS // K


def stations(x):
    st = [[] for _ in range(6)]
    for a, s in enumerate(x): st[int(s)].append(a)
    return st


def train_station_tables(tasks, workers):
    """train time / exposure of worker j (0..5 of `workers`) at station s."""
    T = np.zeros((6, 6)); E = np.zeros((6, 6))
    for s in range(6):
        for j, w in enumerate(workers):
            r = ELIG.index(int(w)); tt = T_TR[r, tasks[s]]; T[s, j] = tt.sum(); E[s, j] = (tt * E_TR[r, tasks[s]]).sum() / tt.sum()
    return T, E


def ergo_schedule(T, E, cap):
    """period permutations: period 0 = identity (M3 as optimised); later periods greedily minimise max cumulative mean worker exposure."""
    feas = [p for p in PERMS if max(T[s, p[s]] for s in range(6)) <= cap + 1e-9]
    sched = [tuple(range(6))]; cum = np.zeros(6)
    for s in range(6): cum[sched[0][s]] += E[s, sched[0][s]]
    for k in range(1, K):
        best = None
        for p in feas:
            c = cum.copy()
            for s in range(6): c[p[s]] += E[s, p[s]]
            key = (round((c / (k + 1)).max(), 9), max(T[s, p[s]] for s in range(6)))
            if best is None or key < best[0]: best = (key, p)
        sched.append(best[1])
        for s in range(6): cum[best[1][s]] += E[s, best[1][s]]
    return sched, len(feas)


def simulate(tasks, workers, perm_by_period, U):
    """workers: 6 operator ids; perm_by_period[p][s] = index into workers staffing station s in period p (p=0 also used for warm-up)."""
    NJ = WARM + MEAS; st = np.zeros((NJ, 6)); wt = np.zeros(6); wr = np.zeros(6); wh = np.zeros(6)
    for p in range(K + 1):
        j0, j1 = (0, WARM) if p == 0 else (WARM + (p - 1) * PER, WARM + p * PER); perm = perm_by_period[0 if p == 0 else p - 1]
        for s in range(6):
            wj = perm[s]; op = str(workers[wj])
            for a in tasks[s]:
                pool = POOLS[op][OPN[a]]; d = np.asarray(pool['durations_s']); r = np.asarray(pool['rula_scores']); h = np.asarray(pool['hae_fractions'])
                idx = (U[j0:j1, a] * len(d)).astype(int); dd = d[idx]; st[j0:j1, s] += dd
                if p > 0: wt[wj] += dd.sum(); wr[wj] += (dd * r[idx]).sum(); wh[wj] += (dd * h[idx]).sum()
    tp = s07.fast_sim_core(st, B=2, warmup_jobs=WARM, measured_jobs=MEAS)[0]
    ok = wt > 0
    return tp, float((wr[ok] / wt[ok]).max()), float(wh.sum() / wt.sum()), MEAS / tp / 3600.0


def main():
    t0 = time.time(); rows = []; global NFEAS; NFEAS = []
    for cid in range(NCREW):
        m1 = A[(A.crew_id == cid) & (A.method == 'M1')].iloc[0]; m3 = A[(A.crew_id == cid) & (A.method == 'M3_0.10')].iloc[0]
        tk1, w1 = stations(m1.x_station_of_op), [int(w) for w in m1.y_operator_id]; tk3, w3 = stations(m3.x_station_of_op), [int(w) for w in m3.y_operator_id]
        T3, E3 = train_station_tables(tk3, w3); cap = (1 + EPS) * float(m1.c_max)
        pol = {'M1_static': (tk1, w1, [tuple(range(6))] * K), 'M3_static': (tk3, w3, [tuple(range(6))] * K),
               'naive_rotation': (tk3, w3, [tuple((s + p) % 6 for s in range(6)) for p in range(K)])}
        nfeas = {}
        for eps in (0.10, 0.25, 0.50):          # ergonomic rotation under looser/tighter train-C_max caps
            sched, nfeas[eps] = ergo_schedule(T3, E3, (1 + eps) * float(m1.c_max)); pol[f'ergo_rotation_e{int(round(eps*100))}'] = (tk3, w3, sched)
            NFEAS.append(dict(crew_id=cid, eps=eps, n=nfeas[eps]))
        for o in range(1, 6): pol[f'offset{o}'] = (tk3, w3, [tuple((s + o) % 6 for s in range(6))] * K)
        acc = {k: [] for k in pol}
        for rep in range(REPS):
            U = np.random.default_rng(880000 + cid * 100 + rep).random((WARM + MEAS, 17))
            for k, (tk, wk, pm) in pol.items(): acc[k].append(simulate(tk, wk, pm, U))
        for k in pol:
            a = np.mean(acc[k], axis=0); rows.append(dict(crew_id=cid, policy=k, thr=a[0], peak_E=a[1], hae=a[2], hours=a[3], crew=[int(c) for c in CREWS[cid]['crew_indices']]))
        if (cid + 1) % 50 == 0: print(f'  {cid+1}/{NCREW} crews ({time.time()-t0:.0f}s)', flush=True)
    df = pd.DataFrame(rows); mis = df[df.policy.str.startswith('offset')].groupby('crew_id', as_index=False).agg(thr=('thr', 'mean'), peak_E=('peak_E', 'mean'), hae=('hae', 'mean'), hours=('hours', 'mean'))
    mis['policy'] = 'mismatch_static'; mis = mis.merge(df[df.policy == 'M1_static'][['crew_id', 'crew']], on='crew_id')
    df = pd.concat([df[~df.policy.str.startswith('offset')], mis]); df.to_parquet('results/experiments/rotation_v2_per_crew.parquet', index=False)
    crews = np.array(df[df.policy == 'M1_static'].sort_values('crew_id').crew.tolist()); n = 25
    P = {c: df.pivot(index='crew_id', columns='policy', values=c) for c in ['thr', 'peak_E', 'hae', 'hours']}
    out = {'n_crews': NCREW, 'reps': REPS, 'periods': K, 'jobs_per_period': PER, 'measured_hours_per_shift_M1': float(P['hours']['M1_static'].mean()),
           'measured_hours_per_shift_by_policy': {k: float(P['hours'][k].mean()) for k in P['hours'].columns}, 'feasible_worker_permutations_of_720_under_cap': {str(e): {'mean': float(pd.DataFrame(NFEAS).query('eps==@e').n.mean()), 'median': float(pd.DataFrame(NFEAS).query('eps==@e').n.median()), 'share_crews_with_only_identity': float((pd.DataFrame(NFEAS).query('eps==@e').n == 1).mean())} for e in (0.10, 0.25, 0.50)},
           'means': {k: dict(thr=float(P['thr'][k].mean()), peak_E=float(P['peak_E'][k].mean()), hae_pct=float(100 * P['hae'][k].mean())) for k in P['thr'].columns}, 'contrasts': {}}
    for base in ('M1_static', 'M3_static'):
        for k in ['M3_static', 'naive_rotation', 'ergo_rotation_e10', 'ergo_rotation_e25', 'ergo_rotation_e50', 'mismatch_static']:
            if k == base: continue
            c = {}
            r = V.pigeonhole(crews, n, (P['thr'][k] - P['thr'][base]).to_numpy(), den=P['thr'][base].to_numpy(), B=2000); c['throughput_ratio_change_pct'] = [100 * r['point'], 100 * r['ci'][0], 100 * r['ci'][1]]
            for col, nm, sc in (('peak_E', 'delta_peak_worker_E', 1), ('hae', 'delta_hae_pp', 100)):
                r = V.pigeonhole(crews, n, (P[col][k] - P[col][base]).to_numpy(), B=2000); c[nm] = [sc * r['point'], sc * r['ci'][0], sc * r['ci'][1]]
            out['contrasts'][f'{k}_vs_{base}'] = c
    json.dump(out, open('results/experiments/rotation_v2_summary.json', 'w'), indent=2); print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
