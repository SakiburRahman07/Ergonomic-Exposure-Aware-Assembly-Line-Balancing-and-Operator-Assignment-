# Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment Using 3D Skeletal Analysis and Discrete-Event Simulation

[![Conference](https://img.shields.io/badge/Conference-IEOM%20Bangladesh%202026-blue.svg)](http://ieomsociety.org/)
[![Paper Status](https://img.shields.io/badge/Paper-Camera--Ready%20Draft%20(PDF)-green.svg)](paper/IEOM_2026_Paper1_Draft.pdf)
[![Methodology](https://img.shields.io/badge/Methodology-PROPOSAL__AMENDED__v3-purple.svg)](PROPOSAL_AMENDED_v3.md)
[![Audit Status](https://img.shields.io/badge/Scientific%20Audit-42%2F42%20PASS-emerald.svg)](results/stage7_audit_report.json)
[![Simulation Runs](https://img.shields.io/badge/SimPy%20DES-60%2C000%20Runs-orange.svg)](results/stage5_simpy/simpy_summary.json)
[![License](https://img.shields.io/badge/License-MIT-lightgrey.svg)](LICENSE)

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

### Core Discoveries of this Study
1. **Debunking Workload Smoothing ($M2$):** In trace-driven discrete-event simulation across 1,000 distinct crews (60,000 runs), workload smoothing ($M2$) yielded $\Delta E_{\max} = +0.014$ RULA points (no ergonomic benefit) and increased High Action Level Exposure (HAE) to 77.4%. Task duration and posture strain are orthogonal; leveling duration variance clusters high-risk precision tasks onto the same stations.
2. **The Joint Assignment Breakthrough ($M3$):** By jointly optimizing task-to-station partitioning and worker-to-station matching, our proposed policy **$M3(\epsilon=0.10)$** achieves:
   - **$\Delta E_{\max} = -0.207$ RULA points** (95% CI: $[-0.434, -0.041]$, $B=2,000$).
   - **$-8.33$ percentage point drop** in High Action Level Exposure (RULA $\ge 5$, from 76.7% to 68.3%).
   - Only **$3.5\%$ throughput loss** (0.05299 down to 0.05112 jobs/s).
   - Universal worker benefit: All 25 operators experienced lower peak postural strain (Wilcoxon $W = 0.0, p = 5.96 \times 10^{-8}$).
3. **Resolving Multi-Way Statistical Clustering (Gate G7'):** Naive crew bootstrapping falsely understates uncertainty by **9.83x** (covering only 10.7% of simulated ground truth). We implement and validate the **Owen (2007) operator-level pigeonhole bootstrap** (Gate G7' PASS, 94.4% simulated coverage).
4. **Experimental Robustness:** An 18-variant sensitivity matrix confirms that the $-0.207$ RULA reduction is invariant across camera tilt ($\pm 5^\circ$), buffer capacities ($B \in \{1, 2, 5\}$), split seeds, and simulation modeling assumptions ($\Delta E_{\max} \in [-0.204, -0.209]$).

---

## 2. Key Research Results

### Performance Comparison Across 1,000 Crews (60,000 SimPy Simulation Runs)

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
# Score 217 trials with camera-specific standing pitch calibration (alpha_c = 9.65 / 24.35 deg)
python -X utf8 stage2/02_score_rula_ha4m.py

# Verify Gate G4' operator eligibility (25 scorable operators >= 12 threshold)
python -X utf8 stage2/03_build_optimization_matrices.py
```

### Step 4: Exploratory Mixed-Effects Duration-Exposure Model (Stage S3)
```bash
# Fit exploratory duration-exposure mixed-effects regression (beta = -0.0577, p = 4.65e-6)
python -X utf8 src/05_fit_mixed_model.py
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
| **G7'** | Pigeonhole Bootstrap Validation | Simulated coverage $\ge 0.93$; degen $\le 1\%$; pos crews $\ge 30$ | 94.4% coverage (vs 10.7% naive); 0.024% degen; 45 median pos crews | **PASS** |
| **G8'** | Camera Pitch Calibration | Camera-specific baseline + mandatory sensitivities | $\alpha_c = 9.65^\circ / 24.35^\circ, \theta_0 = -0.17^\circ$; 18 sensitivities verified | **PASS** |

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
│   ├── 05_fit_mixed_model.py           # Exploratory duration-exposure mixed model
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
