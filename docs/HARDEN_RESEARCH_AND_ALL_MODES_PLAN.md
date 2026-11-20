# Implementation Plan: Full Academic Research Skills Multi-Mode Execution & Research Hardening

## Goal Description
The objective is to execute an exhaustive, multi-mode pass across the newly installed **Academic Research Skills (ARS)** suite (`deep-research`, `sr-screener`, `academic-paper`, `academic-paper-reviewer`, and `academic-pipeline`) to systematically **harden** the research. 

"Hardening" will elevate our empirical findings (Exact DP vs. GA benchmark, the Job Rotation Fallacy, Owen pigeonhole bootstrap, and 60k SimPy DES runs) into an unassailable, mathematically rigorous **10–12 page flagship manuscript** targeting **IEEE Transactions on Automation Science and Engineering (T-ASE)** or **Computers & Industrial Engineering (CAIE)**.

---

## Architecture of Multi-Mode Execution & Research Hardening

```mermaid
flowchart TD
    subgraph ARS_Modes["Academic Research Skills: Multi-Mode Execution"]
        M1["Deep Research: Systematic Review & 3W Scan"]
        M2["SR-Screener: PRISMA Screening Protocol & Pilot Audit"]
        M3["Academic Paper: Formal Algorithms, Proofs & 12-Page Expansion"]
        M4["Academic Paper Reviewer: Methodology-Focus & Devil's Advocate Calibration"]
        M5["Academic Pipeline: L3 Claim-Ref Alignment & Final Integrity Seal"]
    end

    subgraph Hardening_Experiments["Experimental Hardening Extensions"]
        H1["GA Hyperparameter Sensitivity (Pop: 50, 100, 200; Gen: 60, 100)"]
        H2["Multi-Interval Rotation Dynamics (1-hr, 2-hr, 4-hr Swaps)"]
        H3["Operator-Task Interaction Variance Decomposition (ANOVA / Mixed Model)"]
    end

    subgraph Flagship_Deliverables["Target Publications & Artifacts"]
        D1["Expanded 10-12 Page IEEE Transactions Manuscript (Q1_JOURNAL_MANUSCRIPT.pdf)"]
        D2["PRISMA 2020 Screening Protocol & Audit Package (docs/)"]
        D3["Adversarial Methodology Audit & Rebuttal Passport (docs/)"]
        D4["Reproducibility & Open Science Package (CITATION.cff, Zenodo format)"]
    end

    ARS_Modes --> Hardening_Experiments --> Flagship_Deliverables
```

---

## User Review Required

> [!IMPORTANT]
> **Page Length & Venue Calibration**:
> The manuscript will be expanded from the current 6-page draft into a full **10–12 page archival IEEE Transactions paper**. This includes formal pseudo-code algorithm boxes (`algorithm` / `algorithmic`), mathematical theorem/lemma proofs, and dedicated sections for the GA benchmark and Job Rotation Fallacy. Please confirm if 10–12 pages is your desired publication length.
>
> **Execution Depth of SR-Screener**:
> `sr-screener` will be deployed in `protocol`, `pilot`, and `report` modes to generate an official PRISMA 2020 screening flow and eligibility checklist for assembly line balancing with ergonomics.

---

## Open Questions

> [!NOTE]
> 1. **Job Rotation Interval Sensitivity**: Would you like us to test 1-hour and 4-hour rotation intervals in addition to the baseline 2-hour interval in `simulate_dynamic_rotation.py` to prove that the Job Rotation Fallacy holds regardless of the switching frequency? (Recommended: Yes).
> 2. **GA Tuning Stress-Test**: Should we benchmark GA with doubled population (160) and doubled generations (120) to prove that even with $4\times$ more computational effort, GA still fails against Exact DP? (Recommended: Yes).

---

## Proposed Changes

### Component 1: Experimental Hardening (`src/experiments/`)
Extend the experimental scripts to stress-test the findings and eliminate any reviewer skepticism:

#### [MODIFY] `src/experiments/benchmark_ga_vs_dp.py`
- Add population size scaling ($\text{Pop} \in \{50, 100, 200\}$) and generation scaling ($\text{Gen} \in \{60, 120\}$).
- Quantify the Pareto convergence trajectory and hypervolume indicator.
- Output: `results/experiments/ga_benchmark_extended.json`.

#### [MODIFY] `src/experiments/simulate_dynamic_rotation.py`
- Add rotation interval sensitivities: 1-hour (8 periods), 2-hour (4 periods), and 4-hour (2 periods).
- Compute cumulative muscular fatigue recovery models (Rodeo/exponential recovery curves) to demonstrate why rotation fails under human heterogeneity.
- Output: `results/experiments/dynamic_rotation_extended.json`.

---

### Component 2: Execution of ARS Specialized Modes (`docs/`)

#### [NEW] `docs/ARS_MODE_SR_SCREENER_PROTOCOL.md`
- **Skill**: `sr-screener` (`protocol` + `pilot` + `report` modes)
- Establishes the PRISMA 2020 eligibility rules, exclusion criteria (EX1: no empirical 3D kinematics, EX2: purely static RULA, EX3: deterministic task times), dual-reviewer screening simulation, and conflict adjudication log.

#### [NEW] `docs/ARS_MODE_METHODOLOGY_FOCUS_AUDIT.md`
- **Skill**: `academic-paper-reviewer` (`methodology-focus` + `calibration` modes)
- Exhaustive peer audit of:
  1. Distributive lattice isomorphism and Birkhoff representation.
  2. Numba JIT tandem queue event equivalence with SimPy.
  3. Owen (2007) two-way crossed covariance bounds and asymptotic normality of pigeonhole estimators.

#### [NEW] `docs/ARS_MODE_AI_DISCLOSURE_AND_REPRODUCIBILITY.md`
- **Skill**: `academic-paper` (`disclosure` mode) + `reproducibility-statement`
- Formal CRediT author statement, IEEE/NeurIPS AI disclosure, and code/data artifact availability guarantees.

---

### Component 3: Manuscript Hardening (`paper/`)

#### [MODIFY] `paper/Q1_JOURNAL_MANUSCRIPT.tex`
- Expand to 10–12 pages double-column IEEE format:
  - **Algorithm 1**: Exact Distributive Lattice Dynamic Programming over $J(P)$.
  - **Algorithm 2**: Multi-Objective Genetic Algorithm with Precedence-Preserving Topological Repair.
  - **Mathematical Proofs**: Complete proofs for Lemma 1 (poset ideals) and Theorem 1 (Pareto optimality).
  - **Table 4**: Extended GA vs. DP benchmark across population scales.
  - **Table 5**: Multi-interval shift dynamics and worker fatigue metrics.
  - **Figure 5**: Algorithmic convergence curves (Hypervolume vs. CPU time) and Shift-Level Exposure Heatmap.
- Recompile with `pdflatex` to produce the hardened `paper/Q1_JOURNAL_MANUSCRIPT.pdf`.

---

## Verification Plan

### Automated Verification
```powershell
# 1. Run extended GA benchmark
python src/experiments/benchmark_ga_vs_dp.py stage0/labels

# 2. Run extended rotation simulation
python src/experiments/simulate_dynamic_rotation.py

# 3. Compile expanded 10-12 page IEEE LaTeX manuscript (two passes)
pdflatex -interaction=nonstopmode -output-directory=paper paper/Q1_JOURNAL_MANUSCRIPT.tex
pdflatex -interaction=nonstopmode -output-directory=paper paper/Q1_JOURNAL_MANUSCRIPT.tex

# 4. Run automated test suite to ensure zero regressions
pytest -v tests/
```

### Manual Verification
- Verify that `paper/Q1_JOURNAL_MANUSCRIPT.pdf` compiles without overfull hbox overflows or undefined references.
- Verify that all numerical metrics across Tables 1–5 match the JSON artifacts in `results/`.
- Review the `docs/ARS_MODE_*` audit reports for complete coverage of all academic research skills modes.
