"""*** SUPERSEDED by rotation_study_v2.py (same design flaws as simulate_dynamic_rotation.py; '1/2/4-hour' labels are job counts). Do not cite its conclusions. ***

Multi-Interval Dynamic Operator Rotation Simulation over an 8-Hour Shift.
Evaluates:
- Static M1 Baseline (No rotation)
- Static M3(0.10) (No rotation, static ergonomic balancing)
- Dynamic Rotation 1-Hour Interval (8 periods x 250 jobs)
- Dynamic Rotation 2-Hour Interval (4 periods x 500 jobs)
- Dynamic Rotation 4-Hour Interval (2 periods x 1000 jobs)

Quantifies throughput penalty, peak worker exposure, and shift-level HAE across rotation frequencies.
"""
import os as _os; _os.makedirs('results/experiments', exist_ok=True)  # clean-checkout safety (verification audit)
import json
import os
import sys
import time
import numpy as np
import pandas as pd
import numba

sys.path.insert(0, '.')

@numba.njit
def fast_shift_sim(service_times, B=2, warmup_jobs=100, measured_jobs=1900):
    """Simulates a 6-station line with finite buffer B=2 and returns throughput."""
    total_jobs, n_stations = service_times.shape
    S = np.zeros((total_jobs, n_stations), dtype=np.float64)
    C = np.zeros((total_jobs, n_stations), dtype=np.float64)
    D = np.zeros((total_jobs, n_stations), dtype=np.float64)
    
    for j in range(total_jobs):
        for s in range(n_stations):
            if s == 0:
                s_prev = D[j - 1, 0] if j > 0 else 0.0
                S[j, 0] = s_prev
            else:
                s_prev = D[j - 1, s] if j > 0 else 0.0
                j_avail = D[j, s - 1]
                S[j, s] = s_prev if s_prev > j_avail else j_avail
                
            C[j, s] = S[j, s] + service_times[j, s]
            
            if s == n_stations - 1:
                D[j, s] = C[j, s]
            else:
                if j < B:
                    D[j, s] = C[j, s]
                else:
                    buf_free = S[j - B, s + 1]
                    D[j, s] = C[j, s] if C[j, s] > buf_free else buf_free
                    
    t_start = D[warmup_jobs - 1, n_stations - 1]
    t_end = D[total_jobs - 1, n_stations - 1]
    measured_duration = t_end - t_start
    throughput = measured_jobs / max(measured_duration, 1e-9)
    
    return throughput, measured_duration

def sample_station_durations_and_exposures(task_set, operator_id, pools, n_jobs, rng):
    """Samples duration and RULA exposure for a station from held-out pools."""
    station_dur = np.zeros(n_jobs, dtype=np.float64)
    station_rula_sum = np.zeros(n_jobs, dtype=np.float64)
    station_hae_time = np.zeros(n_jobs, dtype=np.float64)
    
    op_key = str(operator_id)
    for task_name in task_set:
        pool_dur = pools[op_key][task_name]["durations_s"]
        pool_rula = pools[op_key][task_name]["rula_scores"]
        pool_hae = pools[op_key][task_name]["hae_fractions"]
        
        n_p = len(pool_dur)
        idx = rng.choice(n_p, size=n_jobs, replace=True)
        
        d = np.array(pool_dur)[idx]
        r = np.array(pool_rula)[idx]
        h = np.array(pool_hae)[idx]
        
        station_dur += d
        station_rula_sum += d * r
        station_hae_time += d * h
        
    return station_dur, station_rula_sum, station_hae_time

def simulate_policy_rotation(m3_station_tasks, m3_workers, crew_members, pools, n_periods, jobs_per_period, total_jobs, rng):
    """Simulates dynamic rotation under specified period count."""
    rot_services = np.zeros((total_jobs, 6), dtype=np.float64)
    worker_time = {w: 0.0 for w in crew_members}
    worker_rula_time = {w: 0.0 for w in crew_members}
    worker_hae_time = {w: 0.0 for w in crew_members}
    
    for p in range(n_periods):
        j_start = p * jobs_per_period
        j_end = (p + 1) * jobs_per_period
        
        for s in range(6):
            w_op = m3_workers[(s + p) % 6]
            d, r_sum, h_time = sample_station_durations_and_exposures(m3_station_tasks[s], w_op, pools, jobs_per_period, rng)
            rot_services[j_start:j_end, s] = d
            
            if j_start >= 100: # past warmup
                worker_time[w_op] += np.sum(d)
                worker_rula_time[w_op] += np.sum(r_sum)
                worker_hae_time[w_op] += np.sum(h_time)
            elif j_end > 100:
                s_idx = 100 - j_start
                worker_time[w_op] += np.sum(d[s_idx:])
                worker_rula_time[w_op] += np.sum(r_sum[s_idx:])
                worker_hae_time[w_op] += np.sum(h_time[s_idx:])
                
    tp, dur = fast_shift_sim(rot_services, B=2, warmup_jobs=100, measured_jobs=total_jobs-100)
    
    peak_e = max(worker_rula_time[w] / max(worker_time[w], 1e-9) for w in crew_members)
    mean_hae = np.mean([worker_hae_time[w] / max(worker_time[w], 1e-9) for w in crew_members])
    
    return tp, peak_e, mean_hae

def main():
    print("=" * 80)
    print("RUNNING MULTI-INTERVAL DYNAMIC OPERATOR ROTATION SIMULATION (8-HOUR SHIFT)")
    print("Intervals: 1-Hour (8x250), 2-Hour (4x500), 4-Hour (2x1000)")
    print("=" * 80)
    
    pools_path = "results/stage3_segments/heldout_evaluation_pools.json"
    with open(pools_path) as f:
        pools = json.load(f)
        
    with open("results/stage3_segments/train_optimization_matrices.json") as f:
        m_data = json.load(f)
    op_names = m_data["operation_names"]
    
    dp_df = pd.read_parquet("results/stage4_dp/dp_allocations_1000crews.parquet")
    m1_df = dp_df[(dp_df["dag"] == "primary_train_seed0_100") & (dp_df["method"] == "M1")]
    m3_df = dp_df[(dp_df["dag"] == "primary_train_seed0_100") & (dp_df["method"] == "M3_0.10")]
    
    n_sample_crews = 100
    total_jobs = 2000
    n_reps = 10
    
    results = []
    
    for cid in range(n_sample_crews):
        m1_row = m1_df[m1_df["crew_id"] == cid].iloc[0]
        m3_row = m3_df[m3_df["crew_id"] == cid].iloc[0]
        
        m1_station_tasks = [[] for _ in range(6)]
        for op_idx, st in enumerate(m1_row["x_station_of_op"]):
            m1_station_tasks[st].append(op_names[op_idx])
            
        m3_station_tasks = [[] for _ in range(6)]
        for op_idx, st in enumerate(m3_row["x_station_of_op"]):
            m3_station_tasks[st].append(op_names[op_idx])
            
        m1_workers = list(m1_row["y_operator_id"])
        m3_workers = list(m3_row["y_operator_id"])
        crew_members = sorted(list(set(m1_workers)))
        
        for rep in range(n_reps):
            rng = np.random.default_rng(2026 + cid * 100 + rep)
            
            # 1. Static M1
            m1_services = np.zeros((total_jobs, 6), dtype=np.float64)
            m1_w_time = {w: 0.0 for w in crew_members}
            m1_w_rula = {w: 0.0 for w in crew_members}
            m1_w_hae = {w: 0.0 for w in crew_members}
            for s in range(6):
                w_op = m1_workers[s]
                d, r_sum, h_time = sample_station_durations_and_exposures(m1_station_tasks[s], w_op, pools, total_jobs, rng)
                m1_services[:, s] = d
                m1_w_time[w_op] += np.sum(d[100:])
                m1_w_rula[w_op] += np.sum(r_sum[100:])
                m1_w_hae[w_op] += np.sum(h_time[100:])
            tp_m1, _ = fast_shift_sim(m1_services, B=2, warmup_jobs=100, measured_jobs=total_jobs-100)
            peak_e_m1 = max(m1_w_rula[w] / max(m1_w_time[w], 1e-9) for w in crew_members)
            hae_m1 = np.mean([m1_w_hae[w] / max(m1_w_time[w], 1e-9) for w in crew_members])
            
            # 2. Static M3(0.10)
            m3_services = np.zeros((total_jobs, 6), dtype=np.float64)
            m3_w_time = {w: 0.0 for w in crew_members}
            m3_w_rula = {w: 0.0 for w in crew_members}
            m3_w_hae = {w: 0.0 for w in crew_members}
            for s in range(6):
                w_op = m3_workers[s]
                d, r_sum, h_time = sample_station_durations_and_exposures(m3_station_tasks[s], w_op, pools, total_jobs, rng)
                m3_services[:, s] = d
                m3_w_time[w_op] += np.sum(d[100:])
                m3_w_rula[w_op] += np.sum(r_sum[100:])
                m3_w_hae[w_op] += np.sum(h_time[100:])
            tp_m3, _ = fast_shift_sim(m3_services, B=2, warmup_jobs=100, measured_jobs=total_jobs-100)
            peak_e_m3 = max(m3_w_rula[w] / max(m3_w_time[w], 1e-9) for w in crew_members)
            hae_m3 = np.mean([m3_w_hae[w] / max(m3_w_time[w], 1e-9) for w in crew_members])
            
            # 3. Dynamic Rotation: 1-Hour (8 periods x 250 jobs)
            tp_rot_1h, peak_e_rot_1h, hae_rot_1h = simulate_policy_rotation(
                m3_station_tasks, m3_workers, crew_members, pools, n_periods=8, jobs_per_period=250, total_jobs=total_jobs, rng=rng
            )
            
            # 4. Dynamic Rotation: 2-Hour (4 periods x 500 jobs)
            tp_rot_2h, peak_e_rot_2h, hae_rot_2h = simulate_policy_rotation(
                m3_station_tasks, m3_workers, crew_members, pools, n_periods=4, jobs_per_period=500, total_jobs=total_jobs, rng=rng
            )
            
            # 5. Dynamic Rotation: 4-Hour (2 periods x 1000 jobs)
            tp_rot_4h, peak_e_rot_4h, hae_rot_4h = simulate_policy_rotation(
                m3_station_tasks, m3_workers, crew_members, pools, n_periods=2, jobs_per_period=1000, total_jobs=total_jobs, rng=rng
            )
            
            results.append({
                "crew_id": cid,
                "rep": rep,
                "tp_m1": tp_m1,
                "tp_m3": tp_m3,
                "tp_rot_1h": tp_rot_1h,
                "tp_rot_2h": tp_rot_2h,
                "tp_rot_4h": tp_rot_4h,
                "peak_e_m1": peak_e_m1,
                "peak_e_m3": peak_e_m3,
                "peak_e_rot_1h": peak_e_rot_1h,
                "peak_e_rot_2h": peak_e_rot_2h,
                "peak_e_rot_4h": peak_e_rot_4h,
                "hae_m1": hae_m1,
                "hae_m3": hae_m3,
                "hae_rot_1h": hae_rot_1h,
                "hae_rot_2h": hae_rot_2h,
                "hae_rot_4h": hae_rot_4h,
                "rel_tp_m3_pct": (tp_m3 - tp_m1) / tp_m1 * 100.0,
                "rel_tp_rot_1h_pct": (tp_rot_1h - tp_m1) / tp_m1 * 100.0,
                "rel_tp_rot_2h_pct": (tp_rot_2h - tp_m1) / tp_m1 * 100.0,
                "rel_tp_rot_4h_pct": (tp_rot_4h - tp_m1) / tp_m1 * 100.0,
                "delta_peak_m3": peak_e_m3 - peak_e_m1,
                "delta_peak_rot_1h": peak_e_rot_1h - peak_e_m1,
                "delta_peak_rot_2h": peak_e_rot_2h - peak_e_m1,
                "delta_peak_rot_4h": peak_e_rot_4h - peak_e_m1,
            })
            
        if (cid + 1) % 25 == 0:
            print(f"  Processed {cid + 1}/{n_sample_crews} crews ({len(results)} runs total).")
            
    df = pd.DataFrame(results)
    df.to_parquet("results/experiments/rotation_interval_sensitivity.parquet", index=False)
    
    summary = {
        "n_crews": n_sample_crews,
        "n_replications": n_reps,
        "total_shift_simulations": len(results),
        "shift_hours": 8.0,
        "m1_baseline": {
            "mean_throughput": float(np.mean(df["tp_m1"])),
            "mean_peak_exposure": float(np.mean(df["peak_e_m1"])),
            "mean_hae_pct": float(np.mean(df["hae_m1"]) * 100.0)
        },
        "m3_static": {
            "mean_throughput": float(np.mean(df["tp_m3"])),
            "rel_throughput_change_pct": float(np.mean(df["rel_tp_m3_pct"])),
            "mean_peak_exposure": float(np.mean(df["peak_e_m3"])),
            "delta_peak_exposure": float(np.mean(df["delta_peak_m3"])),
            "mean_hae_pct": float(np.mean(df["hae_m3"]) * 100.0)
        },
        "rotation_1h": {
            "interval_hours": 1.0,
            "periods": 8,
            "mean_throughput": float(np.mean(df["tp_rot_1h"])),
            "rel_throughput_change_pct": float(np.mean(df["rel_tp_rot_1h_pct"])),
            "mean_peak_exposure": float(np.mean(df["peak_e_rot_1h"])),
            "delta_peak_exposure": float(np.mean(df["delta_peak_rot_1h"])),
            "mean_hae_pct": float(np.mean(df["hae_rot_1h"]) * 100.0)
        },
        "rotation_2h": {
            "interval_hours": 2.0,
            "periods": 4,
            "mean_throughput": float(np.mean(df["tp_rot_2h"])),
            "rel_throughput_change_pct": float(np.mean(df["rel_tp_rot_2h_pct"])),
            "mean_peak_exposure": float(np.mean(df["peak_e_rot_2h"])),
            "delta_peak_exposure": float(np.mean(df["delta_peak_rot_2h"])),
            "mean_hae_pct": float(np.mean(df["hae_rot_2h"]) * 100.0)
        },
        "rotation_4h": {
            "interval_hours": 4.0,
            "periods": 2,
            "mean_throughput": float(np.mean(df["tp_rot_4h"])),
            "rel_throughput_change_pct": float(np.mean(df["rel_tp_rot_4h_pct"])),
            "mean_peak_exposure": float(np.mean(df["peak_e_rot_4h"])),
            "delta_peak_exposure": float(np.mean(df["delta_peak_rot_4h"])),
            "mean_hae_pct": float(np.mean(df["hae_rot_4h"]) * 100.0)
        }
    }
    
    with open("results/experiments/rotation_interval_sensitivity.json", "w") as f:
        json.dump(summary, f, indent=2)
        
    print("\nRotation Interval Sensitivity Summary:")
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
