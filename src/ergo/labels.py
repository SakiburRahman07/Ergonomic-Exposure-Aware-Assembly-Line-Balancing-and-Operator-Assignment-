"""Labels.txt parsing, 17-operation instance table and the frozen per-operator train/held-out split (v3 s2)."""
import glob, math, os, re
import numpy as np

from pathlib import Path

# Dynamically locate stage0/labels relative to repo or current directory
_cand = Path("stage0/labels")
if not _cand.exists():
    for _p in Path(__file__).resolve().parents:
        if (_p / "stage0/labels").exists():
            _cand = _p / "stage0/labels"
            break
LABELS = str(_cand)
EXP = {a: (3 if a in (2, 3) else 2 if a == 11 else 1) for a in range(1, 13)}
OPS = [(a, r) for a in range(1, 13) for r in range(EXP[a])]
OPNAME = ["%d" % a if EXP[a] == 1 else "%d%s" % (a, "abc"[r]) for a, r in OPS]
IDX = {o: i for i, o in enumerate(OPS)}


def trial_ids():
    return sorted(os.path.basename(f)[:-4] for f in glob.glob(LABELS + "/IDU*.txt"))


def operator_of(trial):
    return int(re.match(r"IDU(\d+)V", trial).group(1))


def read_labels(trial):
    """returns (action[T], rep[T]) per frame"""
    rows = [tuple(map(int, l.split())) for l in open("%s/%s.txt" % (LABELS, trial)) if l.strip()]
    a = np.array([r[1] for r in rows], np.int16); r = np.array([r[2] for r in rows], np.int16)
    assert [x[0] for x in rows] == list(range(len(rows))), "labels not contiguous from 0"
    return a, r


def op_index_per_frame(a, r):
    """-1 for don't-care (action 0), else operation index 0..16"""
    out = np.full(len(a), -1, np.int16)
    for (act, rep), i in IDX.items():
        out[(a == act) & (r == rep)] = i
    return out


def instances(a, r):
    """list of (op_index, start, end_exclusive) for the 17 operation instances in temporal order"""
    op = op_index_per_frame(a, r)
    out, s = [], 0
    for t in range(1, len(op) + 1):
        if t == len(op) or op[t] != op[s]:
            if op[s] >= 0:
                out.append((int(op[s]), s, t))
            s = t
    return out


def split(seed=0, frac=0.4):
    """identical rule to stage0/scripts/split_dag_v3.py: per operator, trials sorted by id, first max(1,floor(frac*n))
    of default_rng([seed, u]).permutation are held-out."""
    by = {}
    for t in trial_ids():
        by.setdefault(operator_of(t), []).append(t)
    train, held = [], []
    for u in sorted(by):
        t = by[u]
        k = max(1, int(math.floor(frac * len(t))))
        perm = np.random.default_rng([seed, u]).permutation(len(t))
        h = {t[i] for i in perm[:k]}
        held += [x for x in t if x in h]
        train += [x for x in t if x not in h]
    return train, held
