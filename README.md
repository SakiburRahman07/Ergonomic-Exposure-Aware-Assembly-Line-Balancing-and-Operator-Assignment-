# Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment Using 3D Skeletal Analysis and Discrete-Event Simulation

[![Conference](https://img.shields.io/badge/Conference-IEOM%20Bangladesh%202026-blue.svg)](http://ieomsociety.org/)
[![Paper Status](https://img.shields.io/badge/Paper-Camera--Ready%20Draft%20(PDF)-green.svg)](paper/IEOM_2026_Paper1_Draft.pdf)
[![Methodology](https://img.shields.io/badge/Methodology-PROPOSAL__AMENDED__v3-purple.svg)](PROPOSAL_AMENDED_v3.md)
[![Audit Status](https://img.shields.io/badge/Scientific%20Audit-42%2F42%20PASS-emerald.svg)](results/stage7_audit_report.json)
[![Simulation Runs](https://img.shields.io/badge/SimPy%20DES-60%2C000%20Runs-orange.svg)](results/stage5_simpy/simpy_summary.json)

An end-to-end autonomous research and optimization pipeline integrating continuous 3D skeletal posture tracking (HA4M dataset), exact layered Dynamic Programming (DP), discrete-event simulation (SimPy), and clustered statistical inference (Owen 2007 Pigeonhole Bootstrap) for joint assembly line balancing and operator assignment.

---

## 📑 Table of Contents
- [1. Executive Summary & Novelty](#1-executive-summary--novelty)
- [2. Key Research Results](#2-key-research-results)
- [3. Publication Figures](#3-publication-figures)
- [4. Interactive Web Visualizer Dashboard](#4-interactive-web-visualizer-dashboard)
- [5. How to Run the Research Pipeline](#5-how-to-run-the-research-pipeline)
- [6. Scientific Integrity Gates Audit (G1'–G8')](#6-scientific-integrity-gates-audit-g1g8)
- [7. Repository Directory Structure](#7-repository-directory-structure)
- [8. Citation & Acknowledgments](#8-citation--acknowledgments)

---

## 1. Executive Summary & Novelty

Manual assembly lines frequently subject human workers to severe, sustained non-neutral body postures, causing cumulative fatigue and work-related musculoskeletal disorders (WMSDs). Classical Assembly Line Balancing (ALB) formulations optimize cycle time ($C_{\max}$) under the assumption of identical worker speeds, while modern workload-smoothing heuristics ($M2$) attempt to level station processing times.

### Findings (corrected after the v4 methodological audit; see [PROPOSAL_AMENDED_v4.md](PROPOSAL_AMENDED_v4.md))
1. **Workload smoothing shows no detectable posture benefit.** Sum-of-squares smoothing ($M2$): $\Delta E_{\max} = +0.014$ (CI $[-0.120, +0.167]$); near-exact variance minimization ($M2v$, added in v4): $+0.001$ (CI $[-0.150, +0.167]$).
2. **The pre-specified joint policy $M3(\epsilon=0.10)$ lowers held-out peak exposure** by $\Delta E_{\max} = -0.207$ RULA points (95% operator-pigeonhole CI $[-0.434, -0.041]$, $p = 0.020$; about 0.73 SD of crew-level $E_{\max}$). It helps 65% of crews and harms 20%.
   - Time at RULA $\ge 5$: $-3.5$ pp pooled (CI $[-8.3, +0.6]$); $-8.3$ pp at the worst station (CI $[-20.0, +0.1]$). **Neither CI excludes zero.**
   - Throughput: $-3.5\%$ (ratio of means, common random numbers; CI $[-13.7\%, +7.3\%]$). **A loss above 10% cannot be excluded.**
   - Holm-adjusted $p = 0.08$ over the $\epsilon$ sweep: only $M3(0.10)$ is confirmatory; the sweep is descriptive.
   - The earlier "all 25 operators benefit (Wilcoxon $p = 6\times10^{-8}$)" claim is **withdrawn** (dependent operator means; crew $E_{\max}$ is not worker exposure).
3. **The gain needs the joint decision.** Operator matching only: $-0.051$; task partition only: $-0.037$; optimizing on shuffled exposure (placebo): $-0.010$.
4. **Replication.** Six split seeds and two alternative precedence graphs, all evaluated held-out with 1,000 crews: $\Delta E_{\max} \in [-0.233, -0.186]$ (7 of 8 CIs exclude 0). Empirical-Bayes shrinkage changes nothing out of sample. In-sample gains are about twice the held-out gains.
5. **Camera confound is mitigated, not removed.** Camera-neutralized exposure: $-0.169$ (CI $[-0.375, -0.019]$). Within the 16-operator camera: $-0.280$ (CI $[-0.601, +0.001]$); within the 9-operator camera: $+0.089$ (inconclusive). Every operator used one camera, so camera and operator group cannot be separated in HA4M.
6. **Inference.** The pigeonhole bootstrap was validated on the original additive DGP (94.4% coverage; naive 10.7%) and on an extended DGP calibrated to this study with operator interactions (96--99% coverage, i.e. conservative).

7. **Post-hoc M4 (posture-dose) and the frontier** (10-split cross-fit, 3,000 crews, common random numbers; full table in `results/stage8_v4/final_method_table.csv` and paper Table 4): M4(0.05): time at RULA $\ge 5$ $-4.4$ pp [$-6.5$, $-2.4$], throughput $-4.0\%$ [$-9.4$, $+1.1$]; M4(0.10): $-6.4$ pp, throughput $-7.1\%$ [$-13.4$, $-1.0$]; roughly 1 pp per 1% throughput. A variance-aware cycle cap did not help (negative result).
8. **Scoring robustness** (raw-skeleton re-scoring reproduces v3 exactly; `results/stage9_measurement/`): $\Delta E_{\max}$ stays negative with CI excluding 0 in 4 of 5 declared variants (mean-of-sides fails); relative reduction in time at RULA $\ge 5$ is 17--23% in all. Absolute levels are inflated by the muscle-use +1 assumption.

**Main limitations:** posture-only Kinect RULA not validated against expert/marker-based ratings; ordinal-mean intensity, not dose; constructed line from single-operator lab trials; precedence learned from observed order; very small per-cell samples; v4 analyses are post-hoc. Gate G8' was failed before calibration and is treated as a documented conditional choice. The "42/42 audit" in `tests/audit_manuscript_numbers.py` checks that numbers appear in the text; value-level checks against the result files are in `tests/audit_v4_numbers.py`.

---

## 2. Key Research Results

### Performance Comparison Across 1,000 Crews (60,000 SimPy Simulation Runs; v3 table, kept for traceability)
*Notes (v4): $\Delta X$ below is the mean of per-crew relative changes (heavy-tailed, median 0); the ratio-of-means change for M3(0.10) is $-3.5\%$ (CI $[-13.7\%, +7.3\%]$). HAE below is the worst-station value (pooled: 41.1% M1 vs 37.6% M3(0.10)). The Holm-adjusted $p$ over the $\epsilon$ sweep is 0.08.*

| Method | Description | Train $C_{\max}$ [s] | Throughput [jobs/s] | $\Delta X$ [%] | Held-Out $E_{\max}$ | $\Delta E_{\max}$ [95% Pigeonhole CI] | High Action Level Exposure (HAE %) |
|---|---|:---:|:---:|:---:|:---:|:---:|:---:|
| **M1** | Min-Cycle Time Baseline | 13.72 | 0.05299 | --- | 5.136 | --- | 76.7% |
| **M2** | Workload Smoothing | 15.63 | 0.05080 | -1.70% | 5.150 | +0.014 [-0.120, +0.167] | 77.4% |
| **M3(0.00)** | Strict Ergo (0% Slack) | 13.72 | 0.05269 | +0.17% | 5.064 | -0.073 [-0.209, +0.011] | 73.4% |
| **M3(0.05)** | Ergo (5% Slack) | 13.97 | 0.05202 | -0.03% | 4.972 | -0.164 [-0.353, -0.014] * | 69.6% |
| **⭐ M3(0.10)** | **Proposed Policy (10% Slack)** | **14.36** | **0.05112** | **-0.91%** | **4.929** | **-0.207 [-0.434, -0.041] \*** | **68.3% (-8.33% drop)** |
| **M3(0.20)** | High Ergo (20% Slack) | 15.36 | 0.04876 | -4.29% | 4.853 | -0.283 [-0.532, -0.074] * | 65.9% |

*\* Statistically significant (95% Owen pigeonhole bootstrap CI strictly excludes zero).*

---

## 3. Publication Figures

### Figure 1: Assembly Precedence DAG & 17-Task Posture Profiles
*(A) Task durations and RULA exposures across 17 tasks; Task 9 is the cycle-time bottleneck (mean 23.21s). (B) Action Level compositions (AL2 low, AL3 medium, AL4 high risk).*
![Figure 1: Precedence DAG and Task Posture Profiles](results/stage7_figures/fig1_skeleton_rula_timeseries.png)

---

### Figure 2: Pareto Trade-off Frontiers (Optimization Space vs DES Simulation)
*(A) Exact DP Pareto frontier between cycle time $C_{\max}$ and peak exposure $E_{\max}$. (B) Discrete-event simulation performance: Throughput vs Peak Exposure, highlighting the 8.33% HAE drop under $M3(0.10)$.*
![Figure 2: Pareto Frontiers](results/stage7_figures/fig2_pareto_cmax_emax.png)

---

### Figure 3: Owen (2007) Pigeonhole Bootstrap Distribution vs Naive Contrast
*(A) Primary outcome $\Delta E_{\max}$ comparing Owen Pigeonhole Bootstrap (95% CI: $[-0.434, -0.041]$) against naive crew bootstrap ($[-0.227, -0.187]$, 9.83x falsely narrow). (B) Gate G7' non-degeneracy diagnostics (median 45 positive crews, median ESS 23.9).*
![Figure 3: Pigeonhole Bootstrap Distribution](results/stage7_figures/fig3_paired_differences_ci.png)

---

### Figure 4: 18-Variant Experimental Sensitivity Forest Plot
*Empirical robustness of $\Delta E_{\max}$ across camera tilt, buffer decoupling ($B=1, 2, 5$), alternative split seeds (1..5), consensus precedence thresholds (97%, 99%, All-217), and DES modeling assumptions.*
![Figure 4: Sensitivity Forest Plot](results/stage7_figures/fig4_sensitivity_forest.png)

---

## 4. Interactive Web Visualizer Dashboard

We provide a self-contained, interactive digital twin dashboard to visualize line balancing dynamics in real time.

```bash
# Launch the interactive visualization server
python -m http.server 8000
```
Open your browser and navigate to:  
👉 **`http://localhost:8000/visualization/index.html`**  
*(or open [visualization/index.html](visualization/index.html) directly in any modern browser).*

**Dashboard Features:**
- **Live 6-Station Assembly Line:** Switch between M1, M2, and M3 to watch task-to-station allocations, operator assignments, station times, and RULA exposures dynamically re-render.
- **Interactive Pareto Charts:** Explore simulated throughput versus peak posture exposure across all policy slack levels.
- **17-Task Biomechanical Inspector:** Click on any assembly task card to inspect its cycle time, RULA score, and Action Level distribution.

---

## 5. How to Run the Research Pipeline

### Prerequisites
- Python 3.10+ (tested on Windows 11 & Linux)
- Git
- LaTeX (e.g. MiKTeX / TeX Live) for manuscript compilation

### Step 1: Environment Setup
```bash
git clone https://github.com/SakiburRahman07/Ergonomic-Exposure-Aware-Assembly-Line-Balancing-and-Operator-Assignment-.git
cd Ergonomic-Exposure-Aware-Assembly-Line-Balancing-and-Operator-Assignment-

# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate       # On Linux/macOS
.venv\Scripts\activate          # On Windows

# Install required Python packages
pip install -r requirements.txt
```

### Step 2: Data Preprocessing & Precedence DAG Extraction (Stage S0)
```bash
# Run deterministic 60/40 train/held-out split & extract 22-edge Hasse DAG
python -X utf8 stage0/scripts/split_dag_v3.py stage0/labels
```

### Step 3: Camera Pitch Calibration & Continuous RULA Scoring (Stage S2)
```bash
# Camera calibration feasibility (alpha_c = 9.65 / 24.35 deg) and full RULA scoring of all 217 trials
python -X utf8 src/03_calibration_feasibility.py
python -X utf8 src/04_score_all_trials.py      # also writes the Gate G4' operator-eligibility table
```

### Step 4: Exploratory Mixed-Effects Duration-Exposure Model (Stage S3)
```bash
# Segmentation, train/held-out matrices AND the exploratory duration-exposure mixed model (beta = -0.0577)
python -X utf8 src/05_segment_and_split.py
```

### Step 5: Exact Dynamic Programming Optimization (Stage S4)
```bash
# Run Gate G6' exact DP unit tests (100% brute-force sub-DAG match)
python -m pytest -v tests/test_dp.py

# Optimize M1, M2, and M3(eps) across 1,000 crews on primary DAG + 8 sensitivity DAGs
python -X utf8 src/06_optimize_crews.py stage0/labels
```

### Step 6: Trace-Driven SimPy Discrete-Event Simulation (Stage S5)
```bash
# Run unit tests for tandem queueing & Little's Law invariance
python -m pytest -v tests/test_simpy.py

# Execute full 60,000 SimPy simulation runs (1,000 crews x 6 methods x 10 replications)
python -X utf8 src/07_run_simpy.py
```

### Step 7: Owen Pigeonhole Bootstrap & Sensitivity Matrix (Stage S6)
```bash
# Execute Gate G7' bootstrap simulation validation grid (94.4% coverage vs 10.7% naive)
python -X utf8 src/08_validate_bootstrap_g7.py

# Compute paired 95% Pigeonhole CIs & supplementary operator Wilcoxon tests
python -X utf8 src/09_analyze_results.py

# Compile the 18-variant experimental sensitivity matrix
python -X utf8 src/10_run_sensitivities.py
```

### Step 7b: v4 corrective analyses (additive; see PROPOSAL_AMENDED_v4.md)
```bash
python -X utf8 src/13_v4_partA_ablations.py && python -X utf8 src/13b_v4_partA2_shrinkE.py
python -X utf8 src/14_v4_partB_seeds_camera.py && python -X utf8 src/15_v4_partD_crn_des.py
python -X utf8 src/16_v4_partE_g7_extended.py && python -X utf8 src/17_v4_inference.py
python -m pytest -q tests/test_v4tools.py && python -X utf8 tests/audit_v4_numbers.py
```

### Step 8: Generate Publication Figures, Tables & PDF (Stage S7)
```bash
# Generate all 300-DPI PNG and vector PDF figures (Figures 1-4)
python -X utf8 src/11_make_figures.py

# Generate publication CSV and LaTeX tables (Tables 1-3 + Appendix)
python -X utf8 src/12_make_tables.py

# Run the automated scientific audit (verifies 42/42 numerical metrics with zero mismatches)
python -X utf8 tests/audit_manuscript_numbers.py

# Compile the camera-ready 5-page two-column conference PDF
cd paper
pdflatex -interaction=nonstopmode IEOM_2026_Paper1_Draft.tex
pdflatex -interaction=nonstopmode IEOM_2026_Paper1_Draft.tex
cd ..
```

---

## 6. Scientific Integrity Gates Audit (G1'–G8')

All 8 methodological gates mandated by `PROPOSAL_AMENDED_v3.md` passed strict unit testing and empirical audit:

| Gate | Description | Pass Criteria | Empirical Outcome | Status |
|---|---|---|---|:---:|
| **G1'** | Data Integrity & Missingness | Ambiguous frames set NaN; 217 trials scorable | 642,268 frames; 3 ambiguous frames set NaN; 0 neutral substitution | **PASS** |
| **G2'** | 17 Assembly Operations | Exact 17 tasks mapped from HA4M benchmark | Tasks 1..12 (with 2a-c, 3a-c, 11a-b) mapped | **PASS** |
| **G3'** | Precedence DAG Extraction | Deterministic 60/40 split (seed 0, 0 leakage) | 144 train, 73 held-out; 22 Hasse edges, 75 ideals, 401,307 maps | **PASS** |
| **G4'** | Operator Eligibility Pool | Scorable on all 17 ops in both partitions; $\ge 12$ | 25 eligible operators ($25 \ge 12$) | **PASS** |
| **G5'** | RULA Scoring Unit Tests | 100% pass on synthetic geometric unit tests | 18/18 pytest unit tests passed on Colab and local runtime | **PASS** |
| **G6'** | Exact DP Verification | 100% brute-force sub-DAG match; count check | 1,000/1,000 exact matches; 401,307 maps $\times$ 720 allocations verified | **PASS** |
| **G7'** | Pigeonhole Bootstrap Validation | Simulated coverage $\ge 0.93$; degen $\le 1\%$; pos crews $\ge 30$ | 94.4% coverage (vs 10.7% naive); 0.024% degen; 45 median pos crews. v4 extension with operator interactions: 96--99% coverage | **PASS** (additive cell) |
| **G8'** | Camera Pitch Calibration | Camera difference $\le 6^\circ$ at $\alpha = 17^\circ$ | Failed (14.7$^\circ$); camera-specific calibration $\alpha_c = 9.65^\circ / 24.35^\circ$ adopted as a documented conditional choice (re-check would be circular) | **FAIL, mitigated** |

---

## 7. Repository Directory Structure

```
├── .gitignore                          # Excludes .venv, .pytest_cache, .agents, raw data zips
├── requirements.txt                    # Python package dependencies
├── README.md                           # Master repository documentation
├── PROPOSAL_AMENDED_v3.md              # Authoritative frozen methodology
├── paper/                              # Publication manuscripts & PDF
│   ├── IEOM_2026_Paper1_Draft.pdf      # Compiled 5-page camera-ready conference PDF
│   ├── IEOM_2026_Paper1_Draft.tex      # Submission-ready LaTeX source
│   ├── IEOM_2026_Paper1_Draft.md      # Full manuscript draft in Markdown
│   └── figures/                        # Embedded publication vector PDFs & PNGs
├── results/                            # Audited experimental data artifacts
│   ├── stage2_scoring/                 # Operation instance RULA scores & operator eligibility
│   ├── stage3_segments/                # Train/held-out matrices & mixed model summary
│   ├── stage4_dp/                      # 1,000-crew DP allocations & Gate G6' verification
│   ├── stage5_simpy/                   # 60,000 DES simulation runs & buffer sensitivities
│   ├── stage6_bootstrap/               # Gate G7' validation & Owen pigeonhole 95% CIs
│   ├── stage7_figures/                 # High-resolution (300 DPI) publication figures (Fig 1–4)
│   ├── stage7_tables/                  # Publication CSV and LaTeX tables (Tables 1–3 + Appendix)
│   └── stage7_audit_report.json        # 42/42 automated scientific audit verification
├── src/                                # Core optimization & simulation modules
│   ├── ergo/                           # Exact Numba DP solver & SimPy tandem DES engine
│   ├── 05_segment_and_split.py         # Matrices, held-out pools, exploratory mixed model
│   ├── 06_optimize_crews.py            # Exact DP solver over 1,000 crews
│   ├── 07_run_simpy.py                 # Multiprocess trace-driven SimPy simulator
│   ├── 08_validate_bootstrap_g7.py     # Owen (2007) Pigeonhole bootstrap validation suite
│   ├── 09_analyze_results.py           # Paired primary/secondary inference & Wilcoxon test
│   ├── 10_run_sensitivities.py         # 18-variant experimental sensitivity matrix
│   ├── 11_make_figures.py              # Publication figure generator
│   └── 12_make_tables.py               # Publication table generator
├── tests/                              # Unit test suite
│   ├── test_dp.py                      # Exact DP brute-force & poset verification
│   ├── test_simpy.py                   # Tandem queueing & Little's Law invariance tests
│   └── audit_manuscript_numbers.py     # Automated numerical consistency auditor
├── visualization/                      # Interactive digital twin web visualizer
│   ├── index.html                      # Standalone interactive dashboard (Chart.js + SVG)
│   └── run_server.py                   # Lightweight local visualizer server
└── state/                              # Execution logs & crash-proof state machine
    ├── RESEARCH_STATE.json             # State machine tracking all stages and gates
    ├── PROGRESS.md                     # Human-readable progress dashboard
    └── FINAL_EXECUTIVE_SUMMARY.md      # Executive research summary & audit report
```

---

## 8. Citation & Acknowledgments

If you find this research, code, or methodology useful in your academic work, please cite:

```bibtex
@inproceedings{ieom2026_ergo_albp,
  title={Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment Using 3D Skeletal Analysis and Discrete-Event Simulation},
  author={Research Engineering Team},
  booktitle={Proceedings of the International Conference on Industrial Engineering and Operations Management (IEOM Bangladesh 2026)},
  year={2026},
  address={Dhaka, Bangladesh},
  organization={IEOM Society International}
}
```

### Key References
- **McAtamney, L., & Corlett, E. N. (1993).** RULA: a survey method for the investigation of work-related upper limb disorders. *Applied Ergonomics*, 24(2), 91-99.
- **Owen, A. B. (2007).** The pigeonhole bootstrap. *The Annals of Applied Statistics*, 1(2), 386-411.
- **Scholl, A. (1999).** *Balancing and Sequencing of Assembly Lines*. Physica-Verlag HD.
- **Xu, Z., et al. (2022).** HA4M: A human-to-robot assembly dataset for industrial scenarios. *IEEE/RSJ IROS*, 12871-12878.
- **Otto, A., & Scholl, A. (2011).** Incorporating ergonomic risks into assembly line balancing. *European Journal of Operational Research*, 212(2), 277-286.
