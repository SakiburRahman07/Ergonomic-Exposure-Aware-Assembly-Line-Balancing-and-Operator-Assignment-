"""Stage 4: Optimization of 1,000 Crews across M1, M2, and M3(eps).
Implements PROPOSAL_AMENDED_v3.md §4:
- 1,000 distinct 6-operator crews sampled with fixed seed (2026).
- Primary train-derived DAG (seed 0, 100%, 75 order ideals).
- Lower bounds LB1, LB2, and efficiency ratio for every crew.
- Operation 9 binding analysis and isolation check (v3-3).
- Exact DP solutions for M1, M2, M3(eps in {0.0, 0.05, 0.10, 0.20}), and M3(inf).
- Sensitivity DAG evaluations (Train 99%, Train 97%, Train seeds 1-5, All-217).
- Outputs saved to results/stage4_dp/ and mirrored to Google Drive checkpoint.
"""
import glob
import json
import math
import os
import sys
import time
import numpy as np
import pandas as pd

sys.path.insert(0, '.')
sys.path.insert(0, 'stage0/scripts')

from src.ergo.dp_solver import ExactDPSolver, get_order_ideals, count_feasible_maps
import split_dag_v3 as s_dag

def sample_crews(n_crews, eligible_operators, seed=2026):
    """Samples n_crews distinct 6-operator crews from eligible_operators."""
    rng = np.random.default_rng(seed)
    n_eligible = len(eligible_operators)
    crews = []
    crew_set = set()
    while len(crews) < n_crews:
        # draw 6 distinct indices
        c = tuple(sorted(rng.choice(n_eligible, 6, replace=False).tolist()))
        if c not in crew_set:
            crew_set.add(c)
            crews.append(c)
    return crews

def main():
    print("=" * 80)
    print("STAGE 4: EXACT DP OPTIMIZATION FOR 1,000 CREWS")
    print("=" * 80)
    
    t_start = time.time()
    
    # 1. Load optimization matrices
    matrices_path = "results/stage3_segments/train_optimization_matrices.json"
    assert os.path.exists(matrices_path), f"Missing {matrices_path}"
    with open(matrices_path) as f:
        m_data = json.load(f)
        
    eligible_ops = m_data["eligible_operators"]
    op_names = m_data["operation_names"]
    t_train = np.array(m_data["t_train_matrix_seconds"])
    e_train = np.array(m_data["E_train_matrix_rula"])
    n_eligible = len(eligible_ops)
    n_ops = len(op_names)
    op9_idx = op_names.index("9")
    
    print(f"Loaded train optimization matrices: {n_eligible} operators, {n_ops} operations.")
    print(f"Eligible operators: {eligible_ops}")
    print(f"Operation 9 index: {op9_idx}")
    
    # 2. Build Primary Train DAG (Seed 0, 100%)
    labels_dir = "stage0/labels"
    tr0, he0 = s_dag.split(0)
    B0 = s_dag.before_matrix(tr0)
    C0 = s_dag.closure(B0 == len(tr0))
    
    primary_solver = ExactDPSolver(C0, n_stations=6, n_workers=6)
    n_maps, n_allocs = primary_solver.count_allocations()
    print(f"\nPrimary Train DAG (Seed 0, 100%):")
    print(f"  Order ideals: {primary_solver.n_ideals}")
    print(f"  Feasible task-station maps: {n_maps:,}")
    print(f"  Total allocations (x 720): {n_allocs:,}")
    
    # 3. Sample 1,000 distinct crews
    n_crews = 1000
    crew_seed = 2026
    crews_indices = sample_crews(n_crews, eligible_ops, seed=crew_seed)
    print(f"\nSampled {len(crews_indices)} distinct 6-operator crews (seed {crew_seed}).")
    
    # Save crew definitions
    os.makedirs("results/stage4_dp", exist_ok=True)
    crew_definitions = []
    for cid, c_idx in enumerate(crews_indices):
        crew_definitions.append({
            "crew_id": cid,
            "crew_indices": list(c_idx),
            "operator_ids": [eligible_ops[i] for i in c_idx]
        })
    with open("results/stage4_dp/crew_definitions.json", "w") as f:
        json.dump(crew_definitions, f, indent=2)
        
    # 4. Optimize all 1,000 crews on Primary DAG
    print(f"\nOptimizing {n_crews} crews across M1, M2, and M3(eps in [0.0, 0.05, 0.10, 0.20])...")
    eps_sweep = [0.0, 0.05, 0.10, 0.20]
    
    records = []
    crew_summaries = []
    
    t_opt_start = time.time()
    for cid, c_idx in enumerate(crews_indices):
        t_crew = t_train[list(c_idx), :]
        e_crew = e_train[list(c_idx), :]
        op_ids = [eligible_ops[i] for i in c_idx]
        
        res = primary_solver.solve_crew(t_crew, e_crew, eps_sweep=eps_sweep)
        
        lb1 = res['lb1']
        lb2 = res['lb2']
        binding_op_idx = res['binding_op_idx']
        is_op9_binding = res['is_op9_binding']
        op9_isolated = res['M1']['op9_station_isolated']
        
        c_summary = {
            "crew_id": cid,
            "operator_ids": op_ids,
            "lb1": lb1,
            "lb2": lb2,
            "binding_op": op_names[binding_op_idx],
            "is_op9_binding": is_op9_binding,
            "op9_isolated_M1": op9_isolated,
            "M1_c_max": res['M1']['c_max'],
            "M1_eff_ratio": res['M1']['eff_ratio'],
            "M1_e_max": res['M1']['e_max'],
            "M2_c_max": res['M2']['c_max'],
            "M2_e_max": res['M2']['e_max'],
            "M3_0.10_c_max": res['M3_0.10']['c_max'],
            "M3_0.10_e_max": res['M3_0.10']['e_max'],
            "M3_inf_e_max": res['M3_inf']['e_max']
        }
        crew_summaries.append(c_summary)
        
        methods = ["M1", "M2"] + [f"M3_{eps:.2f}" for eps in eps_sweep] + ["M3_inf"]
        for m in methods:
            m_res = res[m]
            # Convert station worker indices to actual operator IDs
            y_worker_ids = [op_ids[w_idx] for w_idx in m_res['y']]
            records.append({
                "crew_id": cid,
                "dag": "primary_train_seed0_100",
                "method": m,
                "eps": m_res.get('eps', np.nan),
                "c_max": m_res['c_max'],
                "sum_t2": m_res['sum_t2'],
                "e_max": m_res['e_max'],
                "lb1": lb1,
                "lb2": lb2,
                "eff_ratio": m_res['eff_ratio'],
                "binding_op_idx": binding_op_idx,
                "binding_op_name": op_names[binding_op_idx],
                "is_op9_binding": is_op9_binding,
                "op9_isolated_M1": op9_isolated,
                "x_station_of_op": list(m_res['x']),
                "y_worker_index": list(m_res['y']),
                "y_operator_id": y_worker_ids,
                "station_T": list(m_res['T']),
                "station_E": list(m_res['E'])
            })
            
        if (cid + 1) % 100 == 0:
            elapsed = time.time() - t_opt_start
            print(f"  Solved {cid + 1}/{n_crews} crews... ({elapsed:.1f} s, {elapsed / (cid + 1) * 1000:.1f} ms/crew)")
            
    df_allocations = pd.DataFrame(records)
    print(f"\nOptimization complete! Generated {len(df_allocations):,} allocation records.")
    
    # Save Parquet and CSV
    parquet_path = "results/stage4_dp/dp_allocations_1000crews.parquet"
    df_allocations.to_parquet(parquet_path, index=False)
    print(f"Saved primary allocations: {parquet_path}")
    
    # Also save compact CSV without vector columns for rapid inspection
    csv_compact = df_allocations.drop(columns=["x_station_of_op", "y_worker_index", "y_operator_id", "station_T", "station_E"])
    csv_path = "results/stage4_dp/dp_allocations_1000crews_summary.csv"
    csv_compact.to_csv(csv_path, index=False)
    print(f"Saved summary CSV: {csv_path}")
    
    # 5. Compute Key Scientific Summary Metrics
    df_m1 = df_allocations[df_allocations["method"] == "M1"]
    df_m2 = df_allocations[df_allocations["method"] == "M2"]
    df_m3_10 = df_allocations[df_allocations["method"] == "M3_0.10"]
    df_m3_00 = df_allocations[df_allocations["method"] == "M3_0.00"]
    df_m3_05 = df_allocations[df_allocations["method"] == "M3_0.05"]
    df_m3_20 = df_allocations[df_allocations["method"] == "M3_0.20"]
    df_m3_inf = df_allocations[df_allocations["method"] == "M3_inf"]
    
    lb1_vals = df_m1["lb1"].values
    lb2_vals = df_m1["lb2"].values
    eff_vals = df_m1["eff_ratio"].values
    op9_binding_share = float(df_m1["is_op9_binding"].mean())
    op9_isolated_share = float(df_m1["op9_isolated_M1"].mean())
    lb1_gt_lb2_share = float((lb1_vals > lb2_vals).mean())
    
    summary_metrics = {
        "n_crews": n_crews,
        "n_eligible_operators": n_eligible,
        "crew_seed": crew_seed,
        "primary_dag": {
            "name": "Train, seed 0, 100%",
            "order_ideals": primary_solver.n_ideals,
            "feasible_maps": n_maps,
            "total_allocations": n_allocs
        },
        "lower_bounds": {
            "lb1_median": float(np.median(lb1_vals)),
            "lb1_p5": float(np.percentile(lb1_vals, 5)),
            "lb1_p95": float(np.percentile(lb1_vals, 95)),
            "lb2_median": float(np.median(lb2_vals)),
            "lb2_p5": float(np.percentile(lb2_vals, 5)),
            "lb2_p95": float(np.percentile(lb2_vals, 95)),
            "fraction_lb1_gt_lb2": lb1_gt_lb2_share,
            "fraction_op9_binding_lb1": op9_binding_share,
            "fraction_op9_isolated_M1": op9_isolated_share,
            "m1_eff_ratio_median": float(np.median(eff_vals)),
            "m1_eff_ratio_mean": float(np.mean(eff_vals)),
            "m1_eff_ratio_p5": float(np.percentile(eff_vals, 5)),
            "m1_eff_ratio_p95": float(np.percentile(eff_vals, 95))
        },
        "method_means": {
            "M1": {
                "c_max_mean": float(df_m1["c_max"].mean()),
                "c_max_median": float(df_m1["c_max"].median()),
                "e_max_mean": float(df_m1["e_max"].mean()),
                "e_max_median": float(df_m1["e_max"].median()),
                "sum_t2_mean": float(df_m1["sum_t2"].mean())
            },
            "M2": {
                "c_max_mean": float(df_m2["c_max"].mean()),
                "c_max_median": float(df_m2["c_max"].median()),
                "e_max_mean": float(df_m2["e_max"].mean()),
                "e_max_median": float(df_m2["e_max"].median()),
                "sum_t2_mean": float(df_m2["sum_t2"].mean())
            },
            "M3_0.00": {
                "c_max_mean": float(df_m3_00["c_max"].mean()),
                "e_max_mean": float(df_m3_00["e_max"].mean()),
                "delta_e_vs_M1": float((df_m3_00["e_max"].to_numpy() - df_m1["e_max"].to_numpy()).mean())
            },
            "M3_0.05": {
                "c_max_mean": float(df_m3_05["c_max"].mean()),
                "e_max_mean": float(df_m3_05["e_max"].mean()),
                "delta_e_vs_M1": float((df_m3_05["e_max"].to_numpy() - df_m1["e_max"].to_numpy()).mean())
            },
            "M3_0.10": {
                "c_max_mean": float(df_m3_10["c_max"].mean()),
                "c_max_median": float(df_m3_10["c_max"].median()),
                "e_max_mean": float(df_m3_10["e_max"].mean()),
                "e_max_median": float(df_m3_10["e_max"].median()),
                "delta_e_vs_M1": float((df_m3_10["e_max"].to_numpy() - df_m1["e_max"].to_numpy()).mean())
            },
            "M3_0.20": {
                "c_max_mean": float(df_m3_20["c_max"].mean()),
                "e_max_mean": float(df_m3_20["e_max"].mean()),
                "delta_e_vs_M1": float((df_m3_20["e_max"].to_numpy() - df_m1["e_max"].to_numpy()).mean())
            },
            "M3_inf": {
                "c_max_mean": float(df_m3_inf["c_max"].mean()),
                "e_max_mean": float(df_m3_inf["e_max"].mean()),
                "delta_e_vs_M1": float((df_m3_inf["e_max"].to_numpy() - df_m1["e_max"].to_numpy()).mean())
            }
        }
    }
    
    print("\n" + "=" * 80)
    print("STAGE 4 RESULTS SUMMARY (TRAIN MEANS):")
    print(f"  LB1: median {summary_metrics['lower_bounds']['lb1_median']:.2f} s (p5: {summary_metrics['lower_bounds']['lb1_p5']:.2f}, p95: {summary_metrics['lower_bounds']['lb1_p95']:.2f})")
    print(f"  LB2: median {summary_metrics['lower_bounds']['lb2_median']:.2f} s")
    print(f"  LB1 > LB2 fraction: {lb1_gt_lb2_share:.3f}")
    print(f"  Op 9 binding LB1 fraction: {op9_binding_share:.3f}")
    print(f"  Op 9 isolated on M1 station fraction: {op9_isolated_share:.3f}")
    print(f"  M1 efficiency ratio: median {summary_metrics['lower_bounds']['m1_eff_ratio_median']:.3f}")
    print(f"  M1: C_max = {summary_metrics['method_means']['M1']['c_max_mean']:.2f} s, E_max = {summary_metrics['method_means']['M1']['e_max_mean']:.3f}")
    print(f"  M2: C_max = {summary_metrics['method_means']['M2']['c_max_mean']:.2f} s, E_max = {summary_metrics['method_means']['M2']['e_max_mean']:.3f}")
    print(f"  M3(0.00): C_max = {summary_metrics['method_means']['M3_0.00']['c_max_mean']:.2f} s, E_max = {summary_metrics['method_means']['M3_0.00']['e_max_mean']:.3f} (Delta_E = {summary_metrics['method_means']['M3_0.00']['delta_e_vs_M1']:.3f})")
    print(f"  M3(0.05): C_max = {summary_metrics['method_means']['M3_0.05']['c_max_mean']:.2f} s, E_max = {summary_metrics['method_means']['M3_0.05']['e_max_mean']:.3f} (Delta_E = {summary_metrics['method_means']['M3_0.05']['delta_e_vs_M1']:.3f})")
    print(f"  M3(0.10): C_max = {summary_metrics['method_means']['M3_0.10']['c_max_mean']:.2f} s, E_max = {summary_metrics['method_means']['M3_0.10']['e_max_mean']:.3f} (Delta_E = {summary_metrics['method_means']['M3_0.10']['delta_e_vs_M1']:.3f})")
    print(f"  M3(0.20): C_max = {summary_metrics['method_means']['M3_0.20']['c_max_mean']:.2f} s, E_max = {summary_metrics['method_means']['M3_0.20']['e_max_mean']:.3f} (Delta_E = {summary_metrics['method_means']['M3_0.20']['delta_e_vs_M1']:.3f})")
    print(f"  M3(inf):  C_max = {summary_metrics['method_means']['M3_inf']['c_max_mean']:.2f} s, E_max = {summary_metrics['method_means']['M3_inf']['e_max_mean']:.3f} (Delta_E = {summary_metrics['method_means']['M3_inf']['delta_e_vs_M1']:.3f})")
    print("=" * 80)
    
    # 6. Sensitivity DAG Runs (Seeds 1-5, 99%, 97%, All-217)
    print("\nRunning Sensitivity DAG Evaluations on 1,000 crews (M1 and M3(0.10))...")
    sensitivity_records = []
    
    sens_configs = [
        ("train_seed0_99", s_dag.closure(B0 >= 143)),
        ("train_seed0_97", s_dag.closure(B0 >= 140))
    ]
    for s in range(1, 6):
        trs, _ = s_dag.split(s)
        Bs = s_dag.before_matrix(trs)
        sens_configs.append((f"train_seed{s}_100", s_dag.closure(Bs == len(trs))))
        
    rows_all = {}
    for f in sorted(glob.glob(os.path.join(labels_dir, "IDU*.txt"))):
        rows_all[os.path.basename(f)[:-4]] = [tuple(map(int, l.split())) for l in open(f) if l.strip()]
    Ball = s_dag.before_matrix(sorted(rows_all))
    sens_configs.append(("all217_100", s_dag.closure(Ball == len(rows_all))))
    
    sens_summary = {}
    for dag_label, closure_sens in sens_configs:
        t_sens_start = time.time()
        sens_solver = ExactDPSolver(closure_sens, 6, 6)
        maps_sens, allocs_sens = sens_solver.count_allocations()
        
        c_max_m1_list = []
        e_max_m1_list = []
        c_max_m3_list = []
        e_max_m3_list = []
        
        for cid, c_idx in enumerate(crews_indices):
            t_crew = t_train[list(c_idx), :]
            e_crew = e_train[list(c_idx), :]
            res_s = sens_solver.solve_crew(t_crew, e_crew, eps_sweep=[0.10])
            
            c_max_m1_list.append(res_s['M1']['c_max'])
            e_max_m1_list.append(res_s['M1']['e_max'])
            c_max_m3_list.append(res_s['M3_0.10']['c_max'])
            e_max_m3_list.append(res_s['M3_0.10']['e_max'])
            
            sensitivity_records.append({
                "dag": dag_label,
                "crew_id": cid,
                "M1_c_max": res_s['M1']['c_max'],
                "M1_e_max": res_s['M1']['e_max'],
                "M3_0.10_c_max": res_s['M3_0.10']['c_max'],
                "M3_0.10_e_max": res_s['M3_0.10']['e_max']
            })
            
        sens_elapsed = time.time() - t_sens_start
        sens_summary[dag_label] = {
            "order_ideals": sens_solver.n_ideals,
            "feasible_maps": maps_sens,
            "total_allocations": allocs_sens,
            "m1_c_max_mean": float(np.mean(c_max_m1_list)),
            "m1_e_max_mean": float(np.mean(e_max_m1_list)),
            "m3_c_max_mean": float(np.mean(c_max_m3_list)),
            "m3_e_max_mean": float(np.mean(e_max_m3_list)),
            "delta_e_mean": float(np.mean(np.array(e_max_m3_list) - np.array(e_max_m1_list))),
            "runtime_s": sens_elapsed
        }
        print(f"  {dag_label:18s} (ideals={sens_solver.n_ideals:3d}, maps={maps_sens:9,d}): M1 C_max={np.mean(c_max_m1_list):.2f}s, E_max={np.mean(e_max_m1_list):.3f} | M3(0.10) E_max={np.mean(e_max_m3_list):.3f} (Δ={np.mean(np.array(e_max_m3_list) - np.array(e_max_m1_list)):.3f}) [{sens_elapsed:.1f}s]")
        
    df_sens = pd.DataFrame(sensitivity_records)
    sens_parquet_path = "results/stage4_dp/dp_allocations_sensitivities.parquet"
    df_sens.to_parquet(sens_parquet_path, index=False)
    print(f"Saved sensitivity allocations: {sens_parquet_path}")
    
    summary_metrics["sensitivities"] = sens_summary
    
    # Save overall summary JSON
    summary_json_path = "results/stage4_dp/dp_summary.json"
    with open(summary_json_path, "w") as f:
        json.dump(summary_metrics, f, indent=2)
    print(f"Saved complete DP summary: {summary_json_path}")
    
    total_time = time.time() - t_start
    print(f"\nStage 4 Exact DP finished successfully in {total_time:.1f} s ({total_time / 60:.1f} min).")

if __name__ == "__main__":
    main()
