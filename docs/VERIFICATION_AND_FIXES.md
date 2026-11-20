# Verification and fixes (clean-room re-run, 2026-11-20)

All stages were re-run from the raw skeletons in a clean workspace with every stored result deleted (`tests/compare_rerun.py` diffs the outputs against the committed results).

| Open item | Finding | Fix |
|---|---|---|
| Stage-5 batch 0 did not reproduce | Same model and allocations, different random draws (mean abs z of rep-mean E_max differences 0.81 = pure sampling noise; rep-mean E_max correlation 1.0000). A stale checkpoint survived the script's resume-from-checkpoint logic. Headline unchanged (dE_max -0.20710 vs -0.20711). | Committed stage-5/6/7 results regenerated from current code (96 files now identical to a fresh run). `07_run_simpy.py` now fingerprints code+inputs and clears stale checkpoints. |
| Re-run fixes uncommitted | `06_optimize_crews.py` wrote NaN `delta_e_vs_M1` (index-misaligned Series subtraction); 17 scripts did not create their output directory on a fresh checkout. | Fixed and committed; `src/25_v5_final_inference.py` makes the M1-M4 table reproducible (it was generated inline). |
| GA / rotation conclusions invalid | GA baseline was weak (18/30 crews infeasible). 'Rotation' measured operator-station mismatch only, mislabelled jobs as hours, omitted peak exposure. | `benchmark_ga_vs_dp_v2.py`, `rotation_study_v2.py`, results in `results/experiments/` (see its README); v1 files marked superseded. |
| No expert validation of the posture scores | Cannot be produced computationally. | Everything short of the human step is built: seeded stratified sample (50 instances, 100 frames, 30 operators, both cameras), RGB frames, blank rating sheet, private skeleton key, rater instructions, pre-declared acceptance criteria and an analysis script validated on synthetic ratings (`src/26_*`, `src/27_*`, `tests/test_validation_analysis.py`, `validation/`). **Still needs two human raters.** |

Known remaining limits: expert validation (above); camera/laboratory/operator confound; posture-only Kinect RULA with fixed assumptions. The self-certifying files in this folder (`STAGE_*_INTEGRITY_REPORT.md`) are not evidence of verification; they contain wrong citations (HA4M is Cicirelli et al., Scientific Data 9:745, 2022).
