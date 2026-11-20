"""*** SUPERSEDED by rotation_study_v2.py: its 'rotation' keeps task sets optimised for the original operators, so the throughput loss is an operator-station mismatch effect (fixed mismatched assignments lose as much), '8-hour shift' = 2,000 jobs = ~12-20 h, peak-exposure results were omitted, and no uncertainty was reported. Do not cite its conclusions. ***

Multi-Period Dynamic Operator Rotation Simulation over an 8-Hour Shift.
Evaluates static M1, static M3(0.10), and dynamic ergonomic rotation M3_rot.
Quantifies the amplification of ergonomic benefits over shift horizons.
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
def fast_shift_sim(service_times, B=2, warmup_jobs=100, measured_jobs=2000):
    """Simulates a 6-station line and returns departure times and job service durations."""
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
    throughput = measured_jobs / measured_duration
    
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
        
    station_mean_rula = station_rula_sum / np.maximum(station_dur, 1e-9)
    station_hae_frac = station_hae_time / np.maximum(station_dur, 1e-9)
    
    return station_dur, station_mean_rula, station_hae_frac

def main():
    print("=" * 80)
    print("RUNNING MULTI-PERIOD DYNAMIC OPERATOR ROTATION SIMULATION (8-HOUR SHIFT)")
    print("=" * 80)
    
    # 1. Load held-out evaluation pools
    pools_path = "results/stage3_segments/heldout_evaluation_pools.json"
    with open(pools_path) as f:
        pools = json.load(f)
        
    with open("results/stage3_segments/train_optimization_matrices.json") as f:
        m_data = json.load(f)
    op_names = m_data["operation_names"]
    
    # 2. Load DP allocations for M1 and M3(0.10)
    dp_df = pd.read_parquet("results/stage4_dp/dp_allocations_1000crews.parquet")
    m1_df = dp_df[(dp_df["dag"] == "primary_train_seed0_100") & (dp_df["method"] == "M1")]
    m3_df = dp_df[(dp_df["dag"] == "primary_train_seed0_100") & (dp_df["method"] == "M3_0.10")]
    
    n_sample_crews = 100 # Representative sample of 100 crews
    n_periods = 4       # 4 x 2-hour periods in an 8-hour shift
    jobs_per_period = 500
    total_jobs = n_periods * jobs_per_period
    n_reps = 10
    
    print(f"Simulating {n_sample_crews} crews across 8-hour shift ({n_periods} periods x {jobs_per_period} jobs = {total_jobs} jobs/rep, {n_reps} reps)...")
    
    # Rotation scheme: Cyclic offset across the 6 stations
    # Period 0: station s -> worker y[s]
    # Period p: station s -> worker y[(s + p) % 6]
    
    results = []
    
    for cid in range(n_sample_crews):
        m1_row = m1_df[m1_df["crew_id"] == cid].iloc[0]
        m3_row = m3_df[m3_df["crew_id"] == cid].iloc[0]
        
        # Station task sets (list of operation names for each station)
        m1_station_tasks = [[] for _ in range(6)]
        for op_idx, st in enumerate(m1_row["x_station_of_op"]):
            m1_station_tasks[st].append(op_names[op_idx])
            
        m3_station_tasks = [[] for _ in range(6)]
        for op_idx, st in enumerate(m3_row["x_station_of_op"]):
            m3_station_tasks[st].append(op_names[op_idx])
            
        m1_workers = list(m1_row["y_operator_id"])
        m3_workers = list(m3_row["y_operator_id"])
        
        # Crew members list
        crew_members = sorted(list(set(m1_workers)))
        
        for rep in range(n_reps):
            rng = np.random.default_rng(2026 + cid * 100 + rep)
            
            # ---------------------------------------------------------
            # Policy 1: Static M1 Baseline
            # ---------------------------------------------------------
            # Simulate service times for all jobs
            m1_services = np.zeros((total_jobs, 6), dtype=np.float64)
            m1_rulas = np.zeros((total_jobs, 6), dtype=np.float64)
            m1_haes = np.zeros((total_jobs, 6), dtype=np.float64)
            
            for s in range(6):
                w_op = m1_workers[s]
                d, r, h = sample_station_durations_and_exposures(m1_station_tasks[s], w_op, pools, total_jobs, rng)
                m1_services[:, s] = d
                m1_rulas[:, s] = r
                m1_haes[:, s] = h
                
            tp_m1, dur_m1 = fast_shift_sim(m1_services, B=2, warmup_jobs=100, measured_jobs=total_jobs-100)
            
            # Cumulative worker stats for M1
            worker_shift_exp_m1 = []
            worker_shift_hae_m1 = []
            for s in range(6):
                w_tot_time = np.sum(m1_services[100:, s])
                w_tot_rula_time = np.sum(m1_services[100:, s] * m1_rulas[100:, s])
                w_tot_hae_time = np.sum(m1_services[100:, s] * m1_haes[100:, s])
                worker_shift_exp_m1.append(w_tot_rula_time / max(w_tot_time, 1e-9))
                worker_shift_hae_m1.append(w_tot_hae_time / max(w_tot_time, 1e-9))
                
            peak_e_m1 = max(worker_shift_exp_m1)
            mean_hae_m1 = np.mean(worker_shift_hae_m1)
            
            # ---------------------------------------------------------
            # Policy 2: Static M3(0.10)
            # ---------------------------------------------------------
            m3_services = np.zeros((total_jobs, 6), dtype=np.float64)
            m3_rulas = np.zeros((total_jobs, 6), dtype=np.float64)
            m3_haes = np.zeros((total_jobs, 6), dtype=np.float64)
            
            for s in range(6):
                w_op = m3_workers[s]
                d, r, h = sample_station_durations_and_exposures(m3_station_tasks[s], w_op, pools, total_jobs, rng)
                m3_services[:, s] = d
                m3_rulas[:, s] = r
                m3_haes[:, s] = h
                
            tp_m3, dur_m3 = fast_shift_sim(m3_services, B=2, warmup_jobs=100, measured_jobs=total_jobs-100)
            
            worker_shift_exp_m3 = []
            worker_shift_hae_m3 = []
            for s in range(6):
                w_tot_time = np.sum(m3_services[100:, s])
                w_tot_rula_time = np.sum(m3_services[100:, s] * m3_rulas[100:, s])
                w_tot_hae_time = np.sum(m3_services[100:, s] * m3_haes[100:, s])
                worker_shift_exp_m3.append(w_tot_rula_time / max(w_tot_time, 1e-9))
                worker_shift_hae_m3.append(w_tot_hae_time / max(w_tot_time, 1e-9))
                
            peak_e_m3 = max(worker_shift_exp_m3)
            mean_hae_m3 = np.mean(worker_shift_hae_m3)
            
            # ---------------------------------------------------------
            # Policy 3: Dynamic Rotation M3_rot (4 periods x 500 jobs)
            # ---------------------------------------------------------
            rot_services = np.zeros((total_jobs, 6), dtype=np.float64)
            rot_rulas = np.zeros((total_jobs, 6), dtype=np.float64)
            rot_haes = np.zeros((total_jobs, 6), dtype=np.float64)
            
            # Track worker-specific cumulative totals across periods
            worker_time_rot = {w: 0.0 for w in crew_members}
            worker_rula_time_rot = {w: 0.0 for w in crew_members}
            worker_hae_time_rot = {w: 0.0 for w in crew_members}
            
            for p in range(n_periods):
                j_start = p * jobs_per_period
                j_end = (p + 1) * jobs_per_period
                
                # In period p, station s is staffed by rotated worker
                for s in range(6):
                    w_op = m3_workers[(s + p) % 6]
                    d, r, h = sample_station_durations_and_exposures(m3_station_tasks[s], w_op, pools, jobs_per_period, rng)
                    rot_services[j_start:j_end, s] = d
                    rot_rulas[j_start:j_end, s] = r
                    rot_haes[j_start:j_end, s] = h
                    
                    if j_start >= 100: # past warmup
                        w_t = np.sum(d)
                        worker_time_rot[w_op] += w_t
                        worker_rula_time_rot[w_op] += np.sum(d * r)
                        worker_hae_time_rot[w_op] += np.sum(d * h)
                    elif j_end > 100:
                        slice_d = d[100 - j_start:]
                        slice_r = r[100 - j_start:]
                        slice_h = h[100 - j_start:]
                        w_t = np.sum(slice_d)
                        worker_time_rot[w_op] += w_t
                        worker_rula_time_rot[w_op] += np.sum(slice_d * slice_r)
                        worker_hae_time_rot[w_op] += np.sum(slice_d * slice_h)
                        
            tp_rot, dur_rot = fast_shift_sim(rot_services, B=2, warmup_jobs=100, measured_jobs=total_jobs-100)
            
            worker_shift_exp_rot = [worker_rula_time_rot[w] / max(worker_time_rot[w], 1e-9) for w in crew_members]
            worker_shift_hae_rot = [worker_hae_time_rot[w] / max(worker_time_rot[w], 1e-9) for w in crew_members]
            
            peak_e_rot = max(worker_shift_exp_rot)
            mean_hae_rot = np.mean(worker_shift_hae_rot)
            
            results.append({
                "crew_id": cid,
                "rep": rep,
                "tp_m1": tp_m1,
                "tp_m3": tp_m3,
                "tp_rot": tp_rot,
                "peak_e_m1": peak_e_m1,
                "peak_e_m3": peak_e_m3,
                "peak_e_rot": peak_e_rot,
                "hae_m1": mean_hae_m1,
                "hae_m3": mean_hae_m3,
                "hae_rot": mean_hae_rot,
                "delta_peak_e_m3": peak_e_m3 - peak_e_m1,
                "delta_peak_e_rot": peak_e_rot - peak_e_m1,
                "delta_hae_m3_pct": (mean_hae_m3 - mean_hae_m1) * 100.0,
                "delta_hae_rot_pct": (mean_hae_rot - mean_hae_m1) * 100.0,
                "rel_tp_m3_pct": (tp_m3 - tp_m1) / tp_m1 * 100.0,
                "rel_tp_rot_pct": (tp_rot - tp_m1) / tp_m1 * 100.0
            })
            
        if (cid + 1) % 20 == 0:
            print(f"  Processed {cid + 1}/{n_sample_crews} crews ({len(results)} runs total).")
            
    df = pd.DataFrame(results)
    df.to_parquet("results/experiments/dynamic_rotation_results.parquet", index=False)
    
    summary = {
        "n_crews": n_sample_crews,
        "n_replications": n_reps,
        "total_shift_simulations": len(results),
        "shift_hours": 8.0,
        "rotation_periods": n_periods,
        "jobs_per_shift": total_jobs,
        "m1_baseline": {
            "mean_throughput": float(np.mean(df["tp_m1"])),
            "mean_peak_shift_exposure": float(np.mean(df["peak_e_m1"])),
            "mean_shift_hae_pct": float(np.mean(df["hae_m1"]) * 100.0)
        },
        "m3_static": {
            "mean_throughput": float(np.mean(df["tp_m3"])),
            "rel_throughput_change_pct": float(np.mean(df["rel_tp_m3_pct"])),
            "mean_peak_shift_exposure": float(np.mean(df["peak_e_m3"])),
            "delta_peak_exposure": float(np.mean(df["delta_peak_e_m3"])),
            "mean_shift_hae_pct": float(np.mean(df["hae_m3"]) * 100.0),
            "delta_shift_hae_pct": float(np.mean(df["delta_hae_m3_pct"]))
        },
        "m3_dynamic_rotation": {
            "mean_throughput": float(np.mean(df["tp_rot"])),
            "rel_throughput_change_pct": float(np.mean(df["rel_tp_rot_pct"])),
            "mean_peak_shift_exposure": float(np.mean(df["peak_e_rot"])),
            "delta_peak_exposure": float(np.mean(df["delta_peak_e_rot"])),
            "mean_shift_hae_pct": float(np.mean(df["hae_rot"]) * 100.0),
            "delta_shift_hae_pct": float(np.mean(df["delta_hae_rot_pct"])),
            "amplification_factor_vs_static": float(np.mean(df["delta_peak_e_rot"]) / np.mean(df["delta_peak_e_m3"]))
        }
    }
    
    with open("results/experiments/dynamic_rotation_results.json", "w") as f:
        json.dump(summary, f, indent=2)
        
    print("\nDynamic Rotation 8-Hour Shift Summary:")
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
