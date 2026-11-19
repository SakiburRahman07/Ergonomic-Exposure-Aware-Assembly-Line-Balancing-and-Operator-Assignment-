"""Operation-level precedence DAG, transition-segment inspection and allocation-space counting.
Input: stage0/labels/*.txt (HA4M Labels.txt). Pure analysis, no skeleton data needed.
Run: python -I -X utf8 dag_analysis.py <labels_dir>
"""
import sys, glob, os, itertools, json
from collections import Counter, defaultdict
import numpy as np

D = sys.argv[1]
FPS = 30
EXP = {a: (3 if a in (2, 3) else 2 if a == 11 else 1) for a in range(1, 13)}
OPS = [(a, r) for a in range(1, 13) for r in range(EXP[a])]
NAME = {o: ("%d" % o[0] if EXP[o[0]] == 1 else "%d%s" % (o[0], "abc"[o[1]])) for o in OPS}
IDX = {o: i for i, o in enumerate(OPS)}
N = len(OPS)

trials = {}
for f in sorted(glob.glob(os.path.join(D, "IDU*.txt"))):
    trials[os.path.basename(f)[:-4]] = [tuple(map(int, l.split())) for l in open(f) if l.strip()]

segs = {}
for n, rows in trials.items():
    s = []
    for fr, a, rep in rows:
        if s and s[-1][0] == a and s[-1][1] == rep:
            s[-1][3] = fr
        else:
            s.append([a, rep, fr, fr])
    segs[n] = s

# ---------- precedence ----------
order = {}  # trial -> list of op indices in temporal order
for n, s in segs.items():
    order[n] = [IDX[(a, r)] for a, r, _, _ in s if a != 0]
    assert sorted(order[n]) == list(range(N)), n
T = len(order)
before = np.zeros((N, N), int)
for n, seq in order.items():
    pos = {o: k for k, o in enumerate(seq)}
    for i in range(N):
        for j in range(N):
            if i != j and pos[i] < pos[j]:
                before[i, j] += 1


def build(thresh):
    """edge i->j if i before j in >= thresh of trials (and the reverse is not also >= thresh)."""
    rel = (before >= thresh)
    return rel


def transitive_reduction(rel):
    n = len(rel)
    R = rel.copy()
    # transitive closure check
    C = R.copy()
    for k in range(n):
        C |= np.outer(C[:, k], C[k, :])
    acyclic = not any(C[i, i] for i in range(n))
    red = C.copy()
    for i in range(n):
        for j in range(n):
            if C[i, j]:
                for k in range(n):
                    if C[i, k] and C[k, j]:
                        red[i, j] = False
                        break
    return C, red, acyclic


def downsets(C):
    """All order ideals (down-closed sets) as bitmasks, given strict-order closure C[i,j]: i must precede j."""
    pred_mask = [sum(1 << i for i in range(N) if C[i, j]) for j in range(N)]
    allm = np.arange(1 << N, dtype=np.int64)
    ok = np.ones(1 << N, bool)
    for j in range(N):
        inj = (allm >> j) & 1 == 1
        has = (allm & pred_mask[j]) == pred_mask[j]
        ok &= (~inj) | has
    return allm[ok]


def count_alloc(ds, K=6):
    """number of chains of downsets empty=D0 < D1 < ... < DK = full with strictly increasing sets
       = number of precedence-feasible station assignments with all K stations non-empty."""
    full = (1 << N) - 1
    idx = {int(d): i for i, d in enumerate(ds)}
    f = np.zeros(len(ds), dtype=object)
    f[idx[0]] = 1
    # sub[d'] -> proper-subset downsets
    for _ in range(K):
        g = np.zeros(len(ds), dtype=object)
        for ip, dp in enumerate(ds):
            dp = int(dp)
            msk = ((ds & dp) == ds) & (ds != dp)  # ds subset of dp, proper
            if msk.any():
                g[ip] = sum(f[msk])
        f = g
    return int(f[idx[full]])


def pair_count(ds):
    tot = 0
    for dp in ds:
        tot += int((((ds & dp) == ds) & (ds != dp)).sum())
    return tot


print("== operations (17):", " ".join(NAME[o] for o in OPS))
print("trials:", T)
print("\n== pairwise order frequency; non-100% pairs (i before j / 217):")
nf = []
for i, j in itertools.combinations(range(N), 2):
    b = before[i, j]
    if b not in (0, T):
        nf.append((NAME[OPS[i]], NAME[OPS[j]], int(b), int(T - b)))
print(len(nf), "of", N * (N - 1) // 2, "pairs are not fixed in all trials")
for x in nf:
    print("  %3s vs %3s : %3d / %3d" % x)

results = {}
for label, th in (("100%", T), ("99%", int(np.ceil(0.99 * T))), ("97%", int(np.ceil(0.97 * T))), ("95%", int(np.ceil(0.95 * T)))):
    rel = build(th)
    both = [(i, j) for i in range(N) for j in range(N) if rel[i, j] and rel[j, i]]
    C, red, acyc = transitive_reduction(rel)
    ds = downsets(C)
    cnt = count_alloc(ds, 6)
    # consistency: how many trials violate this DAG
    viol = 0
    for n, seq in order.items():
        pos = {o: k for k, o in enumerate(seq)}
        if any(C[i, j] and pos[i] > pos[j] for i in range(N) for j in range(N)):
            viol += 1
    results[label] = dict(threshold=int(th), relation_pairs=int(C.sum()), hasse_edges=int(red.sum()), acyclic=bool(acyc),
                          n_downsets=int(len(ds)), feasible_assignments_6=cnt, trials_violating=viol)
    if label == "100%":
        C100, red100, ds100 = C, red, ds
print("\n== DAG by agreement threshold (precedence kept only if i before j in >= threshold of trials)")
for k, v in results.items():
    print(k, v)
print("(x 6! = 720 operator-to-station permutations for the total allocation count; 100%% DAG: %d x 720 = %d)" %
      (results["100%"]["feasible_assignments_6"], results["100%"]["feasible_assignments_6"] * 720))
print("Original 12-chain model: C(11,5) x 720 = %d" % (462 * 720))
print("DP transitions (downset pairs, 100%% DAG): %d ; downsets: %d" % (pair_count(ds100), len(ds100)))

print("\n== Hasse diagram of the 100%% DAG ('i -> j' = i must precede j, transitive reduction):")
edges = [(NAME[OPS[i]], NAME[OPS[j]]) for i in range(N) for j in range(N) if red100[i, j]]
for a, b in edges:
    print("  %s -> %s" % (a, b))
indeg = {NAME[o]: 0 for o in OPS}
for a, b in edges:
    indeg[b] += 1
print("sources:", [k for k, v in indeg.items() if v == 0])
outdeg = Counter(a for a, b in edges)
print("sinks:", [NAME[o] for o in OPS if outdeg[NAME[o]] == 0])

# validation on every trial, including irregular
irregular = [n for n, seq in order.items() if seq not in ([IDX[(a, r)] for a, r in OPS],)]
nominal = [IDX[o] for o in OPS]
alt = []
for k in range(0, 3):
    pass
viol = [n for n, seq in order.items() if any(C100[i, j] and seq.index(i) > seq.index(j) for i in range(N) for j in range(N))]
print("\nTrials violating the 100%% DAG: %d (must be 0 by construction)" % len(viol))
# number of linear extensions satisfied per trial type
seqcount = Counter(tuple(NAME[OPS[o]] for o in seq) for seq in order.values())
print("distinct orderings:", len(seqcount), "- all satisfy the DAG:", len(viol) == 0)

# ---------- transition (don't-care) segments ----------
print("\n== don't-care (action 0) segments")
dc = []
for n, s in segs.items():
    for k, (a, r, st, en) in enumerate(s):
        if a == 0:
            prev = NAME[(s[k - 1][0], s[k - 1][1])] if k > 0 and s[k - 1][0] != 0 else None
            nxt = NAME[(s[k + 1][0], s[k + 1][1])] if k + 1 < len(s) and s[k + 1][0] != 0 else None
            dc.append(dict(trial=n, prev=prev, next=nxt, dur=(en - st + 1) / FPS, first=(k == 0), last=(k == len(s) - 1),
                           adj_zero=(k > 0 and s[k - 1][0] == 0) or (k + 1 < len(s) and s[k + 1][0] == 0)))
print("count", len(dc), "| leading:", sum(d["first"] for d in dc), "| trailing:", sum(d["last"] for d in dc),
      "| interior:", sum((not d["first"]) and (not d["last"]) for d in dc), "| adjacent to another 0-segment:", sum(d["adj_zero"] for d in dc))
dur = np.array([d["dur"] for d in dc])
print("duration s: mean %.2f sd %.2f median %.2f p90 %.2f max %.2f total %.0f s" % (dur.mean(), dur.std(), np.median(dur), np.percentile(dur, 90), dur.max(), dur.sum()))
for kind, sel in (("leading", [d for d in dc if d["first"]]), ("trailing", [d for d in dc if d["last"]]),
                  ("interior", [d for d in dc if not d["first"] and not d["last"]])):
    if sel:
        x = np.array([d["dur"] for d in sel])
        print("  %-8s n=%3d mean %.2f median %.2f p90 %.2f max %.2f sum %.0f s" % (kind, len(sel), x.mean(), np.median(x), np.percentile(x, 90), x.max(), x.sum()))
tot_time = sum(len(r) for r in trials.values()) / FPS
op_time = sum((en - st + 1) for s in segs.values() for a, r, st, en in s if a != 0) / FPS
print("share of total labelled time: don't-care %.1f%%, operations %.1f%%" % (100 * dur.sum() / tot_time, 100 * op_time / tot_time))
perTrial = Counter(d["trial"] for d in dc)
print("trials with 0/1/2/3+ transition segments:", [sum(1 for n in trials if perTrial[n] == k) for k in (0, 1, 2)], sum(1 for n in trials if perTrial[n] >= 3))
pairs = Counter((d["prev"], d["next"]) for d in dc if not d["first"] and not d["last"])
print("most common interior (previous op -> next op) positions:", pairs.most_common(8))
by_prev = defaultdict(list)
for d in dc:
    if d["prev"]:
        by_prev[d["prev"]].append(d["dur"])
print("by preceding op (n, mean s):", {k: (len(v), round(float(np.mean(v)), 2)) for k, v in sorted(by_prev.items(), key=lambda kv: -len(kv[1]))[:8]})
# gaps after ops: how much of the long durations of action 9 / 12 are action itself
json.dump(dict(dag=results, edges=edges, ops=[NAME[o] for o in OPS]), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dag_summary.json"), "w"), indent=1)
