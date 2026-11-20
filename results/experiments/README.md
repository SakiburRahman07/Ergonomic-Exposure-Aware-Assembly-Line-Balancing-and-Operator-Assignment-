# results/experiments - which files to trust

| Files | Status |
|---|---|
| `ga_benchmark_v2_results.*`, `rotation_v2_*` | **Valid** (scripts `src/experiments/benchmark_ga_vs_dp_v2.py`, `rotation_study_v2.py`; reproduced in a clean-room run). |
| `ga_benchmark_results.*`, `dynamic_rotation_results.*`, `rotation_interval_sensitivity.*` | **Superseded - do not cite.** They reproduce exactly, but their conclusions are invalid: weak-GA baseline (18/30 crews infeasible, `Infinity` gaps); 'rotation' that only measures operator-station mismatch, with job counts labelled as hours and peak-exposure results omitted. Kept for provenance. |

## What the valid experiments show
* **GA (30 crews, M3(0.10), same search space as the DP):** a competent memetic GA finds a cap-feasible allocation in 83% (80x60) / 97% (160x120) of crews and the exact optimum in 40% / 60%; it never beats the DP (correctness check). Median runtime 1.0 s / 3.6 s versus 0.06 s for the exact DP (16x / 59x faster).
* **Rotation (300 crews, common random numbers, measured hours):** naive cyclic rotation loses throughput (about -31% vs static M3) exactly like a fixed mismatched assignment (about -34%), so the loss is operator-station mismatch, not rotation. A rotation that respects a throughput cap has almost no freedom (28% of crews have only the identity permutation at a 10% cap) and, even at a 50% cap, shows no detectable exposure benefit over static M3 (peak worker exposure -0.08, 95% CI [-0.30, +0.04]). 2,000 jobs take 12-20 simulated hours, not 8.
