"""v3 design check: per-operator train/held-out split, TRAIN-derived precedence DAG, allocation count
(two independent methods), held-out precedence violations, operation-9 / lower-bound facts.
Run: python -I -X utf8 split_dag_v3.py <labels_dir>
"""
import sys, glob, os, re, itertools, math, json
from collections import Counter, defaultdict
import numpy as np

D = sys.argv[1]
EXP = {a: (3 if a in (2, 3) else 2 if a == 11 else 1) for a in range(1, 13)}
OPS = [(a, r) for a in range(1, 13) for r in range(EXP[a])]
NAME = {o: ("%d" % o[0] if EXP[o[0]] == 1 else "%d%s" % (o[0], "abc"[o[1]])) for o in OPS}
IDX = {o: i for i, o in enumerate(OPS)}
N = len(OPS)
FPS = 30

rows = {}
for f in sorted(glob.glob(os.path.join(D, "IDU*.txt"))):
    rows[os.path.basename(f)[:-4]] = [tuple(map(int, l.split())) for l in open(f) if l.strip()]
segs, order, dur = {}, {}, {}
for n, r in rows.items():
    s = []
    for fr, a, rep in r:
        if s and s[-1][0] == a and s[-1][1] == rep:
            s[-1][3] = fr
        else:
            s.append([a, rep, fr, fr])
    segs[n] = s
    order[n] = [IDX[(a, rp)] for a, rp, _, _ in s if a != 0]
    dur[n] = {IDX[(a, rp)]: (en - st + 1) / FPS for a, rp, st, en in s if a != 0}
op_of = {n: int(re.match(r"IDU(\d+)V", n).group(1)) for n in rows}
by_op = defaultdict(list)
for n in sorted(rows):
    by_op[op_of[n]].append(n)


def split(seed, frac=0.4):
    """per operator: trials sorted by id, held = first max(1, floor(frac*n)) of a seeded permutation"""
    tr, he = [], []
    for u in sorted(by_op):
        t = by_op[u]
        k = max(1, int(math.floor(frac * len(t))))
        perm = np.random.default_rng([seed, u]).permutation(len(t))
        h = {t[i] for i in perm[:k]}
        he += [x for x in t if x in h]
        tr += [x for x in t if x not in h]
    assert all(sum(1 for x in tr if op_of[x] == u) >= 2 for u in by_op)
    return tr, he


def before_matrix(trials):
    B = np.zeros((N, N), int)
    for n in trials:
        pos = {o: k for k, o in enumerate(order[n])}
        for i in range(N):
            for j in range(N):
                if i != j and pos[i] < pos[j]:
                    B[i, j] += 1
    return B


def closure(rel):
    C = rel.copy()
    for k in range(N):
        C |= np.outer(C[:, k], C[k, :])
    return C


def reduction(C):
    red = C.copy()
    for i in range(N):
        for j in range(N):
            if C[i, j] and any(C[i, k] and C[k, j] for k in range(N)):
                red[i, j] = False
    return red


def downsets(C):
    pm = [sum(1 << i for i in range(N) if C[i, j]) for j in range(N)]
    allm = np.arange(1 << N, dtype=np.int64)
    ok = np.ones(1 << N, bool)
    for j in range(N):
        ok &= (((allm >> j) & 1) == 0) | ((allm & pm[j]) == pm[j])
    return [int(x) for x in allm[ok]]


def count_chain(ds, K=6):
    idx = {d: i for i, d in enumerate(ds)}
    arr = np.array(ds, dtype=np.int64)
    f = [0] * len(ds)
    f[idx[0]] = 1
    for _ in range(K):
        g = [0] * len(ds)
        for ip, dp in enumerate(ds):
            m = ((arr & dp) == arr) & (arr != dp)
            g[ip] = sum(f[i] for i in np.nonzero(m)[0])
        f = g
    return f[idx[(1 << N) - 1]]


def count_incl_excl(ds, K=6):
    n = len(ds)
    Z = np.array([[1 if (a & b) == a else 0 for b in ds] for a in ds], dtype=object)
    i0, i1 = ds.index(0), ds.index((1 << N) - 1)
    tot = 0
    P = np.identity(n, dtype=object)
    for k in range(0, K + 1):
        if k > 0:
            P = P.dot(Z)
        tot += (-1) ** (K - k) * math.comb(K, k) * P[i0, i1]
    return int(tot)


def analyse(label, trials, heldout=None):
    B = before_matrix(trials)
    rel = (B == len(trials))
    C = closure(rel)
    assert not any(C[i, i] for i in range(N)), "cyclic"
    red = reduction(C)
    ds = downsets(C)
    c1, c2 = count_chain(ds), count_incl_excl(ds)
    out = dict(label=label, n_trials=len(trials), closure_pairs=int(C.sum()), hasse_edges=int(red.sum()),
               downsets=len(ds), feasible_maps=c1, feasible_maps_crosscheck=c2, match=(c1 == c2), allocations_x720=c1 * 720)
    if heldout is not None:
        viol_trials, viol_pairs = 0, []
        for n in heldout:
            pos = {o: k for k, o in enumerate(order[n])}
            v = [(i, j) for i in range(N) for j in range(N) if C[i, j] and pos[i] > pos[j]]
            viol_trials += bool(v)
            viol_pairs.append(len(v))
        out.update(heldout_trials=len(heldout), heldout_trials_with_violation=viol_trials,
                   heldout_pairs_violated_total=int(sum(viol_pairs)), closure_pairs_checked_per_trial=int(C.sum()))
    return out, C, red


if __name__ == "__main__":
    print("operators", len(by_op), "trials", len(rows))
    allres = []
    res_all, C_all, red_all = analyse("ALL-217 (descriptive)", sorted(rows))
    print(json.dumps(res_all))
    for seed in range(6):
        tr, he = split(seed)
        res, C, red = analyse("seed %d%s" % (seed, " PRIMARY" if seed == 0 else " alt"), tr, he)
        allres.append(res)
        print(json.dumps(res))
        if seed == 0:
            print("  split sizes: train", len(tr), "held-out", len(he), "| per-operator held-out counts:",
                  dict(Counter(sum(1 for x in he if op_of[x] == u) for u in by_op)))
            irr_tr = [n for n in tr if order[n] not in ([IDX[o] for o in OPS],) and True]
            nominal = [IDX[o] for o in OPS]
            alt_pat = [IDX[o] for o in [(1,0),(2,0),(3,0),(2,1),(3,1),(2,2),(3,2),(4,0)]+[o for o in OPS if o[0]>=5]]
            reg = (nominal, alt_pat)
            print("  irregular trials (neither nominal nor 2/3-alternating): train", sum(order[n] not in reg for n in tr),
                  "held-out", sum(order[n] not in reg for n in he))
            print("  Hasse edges (primary train DAG):", [(NAME[OPS[i]], NAME[OPS[j]]) for i in range(N) for j in range(N) if red[i, j]])
            extra = [(NAME[OPS[i]], NAME[OPS[j]]) for i in range(N) for j in range(N) if C[i, j] and not C_all[i, j]]
            print("  closure pairs in train-DAG but NOT in all-217 DAG:", len(extra), extra[:12])
            print("  per-held-out-trial violations list:", [(n, sum(1 for i in range(N) for j in range(N) if C[i, j] and {o:k for k,o in enumerate(order[n])}[i] > {o:k for k,o in enumerate(order[n])}[j])) for n in he if any(C[i, j] and {o:k for k,o in enumerate(order[n])}[i] > {o:k for k,o in enumerate(order[n])}[j] for i in range(N) for j in range(N))])
    json.dump(dict(all217=res_all, splits=allres), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "split_dag_v3_summary.json"), "w"), indent=1)

    # ---------- operation-9 and per-crew lower-bound facts (time only; train means) ----------
    tr, he = split(0)
    tbar = {u: {} for u in by_op}
    for u in by_op:
        for o in range(N):
            tbar[u][o] = np.mean([dur[n][o] for n in tr if op_of[n] == u])
    i9 = IDX[(9, 0)]
    m9 = np.array([tbar[u][i9] for u in sorted(by_op)])
    print("\nOperation 9 per-operator TRAIN mean (s) across 41 operators: min %.1f  p25 %.1f  median %.1f  p75 %.1f  max %.1f" %
          (m9.min(), *np.percentile(m9, [25, 50, 75]), m9.max()))
    pooled9 = np.array([dur[n][i9] for n in rows])
    print("Operation 9 pooled instance durations: mean %.1f median %.1f p90 %.1f max %.1f" % (pooled9.mean(), np.median(pooled9), np.percentile(pooled9, 90), pooled9.max()))
    tot = np.array([sum(tbar[u].values()) for u in sorted(by_op)])
    print("Per-operator total cycle (sum of train mean op times) s: min %.0f median %.0f max %.0f ; /6 => median %.1f" % (tot.min(), np.median(tot), tot.max(), np.median(tot) / 6))
    rng = np.random.default_rng(0)
    ops_list = sorted(by_op)
    lb1s, lb2s, share = [], [], 0
    for _ in range(2000):
        crew = rng.choice(ops_list, 6, replace=False)
        tmin = np.array([min(tbar[u][o] for u in crew) for o in range(N)])
        lb1, lb2 = tmin.max(), tmin.sum() / 6
        lb1s.append(lb1); lb2s.append(lb2); share += (lb1 > lb2 and tmin.argmax() == i9)
    lb1s, lb2s = np.array(lb1s), np.array(lb2s)
    print("2000 random crews: LB1=max_a min_w t[w,a]: median %.1f (p5 %.1f, p95 %.1f);  LB2=sum_a min_w t[w,a]/6: median %.1f" %
          (np.median(lb1s), *np.percentile(lb1s, [5, 95]), np.median(lb2s)))
    print("fraction of crews where operation 9 gives the binding LB1 and LB1 > LB2: %.2f ; fraction LB1 > LB2: %.2f" % (share / 2000, (lb1s > lb2s).mean()))
