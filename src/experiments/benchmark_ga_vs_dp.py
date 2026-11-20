"""*** SUPERSEDED by benchmark_ga_vs_dp_v2.py: this GA (random init, penalty fitness, no local search) found no cap-feasible solution in 18/30 crews, so 'GA fails 96.7%/83.3%' reflects a weak baseline, not GAs in general; JSON contains non-standard Infinity values. Do not cite its conclusions. ***

Algorithmic Benchmark: Exact Dynamic Programming vs. Genetic Algorithm (GA) Baseline.
Compares solution quality, optimality gaps, and runtime across 50 representative crews.
"""
import os as _os; _os.makedirs('results/experiments', exist_ok=True)  # clean-checkout safety (verification audit)
import json
import os
import sys
import time
import numpy as np
import pandas as pd

if len(sys.argv) < 2:
    sys.argv.append("stage0/labels")

sys.path.insert(0, '.')
sys.path.insert(0, 'stage0/scripts')

from src.ergo.dp_solver import ExactDPSolver
import split_dag_v3 as s_dag

def get_precedence_constraints(C):
    """Returns list of (u, v) pairs where u must strictly precede v."""
    n = C.shape[0]
    pairs = []
    for i in range(n):
        for j in range(n):
            if C[i, j]:
                pairs.append((i, j))
    return pairs

def repair_topological(perm, C):
    """Repairs a permutation to satisfy strict precedence closure C."""
    n = len(perm)
    # Compute in-degrees based on closure
    in_degree = [np.sum(C[:, j]) for j in range(n)]
    # Use priority from permutation
    priority = {task: idx for idx, task in enumerate(perm)}
    
    available = [i for i in range(n) if in_degree[i] == 0]
    result = []
    
    while available:
        # Pick available task with lowest index in original perm
        available.sort(key=lambda t: priority[t])
        chosen = available.pop(0)
        result.append(chosen)
        
        for j in range(n):
            if C[chosen, j]:
                in_degree[j] -= 1
                if in_degree[j] == 0:
                    available.append(j)
                    
    return result

class GeneticAlgorithmALBP:
    def __init__(self, C, t_train, e_train, crew_indices, n_stations=6, pop_size=80, generations=50, seed=42):
        self.C = C
        self.t_train = t_train # shape (n_workers, n_tasks)
        self.e_train = e_train
        self.crew = crew_indices
        self.n_stations = n_stations
        self.n_tasks = C.shape[0]
        self.pop_size = pop_size
        self.generations = generations
        self.rng = np.random.default_rng(seed)
        
    def random_individual(self):
        # 1. Random topological permutation
        perm = self.rng.permutation(self.n_tasks).tolist()
        perm = repair_topological(perm, self.C)
        # 2. Random 5 cutpoints in 1..n_tasks-1 (sorted, unique)
        cuts = sorted(self.rng.choice(np.arange(1, self.n_tasks), self.n_stations - 1, replace=False).tolist())
        # 3. Random worker permutation (0..5)
        workers = self.rng.permutation(self.n_stations).tolist()
        return {"perm": perm, "cuts": cuts, "workers": workers}

    def evaluate(self, ind, eps=0.10, c_max_star=None):
        perm = ind["perm"]
        cuts = [0] + ind["cuts"] + [self.n_tasks]
        workers = ind["workers"]
        
        station_times = []
        station_ergo = []
        
        for s in range(self.n_stations):
            t_slice = perm[cuts[s]:cuts[s+1]]
            w_idx = self.crew[workers[s]]
            t_sum = sum(self.t_train[w_idx, task] for task in t_slice)
            e_sum = sum(self.t_train[w_idx, task] * self.e_train[w_idx, task] for task in t_slice)
            station_times.append(t_sum)
            station_ergo.append(e_sum / max(t_sum, 1e-9))
            
        c_max = max(station_times)
        sum_t2 = sum(t**2 for t in station_times)
        e_max = max(station_ergo)
        
        # Fitness for M1: minimize C_max, tie sum_t2
        fit_m1 = c_max + 1e-5 * sum_t2
        
        # Fitness for M3(eps)
        if c_max_star is not None:
            c_thresh = (1.0 + eps) * c_max_star
            penalty = 1000.0 * max(0.0, c_max - c_thresh)
            fit_m3 = e_max + penalty + 1e-4 * c_max
        else:
            fit_m3 = e_max
            
        return c_max, sum_t2, e_max, fit_m1, fit_m3

    def solve(self, c_max_star, eps=0.10):
        # Initialize population
        pop = [self.random_individual() for _ in range(self.pop_size)]
        
        best_c_max = float('inf')
        best_e_max = float('inf')
        
        for gen in range(self.generations):
            evals = [self.evaluate(ind, eps, c_max_star) for ind in pop]
            
            # Update best feasible
            for ind, (c_max, sum_t2, e_max, f1, f3) in zip(pop, evals):
                if c_max < best_c_max:
                    best_c_max = c_max
                if c_max <= (1.0 + eps) * c_max_star + 1e-5:
                    if e_max < best_e_max:
                        best_e_max = e_max
                        
            # Next generation via tournament & crossover
            new_pop = []
            # Elitism: keep best 2
            sorted_indices = sorted(range(len(pop)), key=lambda i: evals[i][4]) # by fit_m3
            new_pop.append(pop[sorted_indices[0]])
            new_pop.append(pop[sorted_indices[1]])
            
            while len(new_pop) < self.pop_size:
                # Tournament selection
                i1, i2 = self.rng.choice(len(pop), 2, replace=False)
                p1 = pop[i1] if evals[i1][4] < evals[i2][4] else pop[i2]
                
                i3, i4 = self.rng.choice(len(pop), 2, replace=False)
                p2 = pop[i3] if evals[i3][4] < evals[i4][4] else pop[i4]
                
                # Crossover
                child = {}
                # Order crossover on perm
                cut1, cut2 = sorted(self.rng.choice(self.n_tasks, 2, replace=False))
                sub_p1 = p1["perm"][cut1:cut2]
                rem_p2 = [x for x in p2["perm"] if x not in sub_p1]
                child_perm = rem_p2[:cut1] + sub_p1 + rem_p2[cut1:]
                child["perm"] = repair_topological(child_perm, self.C)
                
                # Cutpoints uniform
                child["cuts"] = p1["cuts"] if self.rng.random() < 0.5 else p2["cuts"]
                if self.rng.random() < 0.2: # mutate cuts
                    child["cuts"] = sorted(self.rng.choice(np.arange(1, self.n_tasks), self.n_stations - 1, replace=False).tolist())
                    
                # Worker uniform
                child["workers"] = p1["workers"] if self.rng.random() < 0.5 else p2["workers"]
                if self.rng.random() < 0.2: # mutate workers
                    w = child["workers"][:]
                    idx1, idx2 = self.rng.choice(self.n_stations, 2, replace=False)
                    w[idx1], w[idx2] = w[idx2], w[idx1]
                    child["workers"] = w
                    
                new_pop.append(child)
                
            pop = new_pop
            
        return best_c_max, best_e_max

def main():
    print("=" * 80)
    print("RUNNING ALGORITHMIC BENCHMARK: EXACT DP VS. GENETIC ALGORITHM")
    print("=" * 80)
    
    # 1. Load train matrices
    with open("results/stage3_segments/train_optimization_matrices.json") as f:
        m_data = json.load(f)
    t_train = np.array(m_data["t_train_matrix_seconds"])
    e_train = np.array(m_data["E_train_matrix_rula"])
    
    # 2. Build Primary Train DAG
    tr0, he0 = s_dag.split(0)
    B0 = s_dag.before_matrix(tr0)
    C0 = s_dag.closure(B0 == len(tr0))
    
    solver = ExactDPSolver(C0, n_stations=6, n_workers=6)
    
    # 3. Sample 50 representative crews
    rng = np.random.default_rng(2026)
    n_eligible = len(m_data["eligible_operators"])
    crews = []
    crew_set = set()
    while len(crews) < 50:
        c = tuple(sorted(rng.choice(n_eligible, 6, replace=False).tolist()))
        if c not in crew_set:
            crew_set.add(c)
            crews.append(c)
            
    print(f"Benchmarking {len(crews)} distinct crews...")
    
    results = []
    dp_times = []
    ga_times = []
    ga_scaled_times = []
    m3_gaps = []
    m3_scaled_gaps = []
    
    # Benchmark across 30 representative crews for comprehensive scaling comparison
    benchmark_crews = crews[:30]
    print(f"Benchmarking {len(benchmark_crews)} distinct crews across DP, Standard GA (80x60), and Scaled GA (160x120)...")

    for idx, c in enumerate(benchmark_crews):
        t_crew = t_train[list(c), :]
        e_crew = e_train[list(c), :]
        
        # 1. Exact DP
        t0 = time.perf_counter()
        res = solver.solve_crew(t_crew, e_crew, eps_sweep=[0.10])
        t_dp = (time.perf_counter() - t0) * 1000.0 # ms
        dp_times.append(t_dp)
        
        c_max_dp = res["M1"]["c_max"]
        e_max_dp = res["M3_0.10"]["e_max"]
        
        # 2. Standard Genetic Algorithm (pop=80, generations=60)
        ga_std = GeneticAlgorithmALBP(C0, t_train, e_train, c, n_stations=6, pop_size=80, generations=60, seed=42 + idx)
        t0 = time.perf_counter()
        ga_c_max, ga_e_max = ga_std.solve(c_max_dp, eps=0.10)
        t_ga = (time.perf_counter() - t0) * 1000.0 # ms
        ga_times.append(t_ga)
        gap_e = ga_e_max - e_max_dp
        m3_gaps.append(gap_e)

        # 3. Scaled Genetic Algorithm (pop=160, generations=120)
        ga_scl = GeneticAlgorithmALBP(C0, t_train, e_train, c, n_stations=6, pop_size=160, generations=120, seed=1042 + idx)
        t0 = time.perf_counter()
        ga_scl_c_max, ga_scl_e_max = ga_scl.solve(c_max_dp, eps=0.10)
        t_ga_scl = (time.perf_counter() - t0) * 1000.0 # ms
        ga_scaled_times.append(t_ga_scl)
        gap_scl = ga_scl_e_max - e_max_dp
        m3_scaled_gaps.append(gap_scl)
        
        results.append({
            "crew_sample_id": idx,
            "crew_indices": list(c),
            "dp_runtime_ms": round(t_dp, 2),
            "ga_runtime_ms": round(t_ga, 2),
            "ga_scaled_runtime_ms": round(t_ga_scl, 2),
            "speedup_dp_vs_ga_std": round(t_ga / max(t_dp, 1e-3), 1),
            "speedup_dp_vs_ga_scaled": round(t_ga_scl / max(t_dp, 1e-3), 1),
            "dp_c_max": round(c_max_dp, 3),
            "ga_c_max": round(ga_c_max, 3),
            "ga_scaled_c_max": round(ga_scl_c_max, 3),
            "dp_e_max": round(e_max_dp, 3),
            "ga_e_max": round(ga_e_max, 3),
            "ga_scaled_e_max": round(ga_scl_e_max, 3),
            "optimality_gap_rula_std": round(gap_e, 4),
            "optimality_gap_rula_scaled": round(gap_scl, 4),
            "ga_std_reached_optimum": bool(gap_e <= 1e-4),
            "ga_scaled_reached_optimum": bool(gap_scl <= 1e-4)
        })
        
        if (idx + 1) % 5 == 0 or idx == len(benchmark_crews) - 1:
            print(f"  Processed {idx + 1}/{len(benchmark_crews)} crews: DP median {np.median(dp_times):.1f}ms | GA-Std {np.median(ga_times):.1f}ms (Gap: {np.mean(m3_gaps):.4f}) | GA-Scaled {np.median(ga_scaled_times):.1f}ms (Gap: {np.mean(m3_scaled_gaps):.4f})")
            
    df = pd.DataFrame(results)
    df.to_parquet("results/experiments/ga_benchmark_results.parquet", index=False)
    
    summary = {
        "n_benchmark_crews": len(benchmark_crews),
        "mean_dp_runtime_ms": float(np.mean(dp_times)),
        "median_dp_runtime_ms": float(np.median(dp_times)),
        "mean_ga_std_runtime_ms": float(np.mean(ga_times)),
        "median_ga_std_runtime_ms": float(np.median(ga_times)),
        "mean_ga_scaled_runtime_ms": float(np.mean(ga_scaled_times)),
        "median_ga_scaled_runtime_ms": float(np.median(ga_scaled_times)),
        "median_speedup_dp_over_ga_std": float(np.median(df["speedup_dp_vs_ga_std"])),
        "median_speedup_dp_over_ga_scaled": float(np.median(df["speedup_dp_vs_ga_scaled"])),
        "ga_std_failure_rate_pct": float(100.0 * np.mean(df["optimality_gap_rula_std"] > 1e-4)),
        "ga_scaled_failure_rate_pct": float(100.0 * np.mean(df["optimality_gap_rula_scaled"] > 1e-4)),
        "mean_ga_std_optimality_gap_rula": float(np.mean(df["optimality_gap_rula_std"])),
        "mean_ga_scaled_optimality_gap_rula": float(np.mean(df["optimality_gap_rula_scaled"])),
        "max_ga_std_optimality_gap_rula": float(np.max(df["optimality_gap_rula_std"])),
        "max_ga_scaled_optimality_gap_rula": float(np.max(df["optimality_gap_rula_scaled"])),
        "dp_global_optimality_guarantee_pct": 100.0
    }
    
    with open("results/experiments/ga_benchmark_results.json", "w") as f:
        json.dump(summary, f, indent=2)
        
    print("\nBenchmark Summary (Exact DP vs Standard GA vs Scaled GA):")
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
