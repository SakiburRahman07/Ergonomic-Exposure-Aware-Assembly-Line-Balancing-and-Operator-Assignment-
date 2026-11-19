# AMENDED PROPOSAL v2 — IEOM Bangladesh 2026 (Paper 1)

**Title:** Ergonomic-Risk-Aware Assembly Line Balancing and Operator Assignment Using 3D Skeletal Analysis and Discrete-Event Simulation

**Supersedes:** `PROPOSAL_LOCKED.md` (kept unmodified for the record). Anything not mentioned here is inherited from it unchanged.
**Status:** DRAFT FOR APPROVAL. No scoring, optimization or SimPy code may be written until this is approved. The skeleton download (approved) is running in the background.
**Research question:** Can incorporating skeleton-derived posture risk into the assignment of assembly operations and operators reduce worst-station posture exposure without unacceptable loss of throughput, on the actual 17-operation precedence structure of the HA4M gear-train assembly?

---

## 1. Change log (what changed and why)

| # | Locked proposal | Amendment | Evidence / reason |
|---|---|---|---|
| C1 | 12 tasks, one per action class | **17 operations** (actions 2 and 3 three times each, action 11 twice) | All 217 trials contain exactly these 17 segments; 3,689 op segments + 435 transition segments = 4,124 = paper's annotation count. Repetition index always equals temporal order. |
| C2 | Chain precedence (modal order) | **Precedence DAG derived from all 217 trials** (section 3) | Modal order covers only 170/217 = 78.3% (< 80% gate G5 -> failed). 8 distinct orderings occur. |
| C3 | Contiguous partition of a chain: C(11,5) x 6! = 332,640 allocations | Precedence-feasible allocations: **1,075,032 x 720 = 774,023,040** (verified two ways, section 4) | New structure. Exact **dynamic programming** replaces full enumeration. |
| C4 | M2 = smoothness index | **M2 = minimize sum of squared station times** | The smoothness index is not station-additive (depends on the global max) so it cannot be solved exactly by the DP; sum-of-squares is additive. SI is still reported ex post. |
| C5 | Worse side of both arms, confidence >= medium | **Left and right scored independently**; worse side only where both valid; unilateral reported separately; **no neutral substitution anywhere** (section 5) | User decision 3; wrist/handtip confidence is only 59-73% on the non-working side in the one trial inspected. |
| C6 | Default values replace unscorable terms | **Removed.** Unscorable frames are excluded; coverage reported; sensitivity at confidence 0.67 vs 0.33 | User decision 3 and 4 of the clarifications. |
| C7 | Don't-care time unspecified | Transition segments kept **separate**; excluded from the primary cycle time; sensitivities defined (section 6) | 94% (409/435) are trial-boundary segments, not inter-operation transitions. |
| C8 | Crew bootstrap (200 random crews) | **Operator-level pigeonhole bootstrap** over a fixed crew sample (section 8) | Crews share operators; naive crew bootstrap understates variance. |
| C9 | Skeleton.zip ~500 MB | Per-frame skeletons from ownCloud (642,268 files), converted to compact npz (~225 MB) | Stage 0 finding. |
| C10 | Stop-gates G1-G6 | Updated gates G1'-G7' (section 10) | Reflects the above. |

Unchanged: HA4M as sole data source; no fatigue claim; no MediaPipe; posture-only RULA/REBA naming; constructed (simulated) line; effect sizes and CIs, no promised significance; paired M1/M2/M3 comparison; 10% productivity tolerance; one-command pipeline with config and fixed seeds; change control (section 13).

## 2. Data facts used (verified in Stage 0)

- 217 trials, 41 operators, 30 fps, 642,268 labelled frames. Labels contiguous from frame 0 in all trials.
- Operator trial counts: 3 (13 operators), 4 (5), 5 (1), 6 (20), 13 (1), 20 (1). All 41 have >= 3 complete trials.
- Operators stand at a table; Azure Kinect at 1.54 m height, tilted down 17 degrees, two laboratories/cameras. Skeleton: 32 joints, positions in mm in the IR-camera frame, confidence levels {0, 0.33, 0.67}.
- Pooled mean operation durations (s): 1:3.3, 2a-c:~2.2, 3a-c:~2.3, 4:5.0, 5:3.8, 6:3.3, 7:3.1, 8:5.4, **9:23.7 (sd 22.0, max 166)**, 10:7.0, 11a:6.6, 11b:5.9, 12:14.8. Sum of means ~95.6 s.

## 3. Task model: the operation precedence DAG

**Operations (17):** `1, 2a, 2b, 2c, 3a, 3b, 3c, 4, 5, 6, 7, 8, 9, 10, 11a, 11b, 12` (letters = repetition index 0, 1, 2 within an action).

**Derivation rule (fixed):** operation i precedes j (written i < j) iff i occurs before j in **all 217 trials** (observed order of start frames; segments never overlap). The relation is transitively reduced. No edge is added for any pair whose order varies in any trial.

**Result: 19 edges (transitive reduction), 95 precedence pairs in the closure, acyclic, 0 of 217 trials violate it** (including all 6 irregular trials):

```
1  -> 2a, 4
2a -> 2b, 3a          2b -> 2c, 3b          2c -> 3c
3a -> 3b              3b -> 3c
3c -> 9               4  -> 9
5  -> 6 -> 7 -> 8 -> 9
9  -> 10 -> 11a -> 11b -> 12
sources: 1, 5        sink: 12
```

Meaning: Block 1 (1-4) and Block 2 (5-8) are mutually independent, within Block 1 each bearing precedes its planet gear (2a<3a, 2b<3b, 2c<3c) and bearings/gears are internally ordered, op 4 is independent of 2/3, and everything from 9 on is a fixed chain. This is the physically interpretable partial order, not a chain.

**Sensitivity DAGs (reported, not primary):**
| Agreement threshold | closure pairs | Hasse edges | downsets | feasible task-station maps | trials violating |
|---|---|---|---|---|---|
| 100% (**primary**) | 95 | 19 | 110 | 1,075,032 | 0 |
| 99% | 104 | 19 | 75 | 422,057 | 3 |
| 97% (= 95%) | 133 | 18 | 21 | 8,827 | 6 |

Honest caveat: the primary DAG is permissive because 6 irregular trials (3 interleaved blocks, 2 Block-2-first, 1 other) remove the Block 1 -> Block 2 ordering. The 97% DAG shows how much conclusions depend on those 6 trials. Both are run (section 9).

Other task-model rules (fixed): operations are atomic (not split across stations); all 6 stations are non-empty; precedence means station(i) <= station(j) for i < j (same station allowed); no other constraints (no zoning, no positional limits).

## 4. Mathematical formulation

**Sets/indices:** operations A (|A| = 17), precedence relation P (closure of section 3), stations s = 1..6, crew W of 6 distinct operators (workers) drawn from the 41.

**Parameters (from TRAIN trials only):** t[w,a] = mean duration of worker w on operation a; r[w,a] = time-weighted mean posture risk (section 5); both defined only for eligible (w,a) pairs (section 5).

**Decision variables:** x: A -> {1..6} (station of each operation), y: {1..6} -> W bijection (worker at each station).

**Constraints:** x(i) <= x(j) for (i,j) in P; every station has >= 1 operation (x surjective); y bijective.

**Station quantities:** with S_s = x^-1(s):
- T_s = sum over a in S_s of t[y(s), a]  (station time)
- R_s = (sum over a in S_s of t[y(s),a] * r[y(s),a]) / T_s  (time-weighted mean risk at that station)
- C_max = max_s T_s ;  R_max = max_s R_s

**Methods:**
- **M1 (conventional):** minimize C_max. Ties: lexicographic on min sum T_s^2.
- **M2 (ergonomic-blind balance):** minimize sum_s T_s^2. Ties: lower C_max.
- **M3(eps) (ergonomic-aware):** minimize R_max subject to C_max <= (1+eps) * C_max(M1). Ties: lower C_max. Primary eps = 0.10; sweep eps in {0, 0.05, 0.10, 0.20}.
- Deterministic final tie-break (all methods): lexicographically smallest (x, y).

**Search-space size (corrected):**
- Precedence-feasible, surjective task-to-station maps: **1,075,032** (number of 6-step strictly increasing chains of order ideals from the empty set to A; 110 order ideals).
- Cross-validated independently by inclusion-exclusion over weak chains: **identical (1,075,032)**.
- Times 6! = 720 worker permutations = **774,023,040** total allocations per crew. Full enumeration (~774M per crew x hundreds of crews) is rejected as impractical.
- Original chain model for comparison: 332,640.

**Exact solution method: DP over (order ideal, set of used workers).** State (D, U): operations in D are assigned to the first |U| stations using workers U. Transition: choose a larger order ideal D' (strict superset) and an unused worker w; the station gets D' \ D. Because t and t*r are additive over operations, T_s = Wsum[w][D'] - Wsum[w][D] and the risk numerator likewise, so station cost is O(1) with precomputed prefix sums. Size: 110 ideals, 2,995 ideal pairs (D ⊂ D'), at most 2,995 x 192 = ~575k transitions per pass.
- M1: min-max DP. M2: additive DP (sum T_s^2). M3: min-max DP on R_s with the cap filter T_s <= (1+eps) C_max(M1) (cap applied per station), then a second pass minimizing C_max subject to R_max <= R_max* for the tie-break.
- **Verification (blocking tests):** (a) DP vs brute-force on small random instances (e.g. 8-operation sub-DAG, 3 stations, 3 workers, thousands of instances); (b) DP count of feasible allocations with unit costs reproduces 1,075,032 x 720; (c) M3(eps=infinity) equals the unconstrained min-R_max solution.

**Structural lower bound (a known property, not a surprise):** a station must contain operation 9 whose pooled mean duration (23.7 s) exceeds the ideal balanced load (95.6/6 = 15.9 s). So C_max is bounded below by operation 9's duration for the assigned operator in every allocation; expect M1 to isolate operation 9 on a station of its own or nearly so. The ergonomic trade-off therefore operates mainly through *who* does *what* on the other five stations. This is reported as a structural result and is checked numerically per crew.

## 5. Posture risk, missingness and side handling

Everything in locked section 4 stands (confidence filter, gap rule <= 5 frames, Savitzky-Golay ~0.3 s, vector-dot angles, posture-only RULA/REBA from the original tables, unit tests before real data) **except** the following amendments.

1. **No neutral substitution.** A required joint-frame is *valid* iff its confidence is 0.67 (primary) and its position is non-missing. An angle is computed only if all joints it needs are valid. A component with an invalid angle makes that side-frame **unscorable**; it is never replaced by a default value. The fixed assumptions in locked section 4 (muscle use, force, coupling, wrist twist = 1) remain only for terms that are *not observable by design*; they are listed as assumptions, not as imputations, and the muscle-use/force variants are sensitivity-tested.
2. **Left and right scored independently.** RULA Group A (arm side-specific) is computed per side; Group B (neck, trunk, legs) is shared. Output per frame: score_L, score_R (each possibly unscorable).
3. **Bilateral rule:** frame risk r = max(score_L, score_R) **only when both are scorable**. Frames with exactly one scorable side form a **separate unilateral stream** reported alongside, never merged into r. Dominance is **not** inferred from confidence values.
4. **Coverage reporting:** per joint, per side, per operator and per operation: % frames valid, % bilateral, % unilateral, % unscorable. Reported as a table before any optimization.
5. **Eligibility (fixed rule):** an operation instance has a defined risk iff >= 50% of its frames are bilaterally scorable. t[w,a] is always defined (labels); r[w,a] is defined iff >= 1 train instance has a defined risk. An operator is **eligible** for the primary crew pool iff r[w,a] is defined for all 17 operations. If fewer than 12 operators are eligible, **stop and report** (gate G4').
6. **Sensitivity (reported next to primary):** confidence threshold 0.33 vs 0.67; coverage threshold 30% / 50% / 70%; "any-valid-side" risk (max over scorable sides, unilateral allowed) as a labelled alternative; muscle-use/force assumption variants.
7. **Gravity reference:** the camera is tilted 17 degrees and skeleton positions are in the sensor frame. Trunk/neck absolute angles need a gravity correction (rotate by the documented tilt); two labs/cameras may differ. This is a Stage 2 specification item with a unit test; flagged here so it is not discovered late.

## 6. Transition ("don't-care") segments

Facts: 435 segments = **194 leading** (before the first operation), **215 trailing** (after operation 12), **26 interior** (between operations, none adjacent to another transition). Mean 1.53 s (sd 1.10, median 1.20, p90 3.03, max 6.00); 664 s total = **3.1% of labelled time**. 24 trials have 1 segment, 172 have 2, 21 have 3 or more. The 26 interior ones sit mostly at 4->5 (6), 3c->4 (3), 8->9 (3). The 215 trailing segments all follow operation 12.

Decisions:
- **Primary:** transition time is **excluded** from station times and simulated cycle time. Leading segments are pre-start and always excluded.
- **Sensitivity S-T1 (trailing = end-of-cycle handling):** add the empirical trailing durations (215 values, sampled with replacement) to the station that performs operation 12. Interpretation (product handover/unloading) is an assumption, labelled as such.
- **Sensitivity S-T2 (interior):** attach the 26 interior durations to the preceding operation with their empirical frequency (26 / 3,689 per operation occurrence).
- **Never** classified as machine setup. Reported effect of S-T1/S-T2 on throughput and on M3-vs-M1 differences.

## 7. Simulation (SimPy)

As locked section 6, with: 17 operations grouped into 6 stations per allocation; service time = sum of durations sampled with replacement from the operator's **held-out** trials for each of the station's operations (operation instances sampled independently; correlation between operations within a trial is ignored and stated as a limitation, with a sensitivity variant that samples a whole held-out trial's vector); buffer B = 2 (sensitivity {1, 2, 5}); 2,000 jobs after 200 warm-up; 20 replications per crew-method (30 if time allows); fixed seeds. Metrics: throughput, mean WIP, utilization, bottleneck frequency, and **held-out** R_max and fraction of time at RULA >= 5 (from held-out trials' risk, not the optimization inputs).

Train/held-out split: per operator, by trial, stratified so every operator has >= 1 held-out and >= 2 train trials (operators with 3 trials get 2/1), fixed seed; alternative splits (5 repeats) as sensitivity.

## 8. Statistical design

- **Sample of crews:** 300 crews of 6 distinct operators drawn once at random (seeded) from the eligible pool, fixed for all methods. Each crew is solved and simulated under M1, M2, M3(eps).
- **Paired outcomes per crew c:** Delta_R = R_max(M3) - R_max(M1) (held-out), Delta_X = throughput(M3) - throughput(M1), the same for M2, plus the eps-sweep.
- **Primary estimand:** the mean paired difference over the population of 6-operator crews from the eligible operator pool.
- **Dependence-aware inference (pigeonhole / operator-cluster bootstrap, Owen 2007):** each bootstrap replicate draws the eligible operators with replacement (multiplicity m_o); crew c receives weight w_c = product of m_o over its 6 members (0 if any member absent); replicate statistic = sum(w_c Delta_c) / sum(w_c). **B = 2,000** replicates, 95% percentile CI. This respects the shared-operator dependence because operators, not crews, are the resampled units. Crew outcomes are computed once, so cost is only the DP and SimPy runs.
- **Supplementary:** Wilcoxon signed-rank on per-operator averaged differences (operator-level), with the caveat stated. No p-value is a headline. No significance promised.
- **Exploratory association (not causal, not fatigue):** log(duration) ~ within-operation-centred risk + operation (fixed) + (1 | operator).
- **Never** treat frames or crews as independent; the effective sample is operators (n eligible <= 41).

## 9. Experimental matrix

| Block | Variation |
|---|---|
| Primary | 100% DAG; conf 0.67; coverage 50%; eps 0.10; B=2; transition excluded; split seed 0 |
| Methods | M1, M2, M3(eps in {0, 0.05, 0.10, 0.20}); Pareto curve C_max vs R_max |
| DAG sensitivity | 99%, 97% DAGs |
| Measurement sensitivity | conf 0.33; coverage 30/70%; any-valid-side; assumption variants |
| Simulation sensitivity | B in {1,2,5}; transitions S-T1/S-T2; whole-trial sampling; 5 alternative splits |
| Outlier policy | None removed (op 9 has a heavy tail, max 166 s); sensitivity with 99th-percentile winsorization |

## 10. Gates (updated)

| Gate | Condition | If it fails |
|---|---|---|
| G1' | All 217 npz built; frames present = label rows; manifest verified | Retry; if a trial cannot be obtained, **stop and report** (no silent drop) |
| G2' | Labels, 17-op structure per trial | Passed (Stage 0) |
| G3' | DAG acyclic, 0 violations, count cross-checked | Passed (Stage 0) |
| G4' | Joint/side coverage report; >= 12 eligible operators (section 5) | **Stop and report** with the coverage table |
| G5' | Scoring unit tests pass before real data | Blocks |
| G6' | DP verification tests pass (section 4) | Blocks |
| G7' | Operator-bootstrap code validated on simulated data with known truth | Blocks |

## 11. Pipeline layout (changes only)

```
src/00_download_skeletons.py   resumable download -> data/skeleton_npz (DONE/RUNNING)
src/01_load.py                 load npz + labels; gates G1', coverage tables
src/02_preprocess.py           confidence valid-mask, gap rule, smoothing
src/03_angles.py  04_scoring.py  per-side angles, RULA/REBA (no imputation)
src/05_segment.py              17-op instance table (duration, risk, coverage), train/held-out split
src/05b_dag.py                 DAG from labels (rule of section 3) + checks
src/06_optimize.py             DP for M1, M2, M3(eps); tests vs brute force
src/07_simulate.py             SimPy
src/08_analyze.py              operator-level bootstrap, sensitivities, tables, figures
run_all.py                     01..08 in order; config.yaml; fixed seeds; resumable
```

## 12. Schedule (today 2026-11-18; internal submit target 11-28; verify the 11-30 deadline on the IEOM site)

| Date | Work | Checkpoint |
|---|---|---|
| 11-18 (today) | Amendment; download launched (~4-5 h at observed ~39 files/s with 3 shards) | You approve this document |
| 11-19 | Download verified (G1'); 01_load, 02_preprocess, 03/04 angles + scoring + unit tests (G5') | |
| 11-20 | Coverage/missingness report; eligibility (G4') | **Report to you before continuing** |
| 11-21 | 05_segment, risk tables, train/held-out, association model | |
| 11-22 | 06_optimize (DP) + verification tests (G6') | |
| 11-23 | 07_simulate + first end-to-end run on 30 crews | |
| 11-24 | Full run (300 crews), bootstrap code validated (G7') | |
| 11-25 | Sensitivities, figures, tables | |
| 11-26 to 11-28 | Paper in IEOM template; internal submit 11-28 | |
| 11-29, 11-30 | Buffer | |

**Pre-declared cut order if behind on 11-24 (cut from the top, nothing else):** (1) 5 alternative splits -> 2, (2) whole-trial-sampling variant, (3) winsorization, (4) coverage 30/70%, (5) replications 20 -> 10. The primary analysis, DAG sensitivities, eps sweep and the operator bootstrap are never cut.

## 13. Change control

As in the locked proposal: bug fixes, plotting and wording are free; any change to a metric, method, objective, split, crew count, threshold or exclusion rule requires a written amendment (a new `PROPOSAL_AMENDED_vN.md`) approved by the user. Stop gates halt the project and are reported, never worked around. Defaults I chose and you may veto at approval: coverage 50%, 300 crews, B = 2,000, 20 replications, buffer 2, 99% winsorization sensitivity.

## 14. Limitations stated up front in the paper

Posture-only scoring (force/load/coupling assumptions); Kinect noise, especially wrist/neck and non-working-side joints; constructed line from lab trials of one product (no real inter-station dependencies or factory improvement claims); precedence derived from one product's instructed assembly (one variation: the 6 irregular trials); operators have 3-20 trials, so per-operator means are noisy; independence assumptions inside the simulation; an association between risk and duration is not causal and does not measure fatigue.
