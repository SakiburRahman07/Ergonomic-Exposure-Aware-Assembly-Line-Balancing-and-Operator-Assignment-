# Academic Research Skills: Master Research & Publication Plan

## Goal Description
Transform the current assembly line balancing and ergonomic exposure research into a world-class, peer-reviewed scientific breakthrough targeting top-tier Q1 journals (e.g., *IEEE Transactions on Automation Science and Engineering*, *Computers & Industrial Engineering*, or *IEEE Transactions on Human-Machine Systems*). 

This plan leverages the newly installed **Academic Research Skills (ARS)** suite—specifically `deep-research`, `sr-screener`, `academic-paper`, `academic-paper-reviewer`, and `academic-pipeline`—orchestrating them in a phased, rigorous, and verifiable workflow. The immediate milestone is **Phase 0: Socratic Grounded Research Objective Discovery**, ensuring the research addresses an undeniable scientific dilemma before running full synthesis and drafting.

---

## Phased Implementation Roadmap

### Phase 0: Socratic Objective Discovery & Thesis Hardening (Immediate Next Step)
* **Skill / Modes**: `deep-research` (`socratic` mode + `review` mode)
* **Key Agents**: `socratic_mentor_agent`, `research_question_agent`, `devils_advocate_agent`
* **Execution Flow**:
  1. **Layer 1: Core Research Question Framing**: Probe beyond descriptive ergonomics into fundamental industrial optimization questions. Score candidate formulations against FINER criteria (Feasible, Interesting, Novel, Ethical, Relevant; target score $\ge 22/25$).
  2. **Layer 2: Core Tension & Theoretical Dilemma**: Formulate the trade-off: *Deterministic Cycle Time Minimization vs. Biomechanical Musculoskeletal Strain under Operator Heterogeneity*. Why does standard line balancing fail when human posture variability is introduced?
  3. **Layer 3: Methodological Paradigm & Boundaries**: Establish the mathematical boundaries of exact Dynamic Programming over poset order ideals ($75$ ideals, $401,307$ feasible maps) paired with discrete-event digital twins.
  4. **Layer 4: Devil's Advocate Vulnerability Scan**: Stress-test potential reviewer objections:
     - Is RULA posture exposure collinear with operation duration?
     - Does static 3D camera calibration bias trunk flexion angles?
     - Why use pigeonhole resampling over standard cluster bootstrap?
  5. **Layer 5: Deliverable**: Generate the signed-off **Research Question Brief (RQ Brief)** and Thesis Statement.

---

### Phase 1: Systematic Evidence Synthesis & PRISMA Review
* **Skill / Modes**: `deep-research` (`systematic-review`, `lit-review`, `three-way-scan`) + `sr-screener` (`protocol`, `ta-screen`, `adjudicate`)
* **Key Agents**: `bibliography_agent`, `source_verification_agent`, `synthesis_agent`, `sr-screener`
* **Execution Flow**:
  1. Define systematic screening protocol with explicit inclusion/exclusion criteria (e.g., ALBP with ergonomic constraints, CV-based ergonomic assessment, worker assignment under fatigue).
  2. Perform 3-way literature scan (WHY / HOW / WHAT) across seminal works (e.g., Otto & Scholl, Battini et al., Battaïa & Dolgui).
  3. Execute title/abstract screening via `sr-screener` with dual-reviewer blinding and adjudicator conflict resolution.
  4. Output PRISMA 2020 flow counts, literature matrix, and formal Gap Identification Table.

---

### Phase 2: Methodological Formalization & Experimental Rigor
* **Skill / Modes**: Workspace execution engine + Colab MCP
* **Key Agents**: `colab-runner`, `scientific-auditor`, `research_architect_agent`
* **Execution Flow**:
  1. **Formal Mathematical Proof**: State the Exact DP formulation over the distributive lattice of order ideals $J(P)$, proving optimality of $\mathcal{M}_1$, $\mathcal{M}_2$, and $\mathcal{M}_3(\varepsilon)$ under finite buffer capacities.
  2. **Stochastic Digital Twin Validation**: Verify the 60,000-run SimPy simulation (1,000 crews $\times$ 10 replications $\times$ 6 configurations) on Google Colab, ensuring Drive-backed checkpoints and zero data leakage.
  3. **Pigeonhole Resampling**: Formally document the Owen (2007) two-way crossed pigeonhole bootstrap, proving that naive bootstrap under-covers by a factor of 9.8 ($94.4\%$ coverage vs $10.7\%$).

---

### Phase 3: Manuscript Architecture & Draft Writing (Q1 Standard)
* **Skill / Modes**: `academic-paper` (`plan`, `outline`, `full`, `abstract`)
* **Key Agents**: `structure_architect_agent`, `argument_builder_agent`, `draft_writer_agent`, `visualization_agent`
* **Execution Flow**:
  1. Follow the **Irene Zhang & Levin-Redell structural blueprint**:
     - *Problem*: Musculoskeletal disorders in manual assembly lines cost billions annually; traditional ALB models assume homogeneous, robotic workers.
     - *Gap*: Existing ergonomic line balancing uses heuristic approximations and synthetic static postures without accounting for real 3D human biomechanical variability.
     - *Thesis Insight*: Ground truth 3D skeleton tracking combined with exact poset DP and stochastic DES reveals that a modest $3.5\%$ cycle-time compromise achieves an $8.3\%$ reduction in high ergonomic risk exposure.
     - *Concrete Contributions*: Exact combinatorial formulation, empirical pipeline on 217 trials, validated digital twin, and rigorous two-way clustered statistical inference.
  2. Construct Claim-Evidence-Reasoning (CER) argumentation chains for every paragraph.
  3. Produce high-resolution 300 DPI vector figures (System Architecture, DAG Lattice, Pareto Frontier, Pigeonhole Resampling Distributions).

---

### Phase 4: Academic Integrity Gate (Pre-Review Audit)
* **Skill / Modes**: `academic-pipeline` (Stage 2.5 `INTEGRITY`), `academic-paper` (`citation-check`)
* **Key Agents**: `integrity_verification_agent`, `citation_compliance_agent`, `source_verification_agent`
* **Execution Flow**:
  1. **Zero Hallucination Audit**: Cross-verify every cited DOI, author, title, and venue against Crossref, OpenAlex, and arXiv.
  2. **Data Traceability Check**: Ensure 100% of numerical values in text, tables, and figures match the underlying JSON/Parquet artifacts in `results/`.
  3. **Pre-Review Integrity Report**: Issue a signed verification passport before passing the draft to the review panel.

---

### Phase 5: 5-Seat Adversarial Peer Review Panel
* **Skill / Modes**: `academic-paper-reviewer` (`full` mode + `methodology-focus`)
* **Key Agents**:
  1. *Editor-in-Chief*: Overall paper fit, novelty threshold, and contribution significance.
  2. *Domain Expert Reviewer*: Biomechanical ergonomics, RULA/REBA clinical validity, and factory ergonomics standards.
  3. *Methodology Reviewer*: Combinatorial DP complexity, SimPy queuing dynamics, and stochastic statistical validity.
  4. *Cross-Disciplinary Reviewer*: Computer vision 3D pose estimation, occlusion handling, and pitch tilt calibration.
  5. *Devil's Advocate*: Dedicated hostile review attacking hidden assumptions, unmeasured confounders, and edge cases.
* **Execution Flow**:
  - Generate 5 detailed referee reports.
  - Synthesize an official **Editorial Decision Letter** (Accept / Minor / Major / Reject) and **Revision Roadmap**.

---

### Phase 6: Revision, Re-Review & Final Publication Package
* **Skill / Modes**: `academic-paper` (`revision`, `format-convert`) + `academic-paper-reviewer` (`re-review`) + `academic-pipeline` (Stage 6)
* **Key Agents**: `revision_coach_agent`, `peer_reviewer_agent`, `formatter_agent`
* **Execution Flow**:
  1. Execute Point-by-Point Response to Reviewers addressing every critique.
  2. Perform Stage 3' Re-Review verification to certify all reviewer concerns are resolved.
  3. Pass Stage 4.5 Final Integrity Gate.
  4. Compile camera-ready LaTeX, vector PDF, and structured Markdown.
  5. Auto-generate the **Paper Creation Process Record** with a 6-dimension Collaboration Quality Evaluation (1–100 score).

---

## Verification Plan

### Automated Checks
* **Gate Verification**: Run test suites for DAG order ideals, DP optimality, SimPy reproducibility, and bootstrap coverage (`pytest tests/`).
* **Citation Verification**: Run `citation_compliance_agent` automated lookup against Crossref and arXiv API endpoints.
* **Data Consistency Verification**: Automated regex script verifying every number in the `.tex` manuscript matches `results/` JSON metrics.

### Manual Verification
* User confirms and signs off on the **Research Question Brief** at the conclusion of Phase 0 Socratic Dialogue.
* User reviews the Editorial Decision Letter and Revision Roadmap in Phase 5.
* Final approval of camera-ready PDF and Process Record.
