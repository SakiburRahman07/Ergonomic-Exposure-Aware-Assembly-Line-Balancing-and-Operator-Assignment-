"""v4 Part D: throughput re-evaluation with COMMON RANDOM NUMBERS and identical crews/seeds across methods and buffer sizes.
v3 used different seeds per method (rep_seed contained m_idx) and a B-sensitivity whose baseline did not match B=2.
Here: for every (crew, replication) one uniform matrix U[job, operation] is drawn and shared by all methods and all B;
operation w performed by operator a at job j uses held-out instance floor(U[j,w]*n_inst[a,w]).
Output: results/stage8_v4/partD_crn_throughput.parquet"""
import os as _os; _os.makedirs('results/stage8_v4', exist_ok=True)  # clean-checkout safety (v4 audit)
import importlib.util, json, sys, time
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, '.')

def _load():
    spec = importlib.util.spec_from_file_location('sim07', 'src/07_run_simpy.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

OPS = json.load(open('results/stage3_segments/train_optimization_matrices.json'))['operation_names']
METHODS = ['M1', 'M2', 'M3_0.00', 'M3_0.05', 'M3_0.10', 'M3_0.20']
BS = (1, 2, 5)
REPS, WARM, MEAS = 10, 200, 2000

def work(args):
    cids, = args
    sim = _load()
    pools = json.load(open('results/stage3_segments/heldout_evaluation_pools.json'))
    a = pd.read_parquet('results/stage4_dp/dp_allocations_1000crews.parquet')
    a = a[a.dag == 'primary_train_seed0_100']
    out = []
    for cid in cids:
        al = {m: a[(a.crew_id == cid) & (a.method == m)].iloc[0] for m in METHODS}
        for rep in range(REPS):
            U = np.random.default_rng(900000 + cid * 100 + rep).random((WARM + MEAS, 17))
            for m in METHODS:
                x = al[m].x_station_of_op; y = [str(int(o)) for o in al[m].y_operator_id]
                st = np.zeros((WARM + MEAS, 6))
                for w in range(17):
                    s = int(x[w]); d = np.asarray(pools[y[s]][OPS[w]]['durations_s'])
                    st[:, s] += d[(U[:, w] * len(d)).astype(int)]
                for B in BS:
                    tp, wip, flow, util, bn = sim.fast_sim_core(st, B=B, warmup_jobs=WARM, measured_jobs=MEAS)
                    out.append((cid, m, B, rep, tp, wip, flow))
    return out

if __name__ == '__main__':
    t0 = time.time()
    chunks = [(list(range(i, 1000, 24)),) for i in range(24)]
    with ProcessPoolExecutor(max_workers=10) as ex:
        res = [r for part in ex.map(work, chunks) for r in part]
    df = pd.DataFrame(res, columns=['crew_id', 'method', 'B', 'rep', 'throughput', 'wip', 'flow'])
    g = df.groupby(['crew_id', 'method', 'B'], as_index=False)[['throughput', 'wip', 'flow']].mean()
    g.to_parquet('results/stage8_v4/partD_crn_throughput.parquet')
    print(g.groupby(['method', 'B'])[['throughput', 'wip']].mean().round(5).to_string(), round(time.time() - t0), 's')
