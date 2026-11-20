# AMENDED PROPOSAL v4 — corrections after the methodological audit

**Supersedes:** `PROPOSAL_AMENDED_v3.md` (kept unmodified, as are v2 and LOCKED). Nothing in the frozen v3 results (`results/stage2_…stage7_…`) was changed or re-run. Every v4 analysis is **additive** and lives in `results/stage8_v4/`, produced by `src/13_…16_*.py`, `src/17_v4_inference.py` and the toolkit `src/ergo/v4tools.py` (tests: `tests/test_v4tools.py`, 6 passing).
**Authority:** the user asked for the audited gaps to be fixed. As v3 §13 requires a written amendment for any change to a metric, comparator or reporting rule, this file is that amendment.
**Pre-registration status (honest):** v4 analyses were designed *after* seeing v3 results. They are labelled **post-hoc robustness / corrective analyses**. The v3 primary contrast (M3(0.10) − M1, held-out E_max) stays the only confirmatory test.

## 1. What was fixable, what was not

| # | Gap found | Fixable? | What was done | Result |
|---|---|---|---|---|
| 1 | The DES cannot affect E_max, so "ΔE invariant to B / overhead / winsorization" held by construction | Yes (reframe + replace) | E_max/HAE are now computed analytically from the held-out pools (`v4tools.evaluate`). It reproduces the DES value to within 0.006 on 40 spot-checked allocations. Six DES-only "sensitivities" are **removed from the robustness claim**. The DES is kept only for throughput/WIP. | ΔE_max(M3(0.10)−M1) = −0.207 [−0.432, −0.039] (analytic) vs −0.207 [−0.434, −0.041] (DES): identical |
| 2 | Camera ≡ operator group confound could leak into the operator-specific exposure matrix | Partly | (a) Camera-neutralised exposure (subtract each camera's mean operator effect, from train **and** held-out; this also removes any genuine camera-group difference). (b) Within-camera crews. | (a) −0.169 [−0.375, −0.019], 82% of the effect survives. (b) camera 124702712 (16 operators, 400 crews): −0.280 [−0.601, +0.001]. Camera 99302712 has only 9 operators (84 crews): +0.089 [−0.171, +0.743], uninformative. **Not eliminated**; with one camera per operator it cannot be, from this dataset. |
| 3 | Noisy cell means (median 3 instances) + argmin ⇒ winner's curse | Partly | Two-way empirical-Bayes shrinkage of E[w,a] (to μ_w+α_a, interaction shrunk), then re-optimise. | Shrinkage changes nothing out of sample (−0.207; difference to unshrunk 0.000 [−0.104, +0.110]). Train-side gain (−0.404) is still ~2× the held-out gain (−0.207): the optimism is real, the held-out number is the honest one. Shrinking *durations* too distorts line speed (held C 21.8→26.9 s) and is not comparable; not used. |
| 4a | M2 was a straw man (ΣT² ≠ variance when ΣT varies with operator) | Yes | New baseline **M2v**: near-exact minimum of Σ(T_s − T̄)² (alternating exact DP over target τ, multi-start). | M2v − M1 = +0.001 [−0.150, +0.167]; M3(0.10) − M2v = −0.208 [−0.429, −0.040]. Smoothing still gives no benefit. |
| 4b | No ablations: is the gain from the *joint* decision? | Yes | Task-partition only (exposure pooled over operators); operator-matching only (M1 partition fixed, best of 720 permutations); shuffled-exposure placebo. | Task-only −0.037 [−0.168, +0.080]; operator-only −0.051 [−0.175, +0.038]; placebo −0.010 [−0.148, +0.125]; joint M3 −0.207. M3 − task-only −0.169 (p=0.055), M3 − operator-only −0.156 (p=0.076). Supports "joint" and rules out a pure selection artefact, but the two joint-vs-single contrasts are borderline, not conclusive. |
| 5 | Throughput claim inconsistent (3.5 % vs −0.91 %), underpowered, B-sensitivity ran on different crews, no common random numbers | Yes | Re-simulated all 1,000 crews × 6 methods × 10 reps × B∈{1,2,5} with **common random numbers** and identical crews/seeds. Ratio-of-means with pigeonhole CI. | M3(0.10): **−3.52 % [−13.67 %, +7.26 %]**; B=1/2/5 give the same −3.52 %. Median per-crew change is 0. A throughput loss of >10 % cannot be excluded. v3's B=1/B=5 throughput (0.0494) came from a different run and is withdrawn (CRN values: 0.05294 / 0.05299 / 0.05301). |
| 5b | HAE "−8.33 pp" is the *worst-station* HAE, not a share of time | Yes (definition) | Report both HAE_pooled (all stations, time-weighted) and HAE_worst. | pooled −3.5 pp [−8.3, +0.6]; worst-station −8.3 pp [−20.0, +0.1]. **Neither CI excludes 0.** |
| 6 | Operator-level Wilcoxon/t-test invalid (crews shared; crew E_max ≠ worker exposure) | Yes (remove) | Test and "universal worker benefit" **deleted**. Replaced by proportion of crews helped/harmed (pigeonhole CIs) and leave-one-operator-out. | M3(0.10) lowers E_max in 65 % of crews, raises it in 20 %, unchanged in 15 %. Leave-one-operator-out ΔE ∈ [−0.241, −0.169]. |
| 7a | G7' tested only an additive DGP | Yes | **G7'-extended** (`src/16`): DGP calibrated to the real per-crew ΔE (operator SD 0.058, residual SD 0.294) plus pairwise operator-by-operator terms taking 0/50/100 % of the residual. 500 datasets/cell. | Pigeonhole coverage 99.0 / 99.0 / 99.2 % (96.4 % with operator SD doubled): conservative, never below 95 %. Naive crew bootstrap 12–20 %. Hájek-projection t-interval 90–95 % (less reliable). |
| 7b | Multiplicity | Yes | Holm over the ε-sweep family. | Adjusted p = 0.080 for ε ∈ {0.05, 0.10, 0.20} (unadjusted 0.029 / 0.020 / 0.021). **M3(0.10) is significant only as the single pre-specified primary contrast; the ε-sweep is descriptive.** |
| 8 | Construct validity of posture-only Kinect RULA; ordinal mean; no clinical scale; segmentation dilution | **No** | Disclosure only. Effect size reported in crew-SD units: 0.73 SD of M1 crew-level E_max (SD 0.284). | See §4. Needs expert/marker-based RULA on this data or new data. |
| 9a | DAG/split sensitivities mixed in-sample and held-out numbers | Yes | Held-out ΔE for split seeds 0–5 (each its own eligibility, DAG, matrices) and train-DAG thresholds 99 %/97 %, **1,000 crews each**. | ΔE(0.10) = −0.207 (seed 0), −0.189, −0.209, −0.213, −0.186, −0.190 (seeds 1–5); 99 %: −0.233; 97 %: −0.212. 7 of 8 CIs exclude 0 (seed 5: [−0.420, +0.004]). In-sample gains are −0.33…−0.40, about twice the held-out gains. |
| 9b | Lab single-operator trials recombined into a line; precedence from observed order | **No** | Disclosure only. | See §4. |
| 10 | Documentation errors | Yes | README pipeline commands pointed to non-existent scripts (fixed); paper warm-up text (said 10/100 jobs; code uses 200/2,000) fixed; M1 tie-break text corrected (third key is lexicographic (x,y), not min E_max); "G8' PASS" replaced by "conditional"; dead LICENSE badge removed; added a numeric audit against `v4_inference.json`. The old "42/42 audit" checks substring presence only and is not evidence of correctness. | — |

## 2. Headline numbers after v4 (held-out, 1,000 crews, operator pigeonhole 95 % CI, B = 2,000)

| Quantity | M3(0.10) − M1 |
|---|---|
| Δ E_max (RULA points) | **−0.207 [−0.432, −0.039]**, p = 0.020 (single pre-specified test) |
| crews helped / harmed | 65 % [CI in JSON] / 20 % |
| Δ HAE pooled (pp) | −3.5 [−8.3, +0.6] |
| Δ HAE worst station (pp) | −8.3 [−20.0, +0.1] |
| Δ throughput (ratio of means, CRN) | −3.52 % [−13.67 %, +7.26 %] |
| Train-side Δ E_max | −0.404 (≈2× the held-out gain) |

Method contrasts (E_max vs M1): M2 (ΣT²) +0.014; **M2v (true smoothing) +0.001 [−0.150, +0.167]**; M3(0): −0.070 [−0.197, +0.004]; M3(0.05): −0.163; M3(0.10): −0.207; M3(0.20): −0.282 [−0.541, −0.060] (Holm-adjusted p = 0.08 each).

## 3. Claims withdrawn or reworded

* "Universal worker benefit / all 25 operators / Wilcoxon p = 6e-8 / t = −21.6": **withdrawn** (invalid dependence; contradicts the bootstrap SE).
* "Only 3.5 % throughput loss": reworded to "point estimate −3.5 %, 95 % CI −13.7 % to +7.3 %".
* "HAE drops by 8.33 pp": reworded to the two explicit definitions above, neither significant.
* "Definitive/rigorous proof that smoothing fails": reworded. Result: **M2 and the true variance-minimising baseline M2v give no detectable E_max benefit (CIs ±0.15–0.18)**.
* "Robust to buffer capacity, overheads, winsorization": these cannot move E_max by construction and are removed as evidence.
* "G8' PASS": the camera-offset check was **not** passed; the calibrated analysis is a documented, conditional choice (METHODOLOGY_NOTES §7 states that re-checking after fitting is circular).
* "Pigeonhole bootstrap resolves the clustering problem": reworded. It was validated for additive and pairwise-interaction DGPs calibrated to this study (99 % coverage, conservative), not proved in general.
* Mechanism text ("M3 disperses kinematically demanding tasks across stations"): marked as an untested conjecture.

## 4. Limitations that remain (not fixable with the existing data)

1. **Camera ≡ operator group** (19 operators on one camera, 22 on the other). Both mitigations above are partial; the small camera has only 9 operators and shows no effect. Only a re-recording with operators crossed over cameras, or a calibration independent of operator posture, removes this.
2. **Posture-only Kinect RULA** with fixed muscle/force/legs/twist terms; no validation against expert or marker-based RULA; the mean of an ordinal score; time-averaged intensity, not dose; no clinical meaning for −0.207 (0.73 crew-SD, about 0.5 SD of operator means). The negative duration-RULA association may be partly segmentation dilution (longer segments include more neutral frames), untested here because frame-level skeletons are not in the repository.
3. **Constructed line.** Recombining one-operator-does-everything lab trials assumes task posture/duration are separable from station, predecessor and handoff.
4. **Precedence learned from observed order** (3 irregular trials per partition; some Hasse edges are not technological). Results hold under six splits and 99 %/97 % DAGs, but not under a technologically specified DAG.
5. **Tiny held-out pools** (1–2 instances per operator×task, max 8). The held-out "truth" is noisy; inference is only over operators, which does capture this noise approximately (G7'-extended).
6. **Within-camera effect** on the larger camera has p = 0.07; on the smaller it is null/inconclusive.
7. The v4 analyses are post-hoc; only the v3 primary contrast is confirmatory.

## 5. Reproduce

```
python -X utf8 src/13_v4_partA_ablations.py      # ~7 min  -> results/stage8_v4/partA_per_crew.parquet
python -X utf8 src/13b_v4_partA2_shrinkE.py      # <1 min
python -X utf8 src/14_v4_partB_seeds_camera.py   # ~5 min on 10 cores -> partB_seeds, partC_within_camera
python -X utf8 src/15_v4_partD_crn_des.py        # <1 min -> partD_crn_throughput
python -X utf8 src/16_v4_partE_g7_extended.py    # ~2 min -> g7_extended.json
python -X utf8 src/17_v4_inference.py            # -> v4_inference.json
python -m pytest -q tests/test_v4tools.py
python -X utf8 tests/audit_v4_numbers.py
```

## 6. Code audit (after v5)
Verified independently: (1) **DP at full scale**: exhaustive enumeration of all 401,307 maps x 720 permutations for crews 0, 1, 500 reproduces M1, M2 and M3(0.10) objective values exactly (`tests/verify_dp_fullscale.py`); (2) **7,000 stored allocations** (1,000 crews x 7 methods): 0 violations of precedence, station occupancy, operator distinctness, recomputed T/E, ε-caps, monotonicity in ε, M1/M2 optimality; (3) **scoring chain**: RULA tables A/B/C match the published tables, joint-angle sign conventions derived by hand, 3,689 instances match the label files, split rule, durations, AL fractions and coverage flags; (4) **DES recursion** equals SimPy (0.0 difference); (5) my analytic evaluator reproduces the DES posture metric within 0.006.
**Defect found and fixed:** the v4 variance-smoothing baseline (M2v) was not exact (suboptimal on 2 of 8 crews). Replaced by a dense-τ scan with alternating polish (`tests/verify_m2v_fullscale.py`: 8/8 equal to full enumeration); all downstream numbers updated (M2v − M1 = +0.001 [−0.150, +0.167]; M3(0.10) − M2v = −0.208 [−0.429, −0.040]). Conclusion unchanged.
**Not bugs but interpretation limits:** (a) the fixed muscle-use +1 assumption makes AL1 impossible (every instance has AL1 fraction 0; a perfectly neutral standing posture scores 3), so absolute "time at RULA ≥ 5" levels are inflated and only differences between methods are interpretable; (b) the neck angle carries the SDK HEAD-joint offset (+10° at quiet standing); (c) `tests/test_dp.py` is a script, not a pytest test (pytest collects 0 tests; run `python tests/test_dp.py`), its brute-force check is small-scale (8 ops, 3 stations); full-scale correctness rests on (1); (d) running pytest on the whole `tests/` directory fails because `split_dag_v3` reads `sys.argv[1]` at import; run test files one at a time; (e) the raw skeleton `.npz` files are not in the repository, so scoring could not be re-run from raw data here.

## 7. Measurement-robustness re-scoring from raw skeletons (v6; `src/21_v6_rescore.py`, `22_v6_measurement_analysis.py`, results in `results/stage9_measurement/`)
**Reproduction:** re-scoring all 217 trials from the raw skeletons (`e:/ieom/data/skeleton_npz`) with the v3 settings reproduces `operation_instances.csv` exactly (max abs diff 0.0, identical scorability flags). This verifies the whole scoring chain end to end.
**Variants (declared in the pre-declaration before running):** mu0 (muscle-use term 0), neck (SDK +10° neck offset removed), mean (mean of left/right instead of max), core (central 60% of segment), best (mu0+neck+mean). Same crews, split, DAG, eligibility.
**Declared criterion** (M3(0.10)−M1 held-out E_max negative with CI excluding 0 in base, mu0, neck, mean, best): **met in 4 of 5**. base −0.207 [−0.432, −0.039]; mu0 −0.153 [−0.304, −0.038]; neck −0.305 [−0.629, −0.075]; best −0.209 [−0.391, −0.054]; **mean −0.139 [−0.365, +0.048] (fails: CI includes 0)**; core −0.228 [−0.448, −0.049].
**What changes:** the muscle-use +1 assumption inflates the absolute level of time at RULA ≥ 5 (44% of instance time under v3 scoring vs about 10–14% under mu0/best, where AL1 then occurs 10–13% of the time). Absolute percentage-point gains shrink accordingly (M4(0.10): −7.0 pp base vs −2.3 pp best) while relative reductions stay similar; the M4 composite (E/5)^8 + dose/5 was not rescaled for the lower-RULA variants, so M4's E_max effects are weaker there (a scaling artefact, not retuned). Segment-boundary dilution is small (core mean RULA 4.47 vs 4.40).
