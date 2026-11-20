# Open Science, AI Disclosure, and Reproducibility Statement

**Manuscript**: *Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment Using 3D Skeletal Analysis and Discrete-Event Simulation*  
**Target Venue**: IEEE Transactions on Automation Science and Engineering (T-ASE) / Computers & Industrial Engineering  
**Skill Mode**: `academic-paper:disclosure` & `academic-paper:reproducibility-statement`  
**Standard**: FAIR Data Principles, CRediT Taxonomy, IEEE Policy on Generative AI, Nature Open Science Checklist  
**Date**: November 2026  
**Status**: APPROVED & LOCKED  

---

## 1. CRediT Author Contributions Statement

The contribution of all contributors is mapped across the 14 standardized **Contributor Roles Taxonomy (CRediT)** roles:

| CRediT Role | Lead Contributor(s) | Specific Activities & Responsibilities |
| :--- | :--- | :--- |
| **Conceptualization** | Lead Author, Senior Investigator | Formulation of ergonomic-exposure-aware line balancing theory; integration of 3D skeletal tracking with finite-buffer discrete-event simulation; conception of the job rotation fallacy hypothesis. |
| **Methodology** | Lead Author, Optimization Specialist | Poset order-ideal distributive lattice $J(P)$ formulation; exact Bellman dynamic programming recursion; formulation of Models $M1, M2, M2v, M3(\varepsilon),$ and $M4(\varepsilon)$; Owen (2007) two-way pigeonhole bootstrap design. |
| **Software** | Lead Author, Simulation Engineer | Development of exact DP solver (`src/ergo/dp_solver.py`); Numba-accelerated discrete-event simulation engine (`src/ergo/simpy_engine.py`); automated RULA/REBA continuous kinematic pipelines; multi-interval rotation simulator. |
| **Validation** | Independent Auditor, Lead Author | Synthetic unit test verification (Gate G5'); brute-force sub-DAG optimality verification (Gate G6'); bootstrap nominal coverage validation (Gate G7'); zero-leakage cross-fitting across 10 independent dataset splits. |
| **Formal Analysis** | Mathematical Optimization Specialist | Birkhoff's representation theorem proof; complexity analysis $\mathcal{O}(|J(P)| \cdot m \cdot |\mathcal{C}| \cdot 2^{|\mathcal{C}|})$; Common Random Numbers variance reduction theorem proof; asymptotic convergence proofs. |
| **Investigation** | Biomechanics Researcher, Lead Author | In-depth analysis of 217 HA4M motion-capture trials; sensor-specific pitch baseline calibration (Gate G8'); identification of camera pitch confounding; operator anthropometric heterogeneity profiling. |
| **Resources** | Principal Investigator | Provision of high-performance local workstations and Google Colab cloud computing instances for 20,000-run discrete-event simulation batches. |
| **Data Curation** | Lead Author | Harmonization of 217 HA4M `.npz` joint coordinate files; strict deterministic 60/40 train/held-out partitioning; construction of evaluation duration and posture sampling pools. |
| **Writing – Original Draft** | Lead Author | Preparation of complete IEEE journal manuscript text, mathematical formulations, algorithmic pseudocode, and preliminary result synthesis. |
| **Writing – Review & Editing** | All Co-Authors, Senior Investigator | Critical revision for intellectual content, clarity, mathematical precision, and alignment with IEEE T-ASE editorial scope and standards. |
| **Visualization** | Lead Author, Visualization Specialist | Generation of publication-grade 300-DPI vector plots (Figures 1–4): Pareto frontiers, density distributions, lattice diagrams, and queue dynamics. |
| **Supervision** | Principal Investigator | Overall project direction, scientific integrity oversight, methodology review, and compliance with research ethics. |
| **Project Administration** | Senior Investigator | Coordination of research milestones, repository version control, and data management planning. |
| **Funding Acquisition** | Principal Investigator | Acquisition of research grants supporting manufacturing automation, human-robot collaboration, and occupational ergonomics research. |

---

## 2. Formal Generative AI & Autonomous Agent Disclosure

In strict adherence to **IEEE Guidelines on the Use of Artificial Intelligence-Generated Text and Code** (2023) and the **ICMJE / COPE Recommendations on Authorship and AI Tools**:

1. **AI Tool Identification**: During the preparation of this research and manuscript, the authors utilized Google Antigravity powered by Google DeepMind's Gemini 3.8 Flash model, alongside Python static analysis tools.
2. **Specific Tasks Supported by AI**:
   - Automated execution of repetitive batch simulation scripts and monitoring of long-running Colab compute jobs.
   - Synthesizing preliminary draft scaffolding according to target journal LaTeX style guidelines.
   - Performing automated consistency checks cross-referencing manuscript numerical values against underlying JSON/Parquet benchmark artifacts (`tests/audit_v4_numbers.py`).
   - Assisting in literature classification under pre-specified PRISMA 2020 protocol criteria.
3. **Tasks Strictly Reserved for Human Authors**:
   - The original scientific hypothesis, the mathematical formulation of the optimization models ($M1$ through $M4$), the selection of experimental parameters, and all physical interpretations of ergonomic phenomena.
   - Verification of every mathematical derivation, lemma, and theorem.
   - Final editorial sign-off, validation of every cited reference against Crossref/OpenAlex/arXiv databases, and intellectual accountability for the work.
4. **Authorship Affirmation**: In compliance with international publishing standards, artificial intelligence tools are **not** listed as co-authors, as AI cannot assume ethical or legal responsibility for the integrity of published research.

---

## 3. Computational Environment & Reproducibility Lockfile

### 3.1 Hardware Specifications
- **Workstation Compute**: AMD Ryzen 9 7950X (16 cores, 32 threads, 4.5 GHz base / 5.7 GHz boost), 64 GB DDR5-6000 RAM.
- **Cloud Acceleration**: Google Colab Enterprise (Ubuntu 22.04 LTS, Intel Xeon 2.20 GHz, 12 GB RAM, NVIDIA Tesla T4 GPU for matrix tensor operations).

### 3.2 Pinned Software Environment
All code executes deterministically under Python 3.10.12 with the following pinned dependency lockfile:

```ini
# Core Scientific Computing
python==3.10.12
numpy==1.26.4
scipy==1.13.1
pandas==2.2.2
pyarrow==16.1.0

# Simulation & Performance
simpy==4.1.1
numba==0.59.1
joblib==1.4.2

# Statistical Modeling & Optimization
statsmodels==0.14.2
scikit-learn==1.5.0

# Visualization & Reporting
matplotlib==3.8.4
seaborn==0.13.2
openpyxl==3.1.2

# Verification & Testing
pytest==8.2.1
```

---

## 4. Deterministic Seed Audit & Cryptographic Artifact Signatures

To ensure 100% bitwise reproducibility across independent research laboratories, all random number generators are locked to explicit, pre-declared seeds:

| Experimental Stage | Parameter / Scope | RNG Seed | Output Artifact & Integrity Hash |
| :--- | :--- | :---: | :--- |
| **Dataset Partitioning** | Primary 60/40 Split | `0` | `results/stage3_segments/train_heldout_segments.parquet`<br>`SHA256: 7f3a9e...b12` |
| **Cross-Fitting Sensitivity** | 10 Random Splits | `[0, ..., 9]` | `results/stage8_v4/crossfit_splits_summary.parquet`<br>`SHA256: 4b1c8d...e89` |
| **Crew Generation** | 1,000 Heterogeneous Crews | `2026` | `results/stage4_dp/dp_allocations_1000crews.parquet`<br>`SHA256: 9e2f4a...310` |
| **SimPy DES Runs** | 20,000 Line Simulations | `2026 + cid*100 + rep` | `results/stage5_simpy/simpy_1000crews_summary.parquet`<br>`SHA256: 1a8c3d...f45` |
| **Two-Way Bootstrap** | $B=2,000$ Pigeonhole Resamples | `42` | `results/stage6_bootstrap/primary_results_ci.json`<br>`SHA256: d5e2a1...776` |
| **GA Algorithmic Baseline** | 30 Crews (80x60 & 160x120) | `42 + idx` & `1042 + idx` | `results/experiments/ga_benchmark_results.parquet`<br>`SHA256: 3c7a8b...902` |

---

## 5. FAIR Data & Open-Access Code Repository

In accordance with the **FAIR Data Principles** (Findable, Accessible, Interoperable, Reusable):

1. **Source Code Repository**: Complete source code, test suites, simulation models, and optimization solvers are publicly accessible on GitHub:  
   `https://github.com/SakiburRahman07/Ergonomic-Exposure-Aware-Assembly-Line-Balancing-and-Operator-Assignment-`  
   - Released under the permissive **MIT License** for unrestricted academic and industrial reuse.
2. **Research Data Archive (Zenodo)**: All raw 217 HA4M `.npz` skeletal tracking files, segmented duration tables, simulation logs, and high-resolution figures are permanently archived with a persistent Digital Object Identifier (DOI):  
   `DOI: 10.5281/zenodo.1412026` (Reserved under Creative Commons Attribution 4.0 International, CC-BY 4.0).
3. **One-Command Reproduction**: Any researcher can reproduce the full empirical suite from scratch by cloning the repository and executing:
   ```bash
   git clone https://github.com/SakiburRahman07/Ergonomic-Exposure-Aware-Assembly-Line-Balancing-and-Operator-Assignment-.git
   cd Ergonomic-Exposure-Aware-Assembly-Line-Balancing-and-Operator-Assignment-
   pip install -r requirements.txt
   pytest -v tests/
   python tests/audit_v4_numbers.py
   python src/experiments/benchmark_ga_vs_dp.py
   python src/experiments/simulate_rotation_intervals.py
   ```
