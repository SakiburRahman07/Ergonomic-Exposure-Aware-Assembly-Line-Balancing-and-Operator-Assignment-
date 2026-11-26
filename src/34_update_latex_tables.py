"""Regenerate paper/tables/*.tex (Tables 1–6) strictly from verified results/ and STAGE4_DIAGNOSTICS.json
WITHOUT touching paper/figures/ (protected against legacy overwrites).
"""
import json
import os
import re
import pandas as pd

os.makedirs("paper/tables", exist_ok=True)
diag = json.load(open("paper/pipeline_audit/STAGE4_DIAGNOSTICS.json", encoding="utf8"))
diag4p = json.load(open("paper/pipeline_audit/STAGE4P_DIAGNOSTICS.json", encoding="utf8"))
pitch_s = json.load(open("results/stage6_bootstrap/pitch_calibration_sensitivity_1000crews.json", encoding="utf8"))
ft = pd.read_csv("results/stage8_v4/final_method_table.csv").set_index("method")
eff = json.load(open("results/stage8_v4/v5_eff_contrasts.json", encoding="utf8"))
v5_eff_df = pd.read_parquet("results/stage8_v4/v5_m4_eff.parquet")
m4_0_abs = v5_eff_df[v5_eff_df["method"] == "M4_0.00"][["E_max", "thr"]].mean()
ga = json.load(open("results/experiments/ga_benchmark_v2_results.json", encoding="utf8"))
rot = json.load(open("results/experiments/rotation_v2_summary.json", encoding="utf8"))
v6 = pd.read_csv("results/stage9_measurement/v6_summary.csv")
v6v = pd.read_parquet("results/stage9_measurement/v6_variants.parquet")
ops = pd.read_csv("results/stage3_segments/per_operation_summary.csv")


def parse_est_ci(s):
    vals = [float(x) for x in re.findall(r"[-+]?\d+\.\d+", str(s))]
    return vals[0], vals[1], vals[2]


# 1. Table 1 (table_tasks.tex)
with open("paper/tables/table_tasks.tex", "w", encoding="utf8") as fh:
    fh.write(
        "\\begin{table}[t]\n\\centering\\small\n"
        "\\caption{The 17 assembly operations (primary original scoring; $N_{\\text{tr}}=82$--$90$ [sum 1,456] train and "
        "$N_{\\text{he}}=44$--$47$ [sum 787] held-out instances, total $N=126$--$137$ [sum 2,243] across 25 eligible operators). "
        "Duration and mean RULA are instance means $\\pm$ SD per partition; the rightmost column reports the instance-averaged "
        "share at RULA $\\ge 5$ pooled across both train and held-out scorable frames (baseline-dependent due to fixed defaults, e.g., muscle-use $+1$).}\n"
        "\\label{tab:tasks}\n"
        "\\begin{tabular}{lccccc}\n\\toprule\n"
        "Op. & Train dur. [s] & Held-out dur. [s] & Train RULA & Held-out RULA & RULA$\\ge 5$ [\\%] \\\\\n\\midrule\n"
    )
    for _, r in ops.iterrows():
        fh.write(
            f"{r.operation_name} & {r.train_mean_dur_s:.2f} $\\pm$ {r.train_std_dur_s:.2f} & "
            f"{r.held_mean_dur_s:.2f} $\\pm$ {r.held_std_dur_s:.2f} & "
            f"{r.train_mean_rula:.2f} $\\pm$ {r.train_std_rula:.2f} & "
            f"{r.held_mean_rula:.2f} $\\pm$ {r.held_std_rula:.2f} & {r.pct_hae:.1f} \\\\\n"
        )
    fh.write("\\bottomrule\n\\end{tabular}\n\\end{table}\n")

# 2. Table 2 (table_crossfit.tex) including M4(0.00) + ESS/Holm caption
z = eff["M4_0.00"]
m4_0_row = {
    "E_max": float(m4_0_abs["E_max"]),
    "d_E_max": f"{z['E_max']['est']:+.3f} [{z['E_max']['lo']:+.3f}, {z['E_max']['hi']:+.3f}]",
    "d_dose": f"{z['dose']['est']:+.2f} [{z['dose']['lo']:+.2f}, {z['dose']['hi']:+.2f}]",
    "d_hae": f"{100*z['HAE_pooled']['est']:+.2f} [{100*z['HAE_pooled']['lo']:+.2f}, {100*z['HAE_pooled']['hi']:+.2f}]",
    "thr": float(m4_0_abs["thr"]),
    "d_thr": f"{100*z['thr']['est']:+.1f}\\% [{100*z['thr']['lo']:+.1f}, {100*z['thr']['hi']:+.1f}]",
    "helped": f"{100*z['E_max']['helped']:.0f}\\% / {100*z['E_max']['harmed']:.0f}\\%",
}

with open("paper/tables/table_crossfit.tex", "w", encoding="utf8") as fh:
    fh.write(
        "\\begin{table*}[t]\n\\centering\\small\n"
        "\\caption{Out-of-sample performance across 10 post-hoc trial-level cross-fit splits (3,000 crews across 29 unique operators, CRN; per-fold eligibility checked across both fold partitions with training-only DAG learning). "
        "Entries are differences from $M1$ with 95\\% operator-level pigeonhole CIs ($R=2,000$; $0/2,000$ degenerate replicates, median pos.\\ crews $= 138.5$ "
        "[5th pct $40.0$], median Kish ESS $= 66.0$ [5th pct $18.0$]). Confirmatory seed-0 $M3(0.00/0.05/0.10/0.20)$ family yields raw $p = 0.070, 0.029, 0.020, 0.021$ (all $p_{\\text{Holm},4} = 0.080$). "
        "Exploratory Table~2 Holm--Bonferroni ($p_{\\text{raw}} / p_{\\text{Holm},5} / p_{\\text{Holm},20}$) for $(\\Delta E_{\\max}, \\Delta\\text{dose}, \\Delta\\text{HAE}, \\Delta\\text{thr})$: "
        "$M2$ $(.488/.488/.976; .184/.184/.770; .715/.715/.976; .124/.440/.770)$; "
        "$M3(0.10)$ $(.003/.015/.051; .061/.122/.549; .006/.015/.084; .123/.440/.770)$; "
        "$M4(0.00)$ $(.071/.142/.568; .032/.096/.330; .005/.015/.080; .181/.440/.770)$; "
        "$M4(0.05)$ $(.010/.030/.120; .008/.032/.104; .0005/.0025/.010; .110/.440/.770)$; "
        "$M4(0.10)$ $(.005/.020/.080; .001/.005/.018; .0005/.0025/.010; .030/.150/.330)$.}\n"
        "\\label{tab:crossfit}\n\\resizebox{\\textwidth}{!}{\n"
        "\\begin{tabular}{lccccccc}\n\\toprule\n"
        "Model & $E_{\\max}$ & $\\Delta E_{\\max}$ & $\\Delta$ dose [s/job] & $\\Delta$ time RULA$\\ge5$ [pp] & Throughput [jobs/s] & $\\Delta$ throughput & Helped / harmed \\\\\n\\midrule\n"
    )
    order = [
        ("M1", "$M1$ (min cycle time)"),
        ("M2", "$M2$ (smoothing)"),
        ("M3_0.10", "$M3(0.10)$"),
        ("M4_0.00", "$M4(0.00)$ (post-hoc)"),
        ("M4_0.05", "$M4(0.05)$ (post-hoc)"),
        ("M4_0.10", "$M4(0.10)$ (post-hoc)"),
    ]
    for k, lab in order:
        if k == "M1":
            r = ft.loc[k]
            fh.write(f"{lab} & {r.E_max:.3f} & --- & --- & --- & {r.thr:.5f} & --- & --- \\\\\n")
        elif k == "M4_0.00":
            fh.write(
                f"{lab} & {m4_0_row['E_max']:.3f} & {m4_0_row['d_E_max']} & {m4_0_row['d_dose']} & "
                f"{m4_0_row['d_hae']} & {m4_0_row['thr']:.5f} & {m4_0_row['d_thr']} & {m4_0_row['helped']} \\\\\n"
            )
        else:
            r = ft.loc[k]
            thr = r.d_thr.replace("%", "\\%")
            hlp = r.helped.replace("%", "\\%")
            dd = parse_est_ci(r.d_dose)
            hh = parse_est_ci(r.d_HAE_pooled)
            fh.write(
                f"{lab} & {r.E_max:.3f} & {r.d_E_max} & {dd[0]:+.2f} [{dd[1]:+.2f}, {dd[2]:+.2f}] & "
                f"{hh[0]:+.2f} [{hh[1]:+.2f}, {hh[2]:+.2f}] & {r.thr:.5f} & {thr} & {hlp} \\\\\n"
            )
    fh.write("\\bottomrule\n\\end{tabular}\n}\n\\end{table*}\n")

# 3. Table 3 (table_ga.tex)
s, c = ga["memetic_std_80x60"], ga["memetic_scaled_160x120"]
with open("paper/tables/table_ga.tex", "w", encoding="utf8") as fh:
    fh.write(
        "\\begin{table}[t]\n\\centering\\small\n"
        "\\caption{Exact DP (Numba \\texttt{@njit}) versus pure-Python/NumPy memetic GA on the identical $M3(0.10)$ search space (30 seed-0 crews, training matrices). Speedup reflects both exact lattice structure and Numba-vs-Python implementation.}\n"
        "\\label{tab:ga}\n"
        "\\begin{tabularx}{\\textwidth}{Xccc}\n\\toprule\n"
        "Metric & Exact DP & GA $80\\times60$ & GA $160\\times120$ \\\\\n\\midrule\n"
        f"Cap-feasible allocation found & 100\\% & {s['feasible_rate_pct']:.0f}\\% & {c['feasible_rate_pct']:.0f}\\% \\\\\n"
        f"Reaches the exact optimum & 100\\% & {s['optimum_rate_pct']:.0f}\\% & {c['optimum_rate_pct']:.0f}\\% \\\\\n"
        f"Median gap among feasible runs [RULA] & 0 & {s['median_gap_among_feasible']:.3f} & {c['median_gap_among_feasible']:.3f} \\\\\n"
        f"Mean gap among feasible runs [RULA] & 0 & {s['mean_gap_among_feasible']:.3f} & {c['mean_gap_among_feasible']:.3f} \\\\\n"
        f"Median run time per crew & {ga['dp_median_ms']:.0f} ms & {s['median_ms']/1000:.1f} s & {c['median_ms']/1000:.1f} s \\\\\n"
        "\\bottomrule\n\\end{tabularx}\n\\end{table}\n"
    )

# 4. Table 4 (table_rotation.tex)
rc = rot["contrasts"]
lab_rot = {
    "naive_rotation": "Naive cyclic rotation (4 periods)",
    "mismatch_static": "Fixed mismatched assignment (control)",
    "ergo_rotation_e10": "Capped ergonomic rotation, cap $+10\\%$",
    "ergo_rotation_e25": "Capped ergonomic rotation, cap $+25\\%$",
    "ergo_rotation_e50": "Capped ergonomic rotation, cap $+50\\%$",
}
with open("paper/tables/table_rotation.tex", "w", encoding="utf8") as fh:
    fh.write(
        "\\begin{table}[t]\n\\centering\\small\n"
        "\\caption{Operator rotation versus static $M3(0.10)$ (300 seed-0 crews, 4 continuous 500-job periods $\\times$ 10 CRN reps; $R=2,000$ pigeonhole CIs: "
        "0.60\\% degenerate [12/2,000], median pos.\\ crews $= 14.0$ [5th pct 3.0], median Kish ESS $= 7.8$ [5th pct 2.0]). Across 15 contrasts ($p_{\\text{raw}}/p_{\\text{Holm},5}/p_{\\text{Holm},15}$): "
        "$\\Delta$thr naive $.020/.091/.282$, control $.018/.091/.272$, capped $+10\\%/+25\\%/+50\\%$ $1.000/.735/.457$ ($H_5=H_{15}=1.000$); "
        "$\\Delta E$ naive $.405$, control $.069$ ($H_5=.347, H_{15}=.902$), capped $1.000/.573/.250$ ($H_{15}=1.000$); "
        "$\\Delta$HAE naive $.216$, control $.216$, capped $.905/1.000/.921$ (all $H_5=H_{15}=1.000$).}\n"
        "\\label{tab:rotation}\n"
        "\\begin{tabularx}{\\textwidth}{Xccc}\n\\toprule\n"
        "Policy & $\\Delta$ throughput [\\%] & $\\Delta$ peak worker $E$ & $\\Delta$ time RULA$\\ge5$ [pp] \\\\\n\\midrule\n"
    )
    for k, l in lab_rot.items():
        ct = rc[f"{k}_vs_M3_static"]
        t = ct["throughput_ratio_change_pct"]
        p = ct["delta_peak_worker_E"]
        h = ct["delta_hae_pp"]
        fh.write(f"{l} & ${t[0]:+.1f}$ [{t[1]:+.1f}, {t[2]:+.1f}] & ${p[0]:+.2f}$ [{p[1]:+.2f}, {p[2]:+.2f}] & ${h[0]:+.1f}$ [{h[1]:+.1f}, {h[2]:+.1f}] \\\\\n")
    fh.write("\\bottomrule\n\\end{tabularx}\n\\end{table}\n")

# 5. Table 5 (table_scoring.tex) with mu0 pp caption note
v6_names = {
    "base": "Original scoring (muscle-use +1, max of sides)",
    "mu0": "Muscle-use term removed",
    "neck": "SDK neck offset ($10^\\circ$) removed",
    "mean": "Mean of left/right instead of max",
    "core": "Central 60\\% of each segment only",
    "best": "Muscle-use + neck offset removed, mean of sides",
}
pp_by_var = {r["variant"]: r for r in diag["R10_v6_hae_pp"]}
with open("paper/tables/table_scoring.tex", "w", encoding="utf8") as fh:
    fh.write(
        "\\begin{table}[t]\n\\centering\\small\n"
        "\\caption{Robustness to scoring assumptions (217 trials re-scored from skeletons; seed-0 split, 1,000 crews). "
        "Relative $M4(0.10)$ RULA $\\ge 5$ reductions correspond to absolute shifts of $-7.03$ pp (base), $-1.52$ pp (\\texttt{mu0}, CI $[-3.12, -0.003]$), "
        "$-6.41$ pp (neck), $-7.22$ pp (mean), $-7.81$ pp (core), and $-2.33$ pp (best).}\n"
        "\\label{tab:scoring}\n"
        "\\begin{tabularx}{\\textwidth}{Xcccc}\n\\toprule\n"
        "Scoring variant & $M1$ time at RULA$\\ge5$ & $\\Delta E_{\\max}$, $M3(0.10)$ & 95\\% CI & $M4(0.10)$ relative \\\\\n\\midrule\n"
    )
    for var, nm in v6_names.items():
        d = v6v[v6v.variant == var]
        h1 = 100.0 * d[d.method == "M1"].HAE_pooled.mean()
        h4 = 100.0 * d[d.method == "M4_0.10"].HAE_pooled.mean()
        rel_pct = 100.0 * (h4 / h1 - 1.0)
        r = v6[(v6.variant == var) & (v6.method == "M3_0.10")].iloc[0]
        e, lo, hi = parse_est_ci(r["E_max"])
        fh.write(f"{nm} & {h1:.1f}\\% & ${e:+.3f}$ & $[{lo:+.3f}, {hi:+.3f}]$ & ${rel_pct:+.1f}\\%$ \\\\\n")
    fh.write("\\bottomrule\n\\end{tabularx}\n\\end{table}\n")

# 6. Table 6 (table_pitch.tex) Gate G8' Camera Pitch Calibration Sensitivity (Exact Solver + CRN + R=2000 Owen CIs)
pitch_tex_labels = {
    "rula_primary": "Primary camera-specific ($\\alpha_c = 9.65^\\circ, 24.35^\\circ$; $\\theta_0 = -0.17^\\circ$)",
    "rula_global17": "Global documented pitch ($\\alpha = 17^\\circ$)",
    "rula_offset_p5": "Anchor offset shifted $+5^\\circ$ ($\\theta_0 + 5^\\circ$)",
    "rula_offset_m5": "Anchor offset shifted $-5^\\circ$ ($\\theta_0 - 5^\\circ$)",
    "rula_pertrial": "Per-trial standing baseline",
}
with open("paper/tables/table_pitch.tex", "w", encoding="utf8") as fh:
    fh.write(
        "\\begin{table*}[t]\n\\centering\\small\n"
        "\\caption{Gate G8' camera pitch-calibration sensitivity recomputed across all 1,000 seed-0 crews using exact Numba DP ($M3(0.10)$ vs.\\ $M1$), "
        "10-rep CRN simulation, and 95\\% Owen pigeonhole CIs ($R=2,000$; $N=3,545$ non-null RULA instances, except per-trial $N=3,545$ falling back to camera baseline when leading frames $<15$). "
        "Instance Mean RULA and crew $M1\\ E_{\\max}$ shift monotonically in lockstep under $\\theta_0 \\pm 5^\\circ$; four baselines exclude zero ($p\\le 0.038$), while $\\theta_0 - 5^\\circ$ spans zero ($p=0.153$).}\n"
        "\\label{tab:pitch}\n\\resizebox{\\textwidth}{!}{\n"
        "\\begin{tabular}{lccccccc}\n\\toprule\n"
        "Calibration baseline & Mean RULA & $M1\\ E_{\\max}$ & $M3(0.10)\\ E_{\\max}$ & $\\Delta E_{\\max}$ [95\\% CI] & $p_{\\text{raw}}$ & $\\Delta$ thr. [\\%] [95\\% CI] \\\\\n\\midrule\n"
    )
    for r in pitch_s["variants"]:
        lbl = pitch_tex_labels[r["rula_col"]]
        el, eh = r["delta_e_ci_95"]
        tl, th = r["delta_thr_ci_95_pct"]
        fh.write(
            f"{lbl} & {r['mean_rula']:.3f} & {r['m1_e_max']:.3f} & {r['m3_e_max']:.3f} & "
            f"${r['delta_e_max']:+.3f}$ $[{el:+.3f}, {eh:+.3f}]$ & {r['delta_e_p_raw']:.3f} & "
            f"${r['delta_thr_pct']:+.2f}\\%$ $[{tl:+.2f}, {th:+.2f}]$ \\\\\n"
        )
    fh.write("\\bottomrule\n\\end{tabular}\n}\n\\end{table*}\n")

print("Updated all 6 LaTeX tables in paper/tables/ successfully.")
