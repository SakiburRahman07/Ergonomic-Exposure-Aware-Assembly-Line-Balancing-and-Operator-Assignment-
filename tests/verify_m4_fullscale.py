"""Independent FULL-SCALE exhaustive check of the M4 solver (17 ops, 6 stations, 6 workers, primary DAG).
Enumerates every one of the 401,307 feasible task->station maps x 720 operator permutations with plain numpy (no DP code) and
compares the optimum of M4(eps) = min sum_s [ (E_s/5)^8 + dose_s/5 ]  s.t. T_s <= (1+eps) C_max(M1)  with the solver's allocation.
(The original G6' brute-force test covered only M1, M2, M3 on 8-operator toy instances; M4 and M2v were not covered.)
Run: python tests/verify_m4_fullscale.py [crew ids...]"""
import importlib.util, itertools, json, sys
import numpy as np
sys.path.insert(0, '.'); sys.path.insert(0, 'stage0/scripts'); sys.path.insert(0, 'src')
crew_ids = [int(a) for a in sys.argv[1:]] or [0, 1, 500]
_a = sys.argv; sys.argv = [_a[0], 'stage0/labels']
import split_dag_v3 as s
sys.argv = _a
from src.ergo import v4tools as V
from src.ergo.dp_solver import ExactDPSolver
spec = importlib.util.spec_from_file_location('m19', 'src/19_v5_m4.py'); m19 = importlib.util.module_from_spec(spec); spec.loader.exec_module(m19)

tr, _ = s.split(0); C = s.closure(s.before_matrix(tr) == len(tr)); n = 17
pm = [sum(1 << i for i in range(n) if C[i, j]) for j in range(n)]
allm = np.arange(1 << n, dtype=np.int64); ok = np.ones(1 << n, bool)
for j in range(n): ok &= (((allm >> j) & 1) == 0) | ((allm & pm[j]) == pm[j])
ideals = [int(x) for x in allm[ok]]; full = (1 << n) - 1
sup = {d: [e for e in ideals if e != d and (d & e) == d] for d in ideals}
maps = []
def dfs(cur, chain):
    if len(chain) == 7:
        if cur == full: maps.append(tuple(chain))
        return
    for nxt in sup[cur]: dfs(nxt, chain + [nxt])
dfs(0, [0]); assert len(maps) == 401307
X = np.zeros((len(maps), n), np.int8)
for k, ch in enumerate(maps):
    for st in range(6):
        diff = ch[st + 1] ^ ch[st]
        for o in range(n):
            if (diff >> o) & 1: X[k, o] = st
OH = np.stack([(X == st).astype(np.float64) for st in range(6)], 1)

D = V.build(0); solver = ExactDPSolver(V.dag_closure(0)); crews = json.load(open('results/stage4_dp/crew_definitions.json'))
perms = list(itertools.permutations(range(6))); allok = True
for cid in crew_ids:
    idx = crews[cid]['crew_indices']; t, e, h = D['t'][idx], D['e'][idx], D['h'][idx]
    ST = np.einsum('ksn,wn->ksw', OH, t); SE = np.einsum('ksn,wn->ksw', OH, t * e); SH = np.einsum('ksn,wn->ksw', OH, t * h)
    c1 = min(ST[:, range(6), list(p)].max(1).min() for p in perms)
    x1, y1, cm1 = V.solve_m1_m3(solver, t, e, (0.10,))['M1']; assert abs(c1 - cm1) < 1e-9
    for eps in (0.05, 0.10):
        cap = (1 + eps) * c1; best = np.inf
        for p in perms:
            T = ST[:, range(6), list(p)]; E = SE[:, range(6), list(p)] / T; dose = SH[:, range(6), list(p)]
            cost = ((E / 5.0) ** 8 + dose / 5.0).sum(1); cost = np.where(T.max(1) <= cap + 1e-9, cost, np.inf); best = min(best, cost.min())
        x, y = m19.solve_cost(solver, t, e, h, cap, 'm4')
        T = np.array([sum(t[y[st], a] for a in range(n) if x[a] == st) for st in range(6)])
        E = np.array([sum(t[y[st], a] * e[y[st], a] for a in range(n) if x[a] == st) for st in range(6)]) / T
        dose = np.array([sum(t[y[st], a] * h[y[st], a] for a in range(n) if x[a] == st) for st in range(6)])
        got = float(((E / 5.0) ** 8 + dose / 5.0).sum()); feas = bool(T.max() <= cap + 1e-9); good = feas and abs(got - best) <= 1e-9 * max(1, best)
        allok &= good; print(f'crew {cid} eps {eps}: brute-force optimum {best:.6f} | solver {got:.6f} | cap-feasible {feas} | {"OK" if good else "MISMATCH"}')
print('ALL EXACT MATCH' if allok else 'MISMATCHES FOUND'); sys.exit(0 if allok else 1)
