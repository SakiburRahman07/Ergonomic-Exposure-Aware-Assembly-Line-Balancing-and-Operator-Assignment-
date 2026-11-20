"""Exact DP vs a COMPETENT memetic Genetic Algorithm (replaces the conclusions of benchmark_ga_vs_dp.py).

Why v2: the original GA (random initialisation, penalty fitness, no local search) found no cap-feasible allocation in 18/30 crews
and reached the optimum in 1/30, so "DP beats GA" only demonstrated that weak baseline. v2 uses feasibility-first lexicographic
selection, balanced-cut seeding, precedence-safe mutation, and a hill-climbing local search (cut shifts + worker swaps).
Both GAs search exactly the same space as the DP (precedence-feasible task order, 5 cut points, worker permutation) on the same
30 crews and the same M3(0.10) problem (min E_max s.t. C_max <= 1.10 * C_max(M1)).

Reported honestly: feasibility rate, optimum rate (gap <= 1e-4), gap among feasible runs, runtimes. No 'Infinity' in JSON.
Output: results/experiments/ga_benchmark_v2_results.{json,parquet}
"""
import os as _os; _os.makedirs('results/experiments', exist_ok=True)
import json, sys, time
import numpy as np, pandas as pd

if len(sys.argv) < 2:
    sys.argv.append("stage0/labels")
sys.path.insert(0, '.'); sys.path.insert(0, 'stage0/scripts')
from src.ergo.dp_solver import ExactDPSolver
import split_dag_v3 as s_dag


def repair_topological(perm, C):
    n = len(perm)
    indeg = [int(C[:, j].sum()) for j in range(n)]
    pr = {task: i for i, task in enumerate(perm)}
    avail = [i for i in range(n) if indeg[i] == 0]; out = []
    while avail:
        avail.sort(key=lambda t: pr[t]); c = avail.pop(0); out.append(c)
        for j in range(n):
            if C[c, j]:
                indeg[j] -= 1
                if indeg[j] == 0: avail.append(j)
    return out


class MemeticALBP:
    def __init__(self, C, t, e, crew, cap, pop=80, gens=60, seed=0, local_search=True, n_st=6):
        self.C, self.n, self.ns = C, C.shape[0], n_st
        self.tt = t[list(crew)]; self.te = self.tt * e[list(crew)]
        self.cap, self.pop, self.gens, self.ls = cap, pop, gens, local_search
        self.rng = np.random.default_rng(seed); self.mean_t = self.tt.mean(axis=0)

    # --- evaluation: lexicographic key (violation, E_max, C_max); feasible individuals sort first
    def key(self, ind):
        perm, cuts, wk = ind
        b = [0] + cuts + [self.n]; viol = 0.0; cmax = 0.0; emax = 0.0
        for s in range(self.ns):
            tasks = perm[b[s]:b[s + 1]]; w = wk[s]
            T = self.tt[w, tasks].sum(); E = self.te[w, tasks].sum() / T
            cmax = max(cmax, T); emax = max(emax, E)
        viol = max(0.0, cmax - self.cap)
        return (round(viol, 9), emax if viol <= 1e-9 else 0.0, cmax)

    def rand_cuts(self):
        return sorted(self.rng.choice(np.arange(1, self.n), self.ns - 1, replace=False).tolist())

    def balanced_cuts(self, perm):
        cs = np.cumsum([self.mean_t[a] for a in perm]); tot = cs[-1]; cuts = []
        for k in range(1, self.ns):
            c = int(np.searchsorted(cs, tot * k / self.ns)) + 1 + int(self.rng.integers(-1, 2))
            cuts.append(min(max(c, (cuts[-1] + 1) if cuts else 1), self.n - (self.ns - k)))
        return cuts

    def new_ind(self):
        perm = repair_topological(self.rng.permutation(self.n).tolist(), self.C)
        cuts = self.balanced_cuts(perm) if self.rng.random() < 0.5 else self.rand_cuts()
        return [perm, cuts, self.rng.permutation(self.ns).tolist()]

    def fix_cuts(self, cuts):
        cuts = sorted(set(min(max(c, 1), self.n - 1) for c in cuts))
        while len(cuts) < self.ns - 1:
            c = int(self.rng.integers(1, self.n))
            if c not in cuts: cuts = sorted(cuts + [c])
        return cuts[:self.ns - 1]

    def local_search(self, ind):
        best, bk = ind, self.key(ind)
        for _ in range(6):
            improved = False; perm, cuts, wk = best
            cand = []
            for i in range(len(cuts)):
                for d in (-2, -1, 1, 2):
                    c2 = list(cuts); c2[i] += d
                    if 1 <= c2[i] <= self.n - 1 and len(set(c2)) == len(c2) and c2 == sorted(c2): cand.append([perm, c2, wk])
            for i in range(self.ns):
                for j in range(i + 1, self.ns):
                    w2 = list(wk); w2[i], w2[j] = w2[j], w2[i]; cand.append([perm, cuts, w2])
            for c in cand:
                k = self.key(c)
                if k < bk: best, bk, improved = c, k, True
            if not improved: break
        return best

    def solve(self):
        pop = [self.new_ind() for _ in range(self.pop)]; best, bk = None, (1e9, 1e9, 1e9)
        for g in range(self.gens):
            keys = [self.key(i) for i in pop]; order = sorted(range(len(pop)), key=lambda i: keys[i])
            if keys[order[0]] < bk: best, bk = pop[order[0]], keys[order[0]]
            new = [pop[order[0]], pop[order[1]]]
            if self.ls:  # memetic: refine the 3 best
                for i in order[:3]:
                    r = self.local_search(pop[i]); new.append(r)
                    if self.key(r) < bk: best, bk = r, self.key(r)
            while len(new) < self.pop:
                a, b = self.rng.choice(len(pop), 2, replace=False); p1 = pop[a] if keys[a] < keys[b] else pop[b]
                a, b = self.rng.choice(len(pop), 2, replace=False); p2 = pop[a] if keys[a] < keys[b] else pop[b]
                c1, c2 = sorted(self.rng.choice(self.n, 2, replace=False)); sub = p1[0][c1:c2]; rem = [x for x in p2[0] if x not in sub]
                perm = repair_topological(rem[:c1] + sub + rem[c1:], self.C)
                if self.rng.random() < 0.3:      # precedence-safe swap mutation
                    i, j = self.rng.choice(self.n, 2, replace=False); q = list(perm); q[i], q[j] = q[j], q[i]; perm = repair_topological(q, self.C)
                cuts = list(p1[1] if self.rng.random() < 0.5 else p2[1])
                if self.rng.random() < 0.5: cuts[int(self.rng.integers(len(cuts)))] += int(self.rng.choice([-2, -1, 1, 2]))
                cuts = self.fix_cuts(cuts)
                wk = list(p1[2] if self.rng.random() < 0.5 else p2[2])
                if self.rng.random() < 0.3: i, j = self.rng.choice(self.ns, 2, replace=False); wk[i], wk[j] = wk[j], wk[i]
                new.append([perm, cuts, wk])
            pop = new
        feas = bk[0] <= 1e-9
        return (bk[1] if feas else None), (bk[2] if feas else None)


def main():
    m = json.load(open("results/stage3_segments/train_optimization_matrices.json"))
    t, e = np.array(m["t_train_matrix_seconds"]), np.array(m["E_train_matrix_rula"])
    tr0, _ = s_dag.split(0); C0 = s_dag.closure(s_dag.before_matrix(tr0) == len(tr0)); solver = ExactDPSolver(C0, 6, 6)
    rng = np.random.default_rng(2026); crews, seen = [], set()
    while len(crews) < 50:
        c = tuple(sorted(rng.choice(len(m["eligible_operators"]), 6, replace=False).tolist()))
        if c not in seen: seen.add(c); crews.append(c)
    configs = {"memetic_std_80x60": dict(pop=80, gens=60), "memetic_scaled_160x120": dict(pop=160, gens=120)}
    rows = []
    for idx, c in enumerate(crews[:30]):
        t0 = time.perf_counter(); res = solver.solve_crew(t[list(c)], e[list(c)], eps_sweep=[0.10]); t_dp = (time.perf_counter() - t0) * 1000
        cm1, e_dp = res["M1"]["c_max"], res["M3_0.10"]["e_max"]; row = dict(crew=idx, dp_ms=t_dp, dp_e_max=e_dp, dp_c_max_m1=cm1)
        for name, kw in configs.items():
            t0 = time.perf_counter(); ga = MemeticALBP(C0, t, e, c, 1.10 * cm1, seed=42 + idx, **kw); e_ga, _ = ga.solve(); ms = (time.perf_counter() - t0) * 1000
            row[name + "_ms"] = ms; row[name + "_e_max"] = e_ga; row[name + "_gap"] = (e_ga - e_dp) if e_ga is not None else None
        rows.append(row)
        if (idx + 1) % 5 == 0: print(f"  {idx+1}/30 crews", flush=True)
    df = pd.DataFrame(rows); df.to_parquet("results/experiments/ga_benchmark_v2_results.parquet", index=False)
    summ = {"n_crews": 30, "problem": "M3(0.10): min E_max s.t. C_max <= 1.10*C_max(M1), train matrices, primary DAG",
            "dp_median_ms": float(df.dp_ms.median())}
    for name in configs:
        g = df[name + "_gap"]; feas = g.notna(); fg = g[feas]
        summ[name] = {"feasible_rate_pct": float(100 * feas.mean()), "optimum_rate_pct": float(100 * (fg <= 1e-4).sum() / len(df)),
                      "mean_gap_among_feasible": float(fg.mean()) if len(fg) else None, "median_gap_among_feasible": float(fg.median()) if len(fg) else None,
                      "max_gap_among_feasible": float(fg.max()) if len(fg) else None, "median_ms": float(df[name + "_ms"].median()),
                      "dp_speedup_median": float((df[name + "_ms"] / df.dp_ms).median())}
    json.dump(summ, open("results/experiments/ga_benchmark_v2_results.json", "w"), indent=2); print(json.dumps(summ, indent=2))


if __name__ == "__main__":
    main()
