"""Stage 6: Primary and Secondary Paired Inference with Owen (2007) Pigeonhole Bootstrap.
Implements PROPOSAL_AMENDED_v3.md §7-§8:
- Computes paired differences across 1,000 crews:
  - M3(0.10) - M1 (primary)
  - M3(eps) - M1 for eps in {0.00, 0.05, 0.10, 0.20} (Pareto sweep)
  - M2 - M1 and M3(0.10) - M2 (workload smoothing contrast)
- Evaluates Owen (2007) Pigeonhole Bootstrap (B=2,000) with full diagnostics:
  - Percentile 95% CI, SE, degeneracy count/rate, pos crews (min, p5, median), ESS (min, p5, median).
- Contrast with naive crew bootstrap.
- Supplementary operator-level Wilcoxon signed-rank test.
- Outputs results/stage6_bootstrap/primary_results_ci.json and paired_differences.parquet.
"""
import json
import os
import sys
import time
import numpy as np
import pandas as pd
from scipy import stats

def run_pigeonhole_bootstrap(crews_indices, diff_values, n_ops=25, B=2000, seed=2026):
    """
    Run Owen (2007) operator-level pigeonhole bootstrap on 1D array of crew differences.
    crews_indices: (K, 6) int array of operator indices (0..n_ops-1)
    diff_values: (K,) float array of paired differences
    """
    rng = np.random.default_rng(seed)
    K = len(diff_values)
    
    # 1. Draw B x n_ops multinomial operator multiplicities
    M = rng.multinomial(n_ops, np.ones(n_ops) / n_ops, size=B).astype(np.int16)
    
    # 2. Compute weights W: (B, K)
    # W[b, c] = prod_{o in c} M[b, o]
    W = M[:, crews_indices].prod(axis=2).astype(np.float64)
    
    den = W.sum(axis=1) # (B,)
    bad = (den == 0)
    n_degenerate = int(np.sum(bad))
    
    # 3. Weighted mean per replicate
    stat = np.where(bad, np.nan, (W @ diff_values) / np.where(bad, 1.0, den))
    
    # 4. Diagnostics: positively weighted crews & ESS
    pos_crews = (W > 0).sum(axis=1)
    w_sq_sum = (W ** 2).sum(axis=1)
    ess = np.where(bad, 0.0, (den ** 2) / np.where(bad, 1.0, w_sq_sum))
    
    valid_stat = stat[~bad]
    
    ci_low, ci_high = np.percentile(valid_stat, [2.5, 97.5])
    boot_se = float(np.std(valid_stat, ddof=1))
    point_est = float(np.mean(diff_values))
    
    # Naive crew bootstrap for contrast
    naive_idx = rng.integers(0, K, size=(B, K))
    naive_means = diff_values[naive_idx].mean(axis=1)
    naive_ci_low, naive_ci_high = np.percentile(naive_means, [2.5, 97.5])
    naive_se = float(np.std(naive_means, ddof=1))
    
    return {
        "point_estimate": point_est,
        "ci_95": [float(ci_low), float(ci_high)],
        "ci_width": float(ci_high - ci_low),
        "se": boot_se,
        "pigeonhole_diagnostics": {
            "B": B,
            "n_degenerate": n_degenerate,
            "degenerate_rate": float(n_degenerate / B),
            "pos_crews_min": int(np.min(pos_crews)),
            "pos_crews_p5": float(np.percentile(pos_crews, 5)),
            "pos_crews_median": float(np.median(pos_crews)),
            "pos_crews_p95": float(np.percentile(pos_crews, 95)),
            "pos_crews_max": int(np.max(pos_crews)),
            "ess_min": float(np.min(ess)),
            "ess_p5": float(np.percentile(ess, 5)),
            "ess_median": float(np.median(ess)),
            "ess_p95": float(np.percentile(ess, 95)),
            "ess_max": float(np.max(ess))
        },
        "naive_contrast": {
            "naive_ci_95": [float(naive_ci_low), float(naive_ci_high)],
            "naive_ci_width": float(naive_ci_high - naive_ci_low),
            "naive_se": naive_se,
            "width_ratio_pigeonhole_to_naive": float((ci_high - ci_low) / max(1e-9, naive_ci_high - naive_ci_low))
        }
    }

def main():
    print("=" * 80)
    print("STAGE 6: PRIMARY & SECONDARY PAIRED INFERENCE (PIGEONHOLE BOOTSTRAP)")
    print("=" * 80)
    
    t0 = time.time()
    
    # 1. Load SimPy summary data
    simpy_path = "results/stage5_simpy/simpy_1000crews_summary.parquet"
    if not os.path.exists(simpy_path):
        raise FileNotFoundError(f"Missing {simpy_path}")
    df_simpy = pd.read_parquet(simpy_path)
    print(f"Loaded SimPy summary: {df_simpy.shape[0]} rows across {df_simpy['method'].nunique()} methods.")
    
    # 2. Load crew definitions
    crew_def_path = "results/stage4_dp/crew_definitions.json"
    with open(crew_def_path) as f:
        crews_meta = json.load(f)
    print(f"Loaded {len(crews_meta)} crew definitions.")
    crews_indices = np.array([c["crew_indices"] for c in crews_meta], dtype=np.int32)
    K = len(crews_indices)
    n_ops = 25
    
    # Pivot dataframe by crew_id with method as columns
    methods = ["M1", "M2", "M3_0.00", "M3_0.05", "M3_0.10", "M3_0.20"]
    df_piv = df_simpy.pivot(index="crew_id", columns="method")
    
    # Extract paired difference arrays
    paired_data = {"crew_id": np.arange(K)}
    
    # Metrics to analyze
    metrics = [
        ("heldout_E_max", "Delta_E_max", "RULA points"),
        ("throughput", "Delta_throughput_abs", "jobs/s"),
        ("mean_wip", "Delta_wip", "units"),
        ("mean_flow_time", "Delta_flow_time", "s"),
        ("heldout_HAE", "Delta_HAE", "fraction"),
        ("AL1", "Delta_AL1", "fraction"),
        ("AL2", "Delta_AL2", "fraction"),
        ("AL3", "Delta_AL3", "fraction"),
        ("AL4", "Delta_AL4", "fraction"),
    ]
    
    # Comparisons
    comparisons = [
        ("M3_0.10", "M1", "M3_0.10_minus_M1_PRIMARY"),
        ("M3_0.00", "M1", "M3_0.00_minus_M1"),
        ("M3_0.05", "M1", "M3_0.05_minus_M1"),
        ("M3_0.20", "M1", "M3_0.20_minus_M1"),
        ("M2", "M1", "M2_minus_M1"),
        ("M3_0.10", "M2", "M3_0.10_minus_M2"),
    ]
    
    results_tree = {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "methodology": "Owen (2007) Operator-Level Pigeonhole Bootstrap",
        "B": 2000,
        "n_crews": K,
        "n_eligible_operators": n_ops,
        "comparisons": {}
    }
    
    print("\nRunning Pigeonhole Bootstrap (B=2,000) across paired comparisons...")
    print("-" * 80)
    
    for m_test, m_base, comp_name in comparisons:
        results_tree["comparisons"][comp_name] = {
            "test_method": m_test,
            "baseline_method": m_base,
            "metrics": {}
        }
        print(f"\n>>> Comparison: {comp_name} ({m_test} vs {m_base})")
        
        # Relative throughput (%)
        x_base = df_piv["throughput"][m_base].values
        x_test = df_piv["throughput"][m_test].values
        rel_diff_x = (x_test - x_base) / x_base * 100.0
        paired_data[f"{comp_name}_Delta_throughput_rel_pct"] = rel_diff_x
        
        ci_res_rel_x = run_pigeonhole_bootstrap(crews_indices, rel_diff_x, n_ops=n_ops, B=2000, seed=2026 + 1)
        results_tree["comparisons"][comp_name]["metrics"]["Delta_throughput_rel_pct"] = ci_res_rel_x
        print(f"  Delta Throughput (%): {ci_res_rel_x['point_estimate']:.2f}% "
              f"[95% CI: {ci_res_rel_x['ci_95'][0]:.2f}%, {ci_res_rel_x['ci_95'][1]:.2f}%] "
              f"(Naive: [{ci_res_rel_x['naive_contrast']['naive_ci_95'][0]:.2f}%, {ci_res_rel_x['naive_contrast']['naive_ci_95'][1]:.2f}%], "
              f"ratio: {ci_res_rel_x['naive_contrast']['width_ratio_pigeonhole_to_naive']:.2f}x)")
        
        for col_name, metric_alias, unit in metrics:
            val_base = df_piv[col_name][m_base].values
            val_test = df_piv[col_name][m_test].values
            diff_val = val_test - val_base
            
            paired_data[f"{comp_name}_{metric_alias}"] = diff_val
            
            ci_res = run_pigeonhole_bootstrap(crews_indices, diff_val, n_ops=n_ops, B=2000, seed=2026 + len(results_tree["comparisons"]))
            results_tree["comparisons"][comp_name]["metrics"][metric_alias] = ci_res
            
            if metric_alias in ["Delta_E_max", "Delta_throughput_abs", "Delta_wip", "Delta_HAE"]:
                scale = 100.0 if "HAE" in metric_alias else 1.0
                fmt = ".3f" if "E_max" in metric_alias or "abs" in metric_alias else ".2f"
                print(f"  {metric_alias}: {ci_res['point_estimate']*scale:{fmt}} "
                      f"[95% CI: {ci_res['ci_95'][0]*scale:{fmt}}, {ci_res['ci_95'][1]*scale:{fmt}}] {unit} "
                      f"(Naive: [{ci_res['naive_contrast']['naive_ci_95'][0]*scale:{fmt}}, {ci_res['naive_contrast']['naive_ci_95'][1]*scale:{fmt}}], "
                      f"ratio: {ci_res['naive_contrast']['width_ratio_pigeonhole_to_naive']:.2f}x)")
                      
    # 3. Supplementary Operator-Level Wilcoxon Signed-Rank Test
    print("\n" + "-" * 80)
    print("SUPPLEMENTARY OPERATOR-LEVEL INFERENCE (WILCOXON SIGNED-RANK TEST)")
    print("-" * 80)
    
    # Calculate operator mean exposure under M1 vs M3(0.10)
    # For each operator, average over all crews they belong to
    op_means_m1 = np.zeros(n_ops)
    op_means_m3 = np.zeros(n_ops)
    op_crew_counts = np.zeros(n_ops, dtype=np.int32)
    
    e_m1 = df_piv["heldout_E_max"]["M1"].values
    e_m3 = df_piv["heldout_E_max"]["M3_0.10"].values
    
    for op_i in range(n_ops):
        mask = (crews_indices == op_i).any(axis=1)
        op_crew_counts[op_i] = int(mask.sum())
        op_means_m1[op_i] = np.mean(e_m1[mask])
        op_means_m3[op_i] = np.mean(e_m3[mask])
        
    diff_op = op_means_m3 - op_means_m1
    w_stat, w_pval = stats.wilcoxon(op_means_m3, op_means_m1, alternative="two-sided")
    t_stat, t_pval = stats.ttest_rel(op_means_m3, op_means_m1)
    
    supp_wilcoxon = {
        "description": "Supplementary paired operator-level mean test (averaged over crews containing operator)",
        "n_operators": n_ops,
        "mean_crews_per_operator": float(np.mean(op_crew_counts)),
        "operator_diff_mean": float(np.mean(diff_op)),
        "operator_diff_std": float(np.std(diff_op, ddof=1)),
        "wilcoxon_stat": float(w_stat),
        "wilcoxon_pvalue": float(w_pval),
        "paired_t_stat": float(t_stat),
        "paired_t_pvalue": float(t_pval),
        "operator_differences": [float(x) for x in diff_op]
    }
    results_tree["supplementary_operator_wilcoxon"] = supp_wilcoxon
    
    print(f"Operators: {n_ops}, Mean crews/op: {np.mean(op_crew_counts):.1f}")
    print(f"Mean operator exposure reduction (M3(0.10) - M1): {np.mean(diff_op):.3f} RULA units (std: {np.std(diff_op, ddof=1):.3f})")
    print(f"Wilcoxon signed-rank test: W = {w_stat:.1f}, p = {w_pval:.2e}")
    print(f"Paired t-test: t = {t_stat:.2f}, p = {t_pval:.2e}")
    
    # 4. Save results
    os.makedirs("results/stage6_bootstrap", exist_ok=True)
    out_json = "results/stage6_bootstrap/primary_results_ci.json"
    with open(out_json, "w") as f:
        json.dump(results_tree, f, indent=2)
        
    df_paired = pd.DataFrame(paired_data)
    out_parquet = "results/stage6_bootstrap/paired_differences.parquet"
    df_paired.to_parquet(out_parquet, index=False)
    
    print("\n" + "=" * 80)
    print(f"STAGE 6 INFERENCE COMPLETED IN {time.time() - t0:.1f} s")
    print(f"Artifacts saved:")
    print(f"  - {out_json}")
    print(f"  - {out_parquet}")
    print("=" * 80)

if __name__ == "__main__":
    main()
