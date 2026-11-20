"""v4 Part B/C.
B: HELD-OUT evaluation under alternative split seeds 0-5 and alternative train DAGs (99%, 97% agreement).
   (v3 reported these as in-sample 'train DP' numbers next to held-out numbers; they are not comparable.)
C: within-camera crews (all six operators from the same camera) -> removes the camera/operator confound from the ranking.
Output: results/stage8_v4/partB_seeds.parquet, partC_within_camera.parquet"""
import os as _os; _os.makedirs('results/stage8_v4', exist_ok=True)  # clean-checkout safety (v4 audit)
import itertools, sys, time
import numpy as np, pandas as pd
sys.path.insert(0, '.')
from src.ergo import v4tools as V
from src.ergo.dp_solver import ExactDPSolver

def run(D, solver, crews, label, eps=(0.0, 0.05, 0.10, 0.20)):
    out = []
    for cid, crew in enumerate(crews):
        crew = list(crew); t, e = D['t'][crew], D['e'][crew]
        R = V.solve_m1_m3(solver, t, e, eps)
        for name, (x, y, _) in R.items():
            yg = [crew[j] for j in y]
            ev = V.evaluate(x, yg, D)
            Tm = np.array([sum(t[y[s], a] for a in range(17) if x[a] == s) for s in range(6)])
            Em = np.array([sum(t[y[s], a] * e[y[s], a] for a in range(17) if x[a] == s) for s in range(6)]) / Tm
            out.append(dict(group=label, crew_id=cid, crew=crew, method=name, E_max=ev['E_max'], HAE_worst=ev['HAE_worst'],
                            HAE_pooled=ev['HAE_pooled'], C_held=ev['C_held'], E_train=Em.max(), C_train=Tm.max(), n_pool=D['n']))
    return out

def sample(n, k, seed):
    rng = np.random.default_rng(seed); s = set(); res = []
    cap = math_comb(n, 6)
    while len(res) < min(k, cap):
        c = tuple(sorted(rng.choice(n, 6, replace=False).tolist()))
        if c not in s: s.add(c); res.append(c)
    return res

def math_comb(n, k):
    from math import comb; return comb(n, k)


from concurrent.futures import ProcessPoolExecutor

def job(spec):
    kind, a, b = spec
    if kind == 'B':
        seed, lab, mc = a
        D = V.build(seed); solver = ExactDPSolver(V.dag_closure(seed, mc))
        return run(D, solver, sample(D['n'], 1000, 2026 + seed), lab)
    cam = a
    D = V.build(0); solver = ExactDPSolver(V.dag_closure(0))
    cams = np.array(D['camera']); idx = np.where(cams == cam)[0]
    local = sample(len(idx), 400, 99); crews = [tuple(idx[list(l)]) for l in local]
    r = run(D, solver, crews, 'cam_' + cam, eps=(0.10,))
    for x in r: x['local'] = [int(np.where(idx == j)[0][0]) for j in x['crew']]; x['pool_cam'] = len(idx)
    return r

if __name__ == '__main__':
    t0 = time.time()
    D0 = V.build(0)
    specs = [('B', (sd, 'seed%d_100' % sd, None), None) for sd in range(6)] + [('B', (0, 'seed0_99', 143), None), ('B', (0, 'seed0_97', 140), None)]
    specs += [('C', c, None) for c in sorted(set(D0['camera']))]
    with ProcessPoolExecutor(max_workers=10) as ex: res = list(ex.map(job, specs))
    B = [r for sp, part in zip(specs, res) if sp[0] == 'B' for r in part]; C = [r for sp, part in zip(specs, res) if sp[0] == 'C' for r in part]
    pd.DataFrame(B).to_parquet('results/stage8_v4/partB_seeds.parquet'); pd.DataFrame(C).to_parquet('results/stage8_v4/partC_within_camera.parquet')
    print('ok', round(time.time() - t0), 's', {sp[0] + str(sp[1]): len(p) for sp, p in zip(specs, res)})
