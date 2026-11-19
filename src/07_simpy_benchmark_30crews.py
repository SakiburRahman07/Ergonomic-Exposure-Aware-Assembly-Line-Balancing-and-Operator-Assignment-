"""Mandatory 30-Crew SimPy Runtime Benchmark.
Runs 30 crews x 6 methods x 10 reps (1,800 simulations).
Measures wall-clock time and extrapolates total time for 1,000 crews.
"""
import json
import os
import sys
import time
import numpy as np
import pandas as pd
from joblib import Parallel, delayed

sys.path.insert(0, '.')
from src.ergo.des_simpy import SerialLineSim

def simulate_single_run(row_dict, rep, heldout_pools, buffer_cap=2, base_seed=42000):
    cid = row_dict["crew_id"]
    method = row_dict["method"]
    method_idx = ["M1", "M2", "M3_0.00", "M3_0.05", "M3_0.10", "M3_0.20"].index(method)
    seed = base_seed + cid * 1000 + method_idx * 10 + rep
    
    x_station_of_op = row_dict["x_station_of_op"] # 17 station indices
    y_operator_id = row_dict["y_operator_id"]     # 6 operator IDs
    
    # Map station to list of operation names
    op_names = ["1", "2a", "2b", "2c", "3a", "3b", "3c", "4", "5", "6", "7", "8", "9", "10", "11a", "11b", "12"]
    station_ops = [[] for _ in range(6)]
    for a_idx, st in enumerate(x_station_of_op):
        station_ops[st].append(op_names[a_idx])
        
    sim = SerialLineSim(
        station_ops=station_ops,
        station_workers=y_operator_id,
        heldout_pools=heldout_pools,
        buffer_cap=buffer_cap,
        warmup_jobs=200,
        measured_jobs=2000,
        seed=seed
    )
    res = sim.run()
    
    return {
        "crew_id": cid,
        "method": method,
        "rep": rep,
        "throughput": res["throughput"],
        "mean_wip": res["mean_wip"],
        "mean_flow_time": res["mean_flow_time"],
        "bottleneck_station": res["bottleneck_station"],
        "heldout_E_max": res["heldout_E_max"],
        "heldout_HAE": res["heldout_HAE"],
        "AL1": res["rula_action_levels"]["AL1"],
        "AL2": res["rula_action_levels"]["AL2"],
        "AL3": res["rula_action_levels"]["AL3"],
        "AL4": res["rula_action_levels"]["AL4"]
    }

def main():
    print("=" * 80)
    print("STAGE 5: MANDATORY 30-CREW RUNTIME BENCHMARK")
    print("=" * 80)
    
    # Load allocations
    df_alloc = pd.read_parquet("results/stage4_dp/dp_allocations_1000crews.parquet")
    methods = ["M1", "M2", "M3_0.00", "M3_0.05", "M3_0.10", "M3_0.20"]
    df_benchmark = df_alloc[(df_alloc["crew_id"] < 30) & (df_alloc["method"].isin(methods))]
    
    # Load held-out evaluation pools
    with open("results/stage3_segments/heldout_evaluation_pools.json") as f:
        heldout_pools = json.load(f)
        
    print(f"Loaded {len(df_benchmark)} crew-method allocations (30 crews x 6 methods).")
    print(f"Total simulations to execute: 30 crews x 6 methods x 10 replications = 1,800 runs.")
    
    # Prepare task arguments
    tasks = []
    for _, row in df_benchmark.iterrows():
        r_dict = row.to_dict()
        for rep in range(10):
            tasks.append((r_dict, rep))
            
    print(f"\nExecuting 1,800 runs in parallel using joblib (n_jobs=-1, 8 cores)...")
    t0 = time.time()
    results = Parallel(n_jobs=-1, batch_size=10)(
        delayed(simulate_single_run)(r_dict, rep, heldout_pools, buffer_cap=2)
        for r_dict, rep in tasks
    )
    elapsed = time.time() - t0
    
    df_res = pd.DataFrame(results)
    
    # Compute benchmark metrics
    ms_per_run = (elapsed / len(tasks)) * 1000
    sec_per_crew = elapsed / 30.0
    extrapolated_1000_crews_min = (sec_per_crew * 1000) / 60.0
    
    print("\n" + "=" * 80)
    print("30-CREW BENCHMARK RESULTS:")
    print(f"  Total runs completed: {len(results):,}")
    print(f"  Wall-clock time:      {elapsed:.2f} s")
    print(f"  Time per run:         {ms_per_run:.2f} ms")
    print(f"  Time per crew:        {sec_per_crew:.2f} s")
    print(f"  Extrapolated 1,000 crews: {extrapolated_1000_crews_min:.2f} min ({extrapolated_1000_crews_min * 60:.1f} s)")
    print("=" * 80)
    
    # Summary of means across the 30 crews
    summary = df_res.groupby("method").agg({
        "throughput": ["mean", "std"],
        "mean_wip": "mean",
        "heldout_E_max": "mean",
        "heldout_HAE": "mean"
    })
    print("\nPreliminary 30-Crew Metric Means (Held-Out SimPy):")
    print(summary)
    
    benchmark_report = {
        "n_crews": 30,
        "replications_per_crew_method": 10,
        "total_runs": len(tasks),
        "wall_clock_seconds": elapsed,
        "ms_per_run": ms_per_run,
        "seconds_per_crew": sec_per_crew,
        "extrapolated_1000_crews_minutes": extrapolated_1000_crews_min
    }
    
    os.makedirs("results/stage5_simpy", exist_ok=True)
    with open("results/stage5_simpy/benchmark_30crews_summary.json", "w") as f:
        json.dump(benchmark_report, f, indent=2)
    print(f"\nSaved benchmark summary: results/stage5_simpy/benchmark_30crews_summary.json")

if __name__ == "__main__":
    main()
