# IEOM 2026 Autonomous Research Workspace (Google Antigravity)

## Mission
Complete the full empirical, simulation, statistical, and manuscript pipeline for **IEOM Bangladesh 2026 (Paper 1)**:
*Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment Using 3D Skeletal Analysis and Discrete-Event Simulation*.

## Authoritative Design Hierarchy (DO NOT MODIFY FROZEN PROPOSALS)
1. `PROPOSAL_AMENDED_v3.md` — Active frozen methodology (supersedes `PROPOSAL_AMENDED_v2.md` and `PROPOSAL_LOCKED.md`).
2. `IMPLEMENTATION_LOG.md` & `METHODOLOGY_NOTES.md` — Verified Stage 0 & early Stage 2 facts, approved user decisions (`A1 = 1,000 crews x 10 SimPy reps`, `A2 = 40% held-out, seed 0`), and Gate G8' calibration analysis.
3. `config/drive_data.yaml` — User's Google Drive link/path for the 217 HA4M `.npz` skeleton trials and Colab Drive checkpoint directory.
4. `config/decisions.yaml` — Locked experimental parameters and Gate G8' calibration policy.

## Autonomous Execution Contract (Gemini 3.8 Flash)
- **State-First Loop**: At the start of every turn or after any context compaction, ALWAYS read `state/RESEARCH_STATE.json` and `state/PROGRESS.md` before taking action.
- **Continuous Execution**: Do NOT stop between stages to ask routine permission. Run continuously from the current `next_stage` in `state/RESEARCH_STATE.json` until `overall_status == "COMPLETED"` and all final deliverables (`results/`, `paper/IEOM_2026_Paper1_Draft.md`, `paper/IEOM_2026_Paper1_Draft.tex`) pass the scientific audit.
- **Stop ONLY on Hard Scientific Failure**: Halt and report to the user ONLY if (a) `config/drive_data.yaml` has no valid Drive path/URL, (b) eligible operators < 12 (`G4'`), (c) a blocking unit/verification test (`G5'`, `G6'`, `G7'`) cannot be passed after debugging, or (d) Colab MCP is unreachable after 3 retries.
- **Compute Delegation**: Run all heavy data processing, scoring, DP, SimPy DES, and bootstrap computations on **Google Colab via the Colab MCP server** (`colab-proxy-mcp`). Never run 1,000-crew SimPy or full 217-trial scoring on the local machine when Colab MCP is available.
- **Drive-Backed Checkpointing**: Every Colab stage MUST save its outputs and intermediate checkpoints directly to the user's Google Drive output folder defined in `config/drive_data.yaml` so Colab disconnects never lose work.

## Progressive Disclosure Map
- **Rules**: `.agents/rules/01-autonomous-research-loop.md`, `02-scientific-integrity-gates.md`, `03-colab-mcp-execution.md`, `04-python-and-paper-standards.md`.
- **Skills (Slash Commands)**:
  - `/run-autonomous-research` — Master end-to-end continuous loop controller.
  - `/colab-drive-bootstrap` — Mount Drive, verify 217 `.npz` files, install Colab packages.
  - `/stage2-calibration-and-scoring` — Apply approved G8' calibration, score RULA (and conditional REBA), compute eligibility (`G4'`, `G5'`).
  - `/stage3-segmentation-and-split` — Compute operation durations/exposures, 60/40 train/held-out split, exploratory mixed model.
  - `/stage4-exact-dp-optimization` — Exact DP over 75 order ideals, pass `G6'`, solve M1/M2/M3(`eps`) for 1,000 crews.
  - `/stage5-simpy-des` — 30-crew benchmark, then full 1,000 crews x 10 reps SimPy DES with checkpointing.
  - `/stage6-bootstrap-and-sensitivities` — Pass `G7'` pigeonhole bootstrap validation, compute all CIs & sensitivity matrix.
  - `/stage7-figures-tables-paper` — Generate 300-DPI Figures 1–4, Tables 1–3, audit all numbers, draft IEOM 2026 paper.
- **Custom Subagents**: `.agents/agents/colab-runner/`, `.agents/agents/scientific-auditor/`, `.agents/agents/paper-writer/`.
