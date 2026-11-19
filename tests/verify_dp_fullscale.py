"""Independent FULL-SCALE exhaustive check of the production DP (17 ops, 6 stations, 6 workers, primary DAG).
Enumerates every one of the 401,307 feasible task->station maps x 720 operator permutations (289M allocations) with plain numpy,
without using the DP code, and compares M1 / M2 / M3(0.10) objective values with results/stage4_dp/dp_allocations_1000crews.parquet.
Run: python tests/verify_dp_fullscale.py [crew ids...]"""
import itertools, json, sys
import numpy as np, pandas as pd
sys.path.insert(0, '.'); sys.path.insert(0, 'stage0/scripts')
sys.argv = [sys.argv[0]] + (sys.argv[1:] if sys.argv[1:] else []); crew_ids = [int(a) for a in sys.argv[1:]] or [0, 1, 2, 500, 999]
_a = sys.argv; sys.argv = [_a[0], 'stage0/labels']
import split_dag_v3 as s
sys.argv = _a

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
dfs(0, [0])
print('ideals', len(ideals), 'maps', len(maps)); assert len(maps) == 401307
X = np.zeros((len(maps), n), np.int8)
for k, ch in enumerate(maps):
    for st in range(6):
        diff = ch[st + 1] ^ ch[st]
        for o in range(n):
            if (diff >> o) & 1: X[k, o] = st
for st in range(6): assert (X == st).any(1).all()          # every station non-empty
# precedence check independent of the ideal logic
bad = 0
for i in range(n):
    for j in range(n):
        if C[i, j]: bad += (X[:, i] > X[:, j]).sum()
assert bad == 0, 'precedence violated'
OH = np.stack([(X == st).astype(np.float64) for st in range(6)], 1)       # maps x 6 x 17

m = json.load(open('results/stage3_segments/train_optimization_matrices.json'))
t_all, e_all = np.array(m['t_train_matrix_seconds']), np.array(m['E_train_matrix_rula'])
crews = json.load(open('results/stage4_dp/crew_definitions.json'))
a = pd.read_parquet('results/stage4_dp/dp_allocations_1000crews.parquet'); a = a[a.dag == 'primary_train_seed0_100']
perms = list(itertools.permutations(range(6)))
allok = True
for cid in crew_ids:
    idx = crews[cid]['crew_indices']; t, e = t_all[idx], e_all[idx]
    ST = np.einsum('ksn,wn->ksw', OH, t); SE = np.einsum('ksn,wn->ksw', OH, t * e)
    best = {'M1': (np.inf, np.inf), 'M2': (np.inf, np.inf)}; recs = []
    for p in perms:
        T = ST[:, range(6), list(p)]; E = SE[:, range(6), list(p)] / T
        cmax, sq, emax = T.max(1), (T ** 2).sum(1), E.max(1)
        recs.append((cmax.copy(), sq.copy(), emax.copy()))
    cm = np.stack([r[0] for r in recs]); sq = np.stack([r[1] for r in recs]); em = np.stack([r[2] for r in recs])
    c1 = cm.min(); s1 = sq[np.isclose(cm, c1, atol=1e-9)].min()
    s2 = sq.min(); c2 = cm[np.isclose(sq, s2, atol=1e-9)].min()
    cap = 1.1 * c1; feas = cm <= cap + 1e-9; e3 = em[feas].min(); c3 = cm[feas & np.isclose(em, e3, atol=1e-9)].min()
    got = {mth: a[(a.crew_id == cid) & (a.method == mth)].iloc[0] for mth in ('M1', 'M2', 'M3_0.10')}
    chk = [('M1 Cmax', c1, got['M1'].c_max), ('M1 sumT2', s1, got['M1'].sum_t2), ('M2 sumT2', s2, got['M2'].sum_t2), ('M2 Cmax', c2, got['M2'].c_max),
           ('M3 Emax', e3, got['M3_0.10'].e_max), ('M3 Cmax', c3, got['M3_0.10'].c_max)]
    good = all(abs(x - y) < 1e-6 for _, x, y in chk); allok &= good
    print('crew', cid, 'OK' if good else 'MISMATCH', [(k, round(x, 4), round(float(y), 4)) for k, x, y in chk])
print('ALL EXACT MATCH' if allok else 'MISMATCHES FOUND'); sys.exit(0 if allok else 1)
