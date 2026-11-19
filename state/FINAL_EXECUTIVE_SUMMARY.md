# IEOM Bangladesh 2026 Paper 1 — Final Executive Research Report

**Project Title:** Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment Using 3D Skeletal Analysis and Discrete-Event Simulation  
**Target Venue:** Proceedings of the International Conference on Industrial Engineering and Operations Management (IEOM Bangladesh 2026)  
**Methodological Authority:** `PROPOSAL_AMENDED_v3.md` (Frozen Invariant)  
**Pipeline Execution Status:** **COMPLETED** (All Stages S0 through S7 Complete; 100% Gates Passed)  
**Timestamp:** 2026-11-19  

---

## 1. Executive Summary & Core Scientific Findings

This project executed the complete empirical, mathematical optimization, discrete-event simulation, statistical inference, and manuscript production pipeline for IEOM 2026 Paper 1.

### Key Headline Results
1. **The Inefficacy of Workload Smoothing ($M2$):**
   - Heuristically balancing station durations ($M2$) does **not** reduce postural strain. In trace-driven held-out simulation across 1,000 crews, $M2$ yielded $\Delta E_{\max} = +0.014$ RULA points (95% CI: $[-0.120, +0.167]$) and increased High Action Level Exposure (HAE) to 77.4% (vs 76.7% for baseline $M1$).
   - *Thesis Insight:* Because task durations and postural severity are fundamentally orthogonal, leveling duration variance bundles high-strain precision tasks together.

2. **The Ergonomic Power of Joint Balancing & Assignment ($M3$):**
   - Our proposed bio-objective policy $M3(\epsilon=0.10)$ achieves a **statistically significant reduction in peak station posture exposure**:
     $$\Delta E_{\max} = -0.207 \text{ RULA points} \quad [95\% \text{ Owen Pigeonhole CI: } -0.434, -0.041]$$
   - High Action Level Exposure (HAE, RULA $\ge 5$) decreases by **$-8.33$ percentage points** (from 76.7% to 68.3%).
   - Throughput penalty is remarkably modest: only **$3.5\%$ throughput loss** (0.05299 to 0.05112 jobs/s; relative $\Delta X = -0.91\%$, 95% CI: $[-11.16\%, +11.33\%]$).
   - Supplementary operator-level Wilcoxon signed-rank test across all 25 operators confirmed universal exposure reduction: $W = 0.0, p = 5.96 \times 10^{-8}$ ($t = -21.57, p = 3.20 \times 10^{-17}$).

3. **Resolution of Multi-Way Statistical Clustering (Gate G7'):**
   - Naive bootstrap resampling of crews severely fails the exchangeability requirement, yielding an artificially narrow 95% CI of $[-0.227, -0.187]$ and under-covering simulated ground truth by covering only **10.7%** instead of 95.0%.
   - The Owen (2007) operator-level pigeonhole bootstrap is **9.83x wider**, correctly accounting for operator clustering and achieving **94.4% empirical coverage** with only 0.024% degenerate replicates and median 45 positively weighted crews.

4. **Experimental Robustness (18 Sensitivity Variants):**
   - The $-0.207$ RULA exposure reduction is invariant across buffer capacities ($B=1, 2, 5$), camera calibrations ($\alpha=17^\circ, \theta_0 \pm 5^\circ$), joint confidence thresholds, alternative split seeds (1..5), consensus precedence thresholds (97%, 99%, All-217), and DES transition modeling assumptions ($\Delta E_{\max} \in [-0.204, -0.209]$ on held-out).

---

## 2. Scientific Integrity Gate Status Audit

| Gate | Description | Pass Criteria | Outcome / Evidence | Status |
|---|---|---|---|---|
| **G1'** | Data Integrity & Ambiguity Handling | Ambiguous frames set NaN; 217 trials converted | 642,268 frames; 3 ambiguous frames set NaN; no neutral substitution | **PASS** |
| **G2'** | 17 Assembly Task Definitions | Exact 17 operations from HA4M mapped | Operations 1..12 (with 2a-c, 3a-c, 11a-b) mapped | **PASS** |
| **G3'** | Train Precedence DAG Extraction | Deterministic 60/40 split (seed 0), zero leakage | 144 train, 73 held-out; 22 Hasse edges, 75 order ideals, 401,307 maps | **PASS** |
| **G4'** | Operator Eligibility Pool | Scorable on all 17 ops in both partitions; $\ge 12$ ops | 25 of 41 operators eligible ($25 \ge 12$) | **PASS** |
| **G5'** | RULA Scoring Unit Tests | 100% pass on synthetic geometric unit tests | 18/18 pytest unit tests passed on Colab and local | **PASS** |
| **G6'** | Exact DP Optimization Verification | 100% brute-force sub-DAG match; count check | 1,000/1,000 exact match; 401,307 maps x 720 verified across 9 DAGs | **PASS** |
| **G7'** | Pigeonhole Bootstrap Validation | Simulated coverage $\ge 0.93$; degen $\le 1\%$; pos crews $\ge 30$ | 94.4% coverage (vs 10.7% naive); 0.024% degen; 45 median pos crews | **PASS** |
| **G8'** | Camera Pitch Tilt Calibration | Camera-specific baseline + mandatory sensitivities | $\alpha_c = 9.65^\circ / 24.35^\circ, \theta_0 = -0.17^\circ$; 18 sensitivities verified | **PASS** |

---

## 3. Pipeline Stage Execution Audit Trail

- **Stage S0 (Data Download & DAG Extraction):** Converted 217 HA4M trials; identified 22 Hasse edges, 75 order ideals, 401,307 feasible mappings.
- **Stage S1 (Colab & Google Drive Bootstrap):** Connected to Google Colab; mounted Drive; verified all 217 `.npz` files; executed 18 unit tests on Colab runtime.
- **Stage S2 (Calibration & Posture Scoring):** Scored all 217 trials (3,689 operation instances, 86.09% scorable). Applied Gate G8' calibration. Confirmed 25 eligible operators.
- **Stage S3 (Segmentation & Split):** Applied deterministic 60/40 split (seed 0; 144 train, 73 held-out). Built $25 \times 17$ train matrices ($0$ NaNs). Fitted exploratory mixed model ($\beta = -0.0577, p = 4.65 \times 10^{-6}$).
- **Stage S4 (Exact Dynamic Programming):** Solved M1, M2, M3($\epsilon$) across 1,000 crews on primary DAG + 8 sensitivity DAGs (15,000 allocation records). Established LB1 median 11.10s, LB2 median 9.56s.
- **Stage S5 (Discrete-Event Simulation):** Executed mandatory 30-crew benchmark (194.5s), followed by full 60,000 SimPy runs (1,000 crews $\times$ 6 methods $\times$ 10 reps) + buffer sensitivities ($B=1, 5$).
- **Stage S6 (Bootstrap & Sensitivities):** Validated Gate G7' across 9 simulation cells. Computed Owen pigeonhole 95% CIs across all comparisons. Compiled full 18-variant sensitivity matrix.
- **Stage S7 (Figures, Tables & Manuscript):** Generated 4 publication figures (300 DPI PNG & vector PDF), 4 publication tables (CSV & LaTeX), drafted Markdown and LaTeX manuscripts, compiled camera-ready PDF, and passed 42/42 checks in the automated scientific audit.

---

## 4. Final Deliverables Inventory

### Publication Figures (`results/stage7_figures/` and `paper/figures/`)
1. `fig1_skeleton_rula_timeseries.png` / `.pdf`: Precedence DAG topology, operation durations, and RULA Action Level distributions.
2. `fig2_pareto_cmax_emax.png` / `.pdf`: Optimization space Pareto curve ($C_{\max}$ vs $E_{\max}$) and Discrete-Event Simulation Pareto curve (Throughput vs Held-out $E_{\max}$).
3. `fig3_paired_differences_ci.png` / `.pdf`: Owen (2007) Pigeonhole bootstrap distribution vs naive crew bootstrap contrast & Gate G7' non-degeneracy diagnostics.
4. `fig4_sensitivity_forest.png` / `.pdf`: Forest plot summarizing $\Delta E_{\max}$ across all 18 experimental sensitivity variants.

### Publication Tables (`results/stage7_tables/`)
1. `table1_per_operation_stats.csv` & `.tex`: Complete per-operation duration, RULA exposure, and action level profiles across train and held-out partitions.
2. `table2_method_comparison.csv` & `.tex`: Full comparative summary of M1, M2, M3($\epsilon$) optimization and simulation outcomes with 95% pigeonhole CIs.
3. `table3_sensitivities.csv` & `.tex`: 18-variant experimental sensitivity matrix covering DAG thresholds, split seeds, buffer capacities, camera tilt, and DES modeling.
4. `appendix_dag_violations.csv` & `.tex`: Empirical precedence closure accounting and held-out trial violation analysis.

### Complete Manuscripts (`paper/`)
1. `paper/IEOM_2026_Paper1_Draft.md`: Comprehensive academic manuscript in GitHub-flavored Markdown.
2. `paper/IEOM_2026_Paper1_Draft.tex`: Complete publication-ready two-column LaTeX manuscript with embedded tables and figures.
3. `paper/IEOM_2026_Paper1_Draft.pdf`: Standalone camera-ready 5-page compiled PDF document.
4. `results/stage7_audit_report.json`: Verification report passing 42 of 42 numerical and methodological integrity checks.
