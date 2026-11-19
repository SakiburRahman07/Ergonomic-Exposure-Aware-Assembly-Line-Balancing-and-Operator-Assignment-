# AMENDED PROPOSAL v3 — IEOM Bangladesh 2026 (Paper 1)

**Title:** Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment Using 3D Skeletal Analysis and Discrete-Event Simulation

**Supersedes:** `PROPOSAL_AMENDED_v2.md` (kept unmodified). `PROPOSAL_LOCKED.md` is also unmodified. Anything not tagged `[v3-n]` is carried over from v2 unchanged.
**Status:** DRAFT FOR APPROVAL. No scoring, optimization or SimPy code is written until approved. The skeleton download (approved earlier) continues in the background.
**Research question:** Can incorporating skeleton-derived posture exposure into the assignment of assembly operations and operators reduce worst-station RULA exposure without unacceptable loss of throughput, on the precedence structure of the HA4M gear-train assembly?

---

## 0. v3 change log (only these five corrections were made)

| Tag | v2 | v3 | Why |
|---|---|---|---|
| v3-1 | Primary DAG from all 217 trials | **Primary DAG from TRAIN trials only** (per-operator split, seed 0). Violations measured on held-out trials. All-217 DAG kept as descriptive/sensitivity. Counts recomputed and cross-verified. | The all-217 DAG used held-out information, so held-out evaluation was not independent. |
| v3-2 | "Risk"; RULA and REBA both referred to; fraction RULA >= 5 | **RULA primary; REBA separate secondary only; never combined.** Primary metric defined as time-weighted mean RULA = an exposure proxy. Time per RULA action level and a high-action-level exposure measure reported separately. | RULA/REBA scales are not interchangeable; "risk" overstated what is measured. |
| v3-3 | "Operation 9 forces M1 to isolate it" | Operation 9 is a *potential* bottleneck; the real lower bound is operator- and crew-dependent and is **computed per crew**. | Evidence below: operator means for op 9 range 8.9-89.4 s. |
| v3-4 | Bootstrap described; G7' generic | **Zero-denominator replicates counted and reported, positively weighted crews reported per replicate, CI coverage validated on simulated data with known operator dependence and known effect.** Validation already prototyped: it exposes a problem with 300 crews (see A1). | User item 4 |
| v3-5 | "Gravity correction is a Stage 2 item" | **Full specification**: coordinate convention, axis, sign, matrix, synthetic unit tests, data-based gate G8', roll flagged (not assumed). | User item 5 |

**Not changed (and not changed without approval):** objectives M1/M2/M3, eps = 0.10 and the eps sweep, coverage threshold 50%, B = 2,000 bootstrap replicates, simulation parameters (buffer 2, 2,000 jobs, 200 warm-up, 20 replications), crew count 300 *(see approval request A1)*, split fraction concept, schedule.

**Approval requests raised by this version:** A1 (crew count/replications), A2 (concretized held-out fraction). See section 12.

## 1. Data facts used (verified in Stage 0; unchanged)

- 217 trials, 41 operators, 30 fps, 642,268 labelled frames; labels contiguous from frame 0.
- Trials per operator: 3 (13 operators), 4 (5), 5 (1), 6 (20), 13 (1), 20 (1).
- Operators stand at a table; Azure Kinect at 1.54 m, tilted down 17 degrees; two laboratories/cameras (serials 000124702712 and 000099302712). Skeleton: 32 joints, mm, sensor frame, confidence {0, 0.33, 0.67}.
- 17 operations per trial (actions 2 and 3 three times, action 11 twice); 435 transition segments (194 leading, 215 trailing, 26 interior).
- Pooled mean operation durations (s): 1:3.3, 2a-c:~2.2, 3a-c:~2.3, 4:5.0, 5:3.8, 6:3.3, 7:3.1, 8:5.4, 9:23.7 (pooled **median 17.2**, p90 42.9, max 166), 10:7.0, 11a:6.6, 11b:5.9, 12:14.8.

## 2. Operations and the train/held-out split [v3-1]

Operations (17): `1, 2a, 2b, 2c, 3a, 3b, 3c, 4, 5, 6, 7, 8, 9, 10, 11a, 11b, 12`.

**Split rule (fixed, deterministic; code: `stage0/scripts/split_dag_v3.py`):** for each operator u in ascending order, sort its trials by ID, draw a permutation with `numpy.random.default_rng([seed, u])`, assign the first `max(1, floor(0.4 * n_trials))` trials of the permutation to **held-out**, the rest to **train**. Every operator keeps >= 2 train trials (asserted). Primary seed = 0; alternative seeds 1-5 are sensitivities. Seed 0 is the seed specified in v2; it was **not** chosen after looking at results (and turns out to be on the restrictive side, see below).

Primary split: **144 train, 73 held-out trials**. Held-out trials per operator: 1 (18 operators), 2 (21 operators), 5 (1 operator), 8 (1 operator).

All task-model derivation uses **train trials of all 41 operators** (labels only; independent of posture scoring, coverage and eligibility, so it can be frozen now).

## 3. Task model: train-derived precedence DAG [v3-1]

**Rule (fixed):** operation i precedes j iff i occurs before j in **all train trials**; transitive reduction; no edge for any pair whose order varies in any train trial.

**Primary DAG (seed 0, 144 train trials): 22 Hasse edges, 109 precedence pairs in the closure, acyclic, 75 order ideals.**
```
1  -> 2a, 5            2a -> 2b, 3a, 4        2b -> 2c, 3b, 7        2c -> 3c
3a -> 3b, 7            3b -> 3c               3c -> 8                4  -> 9
5  -> 6 -> 7 -> 8 -> 9 -> 10 -> 11a -> 11b -> 12
sources: 1 ; sink: 12
```
Some edges (1->5, 2a->4, 2b->7, 3a->7, 3c->8 ...) hold in all 144 train trials but are **not** structural; they exist because the train sample happens to contain few of the 6 irregular trials (3 irregular trials are in train, 3 in held-out). That is exactly the information-leakage-free behaviour the correction asks for: the optimizer sees only what training data supports, and the cost is reported on held-out trials.

**Held-out evaluation of the primary DAG (reported in the paper, not used for fitting):**
- 3 of 73 held-out trials (4.1%) violate at least one closure pair: IDU001V020 (14 pairs), IDU016V006 (13), IDU012V005 (6); 33 violated pair-checks of 73 x 109 = 7,957 (0.41%).
- For each held-out trial the violated pairs are listed in an appendix table.

**Sensitivity table (all use the same rule; counts cross-verified two ways):**

| DAG | trials used | closure pairs | Hasse edges | order ideals | feasible task-station maps | x720 operator perms | held-out trials violating |
|---|---|---|---|---|---|---|---|
| **Train, seed 0, 100% (primary)** | 144 | 109 | 22 | 75 | **401,307** | **288,941,040** | 3 / 73 |
| Train, seed 0, 99% | 144 | 128 | 20 | 27 | 22,425 | 16,146,000 | 3 / 73 |
| Train, seed 0, 97% | 144 | 133 | 18 | 21 | 8,827 | 6,355,440 | 3 / 73 |
| Train, seed 1, 100% | 144 | 97 | 19 | 90 | 720,552 | 518,797,440 | 2 / 73 |
| Train, seed 2, 100% | 144 | 95 | 19 | 110 | 1,075,032 | 774,023,040 | 0 / 73 |
| Train, seed 3, 100% | 144 | 95 | 19 | 110 | 1,075,032 | 774,023,040 | 0 / 73 |
| Train, seed 4, 100% | 144 | 95 | 19 | 110 | 1,075,032 | 774,023,040 | 0 / 73 |
| Train, seed 5, 100% | 144 | 96 | 19 | 105 | 966,252 | 695,701,440 | 1 / 73 |
| All-217, 100% (descriptive structure) | 217 | 95 | 19 | 110 | 1,075,032 | 774,023,040 | n/a (uses all trials) |

**Role of the all-217 DAG:** descriptive structural analysis (what the order structure of the product is) and a labelled sensitivity. It is **not** the primary optimization constraint. The all-217 DAG edge list is in v2 section 3.

Other task-model rules (unchanged): operations atomic; all 6 stations non-empty; precedence means station(i) <= station(j) for i < j; no other constraints.

## 4. Mathematical formulation [v3-1, v3-2]

**Sets/indices:** operations A (17), precedence relation P = closure of the primary train-derived DAG, stations s = 1..6, crew W of 6 distinct operators from the eligible pool.

**Parameters (TRAIN trials only):**
- t[w,a] = mean duration of worker w on operation a.
- **E[w,a] = RULA exposure score**: mean RULA grand score over all scorable frames of the operation, pooled over w's train instances with a defined score (each frame carries equal time, so this is a time-weighted mean). Defined only for eligible (w,a) pairs (section 5).

**Decision variables:** x: A -> {1..6}; y: {1..6} -> W bijection.

**Constraints:** x(i) <= x(j) for (i,j) in P; x surjective; y bijective.

**Station quantities:** S_s = x^-1(s):
- T_s = sum over a in S_s of t[y(s), a]
- **E_s = (sum over a in S_s of t[y(s),a] * E[y(s),a]) / T_s**  (duration-weighted mean RULA exposure score at station s)
- C_max = max_s T_s ;  **E_max = max_s E_s**

**Methods (unchanged apart from naming E for the former R):**
- M1: minimize C_max (ties: min sum T_s^2).
- M2: minimize sum_s T_s^2 (ties: lower C_max).
- M3(eps): minimize E_max subject to C_max <= (1+eps) * C_max(M1); ties: lower C_max. Primary eps = 0.10; sweep {0, 0.05, 0.10, 0.20}.
- Final tie-break: lexicographically smallest (x, y).

**Interpretation of the primary metric [v3-2]:** E_max is the worst station's time-weighted mean **RULA grand score** (scale 1-7). It is an **exposure proxy** derived from posture alone. It is **not** a quantitative injury-risk measure, not a dose-response quantity, and RULA's grand score is ordinal: averaging it is a convention adopted for tractable optimization, and the paper says so. Nothing in this study measures injuries, fatigue or workload beyond posture.

**Search space and solver (primary DAG):**
- Feasible surjective task-to-station maps: **401,307** = number of strictly increasing 6-step chains of order ideals from the empty set to A (75 ideals). **Independently cross-verified** by inclusion-exclusion over weak chains (identical, 401,307).
- x 720 worker permutations = **288,941,040** allocations per crew. Full enumeration is rejected.
- **Exact DP over (order ideal, set of used workers):** 75 ideals, **1,659** ideal pairs (D strict subset of D'), at most 1,659 x 192 = 318,528 transitions per pass. t and t*E are additive over operations, so T_s and the exposure numerator are prefix-sum differences.
- M1: min-max DP. M2: additive DP. M3: min-max DP on E_s with the per-station cap T_s <= (1+eps) C_max(M1), then a second pass minimizing C_max subject to E_max <= E_max*.
- **Blocking verification tests:** (a) DP vs brute force on small random instances (8-operation sub-DAG, 3 stations, 3 workers, thousands of instances); (b) DP allocation count with unit costs reproduces 401,307 x 720 on the primary DAG and the table values on the other DAGs; (c) M3(eps = infinity) equals the unconstrained min-E_max solution.

**Operation 9 and the bottleneck [v3-3]:**
The pooled mean of operation 9 (23.7 s) exceeds the ideal balanced load (about 16.6 s per station for the median operator, 95.6/6 for pooled means), which makes it a **potential** bottleneck. It does **not** by itself force any particular allocation. Evidence (train means, 41 operators): operation 9 per-operator mean ranges **8.9 to 89.4 s** (quartiles 14.1 / 22.1 / 28.2); the pooled mean is inflated by a heavy tail (pooled median 17.2 s, p90 42.9 s, max 166 s). The achievable C_max depends on **which operators are in the crew**, because a crew can place operation 9 with its fastest member and use the others for the remaining operations.
Per-crew lower bounds, computed and reported for every crew (not assumed):
- LB1 = max over a of ( min over crew members w of t[w,a] )  (every operation must be done by someone);
- LB2 = (sum over a of min over w of t[w,a]) / 6.
Reported: C_max(M1) / max(LB1, LB2), the fraction of crews in which operation 9 is the binding operation, and the fraction of crews whose M1 allocation places operation 9 alone on a station (empirical, not presumed). Preliminary check on 2,000 random crews (train means): LB1 median 12.0 s (p5 9.3, p95 17.4), LB2 median 9.8 s; LB1 > LB2 in 98% of crews and operation 9 is the binding LB1 operation in about **50%** of crews, i.e. it is a frequent but not universal bottleneck.

## 5. Posture exposure: RULA primary, REBA secondary, missingness [v3-2]

Carried over from v2 (unchanged): confidence valid-mask (0.67 primary), gap rule <= 5 frames, Savitzky-Golay ~0.3 s, vector-dot-product angles, posture-only scoring with original tables (McAtamney & Corlett 1993; Hignett & McAtamney 2000), unit tests before real data, **no neutral substitution**, left and right scored independently, bilateral rule (worse side only when both scorable; unilateral stream reported separately; no dominance inferred), coverage reporting, eligibility rule (>= 50% bilaterally scorable frames per instance; operator eligible only if E[w,a] is defined for all 17 operations; stop if < 12 eligible), sensitivities (confidence 0.33; coverage 30/70%; any-valid-side; assumption variants).

New in v3:

1. **RULA is the sole scoring system used for optimization and for every primary result.** The only RULA quantity entering M1-M3 is E[w,a] (section 4).
2. **REBA is a separate, secondary, descriptive analysis**, conducted **only if** (i) REBA unit tests against hand-computed cases from the published REBA tables pass and (ii) its scorable-frame coverage meets the same eligibility definitions. Otherwise REBA is omitted and the paper states why. When reported: per-operation mean REBA, time in each **REBA** action level, and the REBA values of the allocations that were optimized on RULA (evaluation only, never an objective). RULA and REBA numerical scores are **never added, averaged, merged, compared on one axis, or thresholded with each other's cut-offs.** The only RULA-REBA relationship reported is a rank correlation (Spearman) between per-operation-instance means, labelled as such.
3. **Action levels reported separately for each system, with that system's own cut-offs:**
   - RULA grand score -> action level: 1-2 level 1 (acceptable); 3-4 level 2 (investigate, change may be needed); 5-6 level 3 (investigate and change soon); 7 level 4 (investigate and change immediately).
   - REBA score -> level: 1 negligible; 2-3 low; 4-7 medium; 8-10 high; 11-15 very high.
4. **Reported exposure measures (RULA), each of them separately from E_max, per operator, operation, station and allocation:**
   - fraction of scorable time in each of RULA action levels 1, 2, 3, 4;
   - **High-action-level exposure (HAE) = fraction of scorable time with RULA grand score >= 5 (action levels 3 and 4)**, and the level-4 fraction (score 7).
   These replace the v2 phrase "fraction of time at RULA >= 5" and are computed on **held-out** trials for evaluation. HAE is an evaluation outcome, not an optimization objective (see U4).
5. The word "risk" is replaced by "RULA exposure" (or "posture exposure") in the paper. A frame's RULA score describes a posture's action level; it is not a probability of injury.

## 5b. Gravity correction for the camera tilt [v3-5]

**Why it matters:** Azure Kinect skeleton positions are expressed in the depth (IR) camera frame. The camera is pitched down, so any metric defined against vertical (absolute trunk flexion and the trunk angle used by RULA/REBA) is biased unless the tilt is removed. Relative joint angles (e.g. elbow flexion from three joints) are rotation-invariant and need no correction.

**Coordinate conventions:**
- Sensor frame c: x right (as seen from the camera), y **down**, z **forward** (away from the camera, along the optical axis). Right-handed.
- World frame w: x right (camera's right), y **up**, z **toward the camera**. Right-handed. The operator **faces the camera**, so **forward lean = toward the camera = +z_w**.
- alpha = **+17 degrees = camera pitched down** (optical axis 17 degrees below horizontal) about the sensor x axis, as stated in the dataset paper (Fig. 2b: h = 1.54 m, d = 1.78 m, tilt 17 degrees).

**Transformation:** v_w = R(alpha) v_c with R(alpha) = Rx(180 degrees - alpha):

```
        | 1      0         0      |       alpha = 17 deg:   | 1     0         0       |
R(a) =  | 0   -cos a    -sin a    |                         | 0  -0.95630  -0.29237   |
        | 0    sin a    -cos a    |                         | 0   0.29237  -0.95630   |
```
R is orthonormal with det = +1 (proper rotation); R^-1 = R^T. Check: the world-up vector in sensor coordinates is (0, -cos a, -sin a) and maps to (0, 1, 0).

**Derived angles (for v = joint_a - joint_b in world frame):**
- trunk flexion (forward positive) = atan2(+v_z, v_y) for v = neck - pelvis; backward lean is negative.
- trunk lateral bend = atan2(v_x, v_y) (positive toward the camera's right = the operator's **left**).
- Left/right anatomical labels follow the SDK joint names (operator's own side); the lateral-bend sign is the camera's side. Documented, and the sign is applied consistently.

**Synthetic-vector unit tests (blocking, before real data; tolerance 1e-9 for matrix identities, 1e-6 degrees for angles):**
1. R(a)^T R(a) = I and det R = +1 for a in {0, 11, 17, 23}.
2. World-up (0, -cos a, -sin a) maps to (0, 1, 0); the world forward-horizontal direction in sensor coordinates, (0, -sin a, cos a), maps to (0, 0, -1) (away from camera).
3. **Upright:** build the world skeleton pelvis (0,0,0), neck (0,500,0); convert to sensor frame with R^T (alpha = 17); forward transform returns flexion 0 and lateral 0.
4. **Tilted/flexed:** neck = (0, 500 cos 30, 500 sin 30) (30 degrees toward the camera) in world -> sensor via R^T -> back gives flexion **+30**; the mirrored case gives **-30**; the same with 15 degrees lateral gives lateral +15 and flexion 0.
5. **Sign discrimination:** applying R(-17) or R(0) to the test-3 sensor-frame vectors must produce a flexion error of about 34 and 17 degrees respectively, i.e. the test **fails** for a wrong sign or a missing correction.
6. **Rotation invariance:** an elbow/knee-type angle from three random joints is unchanged by R (1e-9).
7. A person leaning forward 20 degrees with alpha = 17 appears in the sensor frame with a spine pitch of 37 degrees from the sensor -y axis toward -z; the forward transform returns +20.

**Evidence from downloaded data (preliminary, 10 trials: 9 on camera 000124702712, 1 on 000099302712):** neck-minus-pelvis in the leading (pre-start, standing) frames, flexion by tested alpha: alpha = 0 gives +18 to +26 degrees at rest (implausible for quiet standing); alpha = 11 gives +7 to +15; **alpha = 17 gives +1 to +9** (plausible neutral standing); alpha = 23 gives -5 to +3. During work at alpha = 17 the median forward lean is +11 to +20 degrees (plausible for working over a table). The correction is clearly needed and 17 degrees is consistent with the data. Code and output: `stage0/scripts/gravity_check_v3.py`, `stage0/gravity_check_v3_report.txt`.

**What is NOT established (flagged, not assumed):**
- **Roll is unknown.** The median lateral bend at alpha = 17 is a systematic **+5 to +9 degrees** (camera 000124702712: 4.8-6.5; camera 000099302712: 9.0, one trial) at rest and during work. This is consistent with a camera roll or a skeleton-definition asymmetry. The transformation above corrects **pitch only**. Therefore **all metrics that depend on the lateral gravity direction (trunk side-bend and the RULA/REBA "trunk side-bent" adjustment) are flagged as roll-uncorrected**, reported with a sensitivity over +-6 degrees, and no roll value is assumed.
- Whether the 17-degree tilt refers to the device housing or to the IR sensor axis, and whether the manufacturer's documented ~6-degree offset between the depth and colour cameras applies, is not documented in the dataset. This is why the data gate G8' below exists and why alpha in {11, 17, 23} is run as a sensitivity for every gravity-dependent output.
- The tilt may differ between the two laboratories.

**Gate G8' (new):** after the download completes, per camera serial, take the median **leading-segment** (pre-start standing) trunk flexion at alpha = 17 over trials. Pass iff each camera's median lies within +-10 degrees of vertical and the two cameras differ by <= 6 degrees. The thresholds are set a priori from quiet-standing plausibility and the documented depth-colour offset scale; the preliminary 10 trials informed only the feasibility of the check. **If a camera fails:** its absolute-trunk-angle outputs are flagged; the trunk score is treated as unscorable for those trials (never replaced by a default); eligibility and the stop rule (G4') then apply. Gravity-independent quantities are unaffected.
Joint-index mapping used (PELVIS = 0, NECK = 3, standard Azure Kinect body-tracking order) must be confirmed against the dataset paper's Fig. 6 before scoring (U11).

## 6. Transition ("don't-care") segments (unchanged from v2)

Facts: 435 segments = 194 leading, 215 trailing, 26 interior; 3.1% of labelled time; mean 1.53 s (sd 1.10, median 1.20, p90 3.03, max 6.00). **Primary:** excluded from station and cycle time. **S-T1:** trailing durations (215, sampled with replacement) added to the station performing operation 12, labelled as an assumption (end-of-cycle handling). **S-T2:** the 26 interior durations attached to the preceding operation at their empirical frequency (26 / 3,689). Never classified as machine setup.

## 7. Simulation (SimPy) and split (unchanged except the E rename)

17 operations grouped into 6 stations per allocation; service time = sum of durations sampled with replacement from the operator's **held-out** durations for each of the station's operations (independent per operation instance; whole-trial vector sampling as a sensitivity); buffer B = 2 (sensitivity {1, 2, 5}); 2,000 jobs after 200 warm-up; 20 replications per crew-method; fixed seeds. Metrics: throughput, mean WIP, utilization, bottleneck frequency, and **held-out** E_max, the **held-out RULA action-level time distribution and HAE** (section 5), per allocation. Split rule: section 2 (alternative seeds 1-5 as sensitivity).

## 8. Statistical design [v3-4]

- **Crews:** 300 crews of 6 distinct operators drawn once at random (seeded) from the eligible pool, fixed across methods *(see A1: 300 is expected to fail the validation criteria below; a change to 1,000 is requested for approval)*.
- **Paired outcomes per crew c:** Delta_E = E_max(M3) - E_max(M1) (held-out), Delta_X = throughput(M3) - throughput(M1), the same for M2, plus the eps sweep, HAE and action-level time differences.
- **Estimand:** the mean paired difference over the superpopulation of 6-operator crews from operators like those in the eligible pool (operators are treated as a sample of operators).
- **Operator-level pigeonhole bootstrap (Owen 2007):** each replicate draws the n eligible operators with replacement (multiplicities m_o); crew c gets weight w_c = product over its 6 members of m_o; replicate statistic = sum(w_c Delta_c) / sum(w_c); B = 2,000; 95% percentile CI.
- **Zero-denominator and sparsity handling (explicit, nothing discarded silently):**
  - For **every** replicate the log stores: sum of weights, **number of positively weighted crews**, effective sample size (sum w)^2 / sum w^2, and a **degenerate flag** (sum of weights = 0).
  - A degenerate replicate has statistic = NaN. It is **kept in the log**, excluded from the percentile computation, and the paper reports the count (n_degenerate / B) next to every CI.
  - The distribution of positively weighted crews and of ESS across replicates (min, 5th percentile, median) is reported next to every CI.
  - **Hard criteria (checked at the approved crew count and eligible n):** n_degenerate / B <= 1% **and** median positively weighted crews >= 30. If violated: **stop and report; no CI is published and no silent remedy is applied.**
- **Supplementary:** Wilcoxon signed-rank on per-operator averaged differences (operator level), with the caveat stated. No p-value is a headline.
- **Exploratory association (not causal):** log(duration) ~ within-operation-centred RULA exposure + operation (fixed) + (1 | operator).
- Frames and crews are never treated as independent.

**Validation of the bootstrap on simulated data with known dependence and known effect (gate G7', blocking):**
- Data-generating process: operator effects a_o ~ N(0, s_a^2) drawn fresh per dataset; crew outcome Delta_c = mu + sum over the 6 members of a_o + e_c, e_c ~ N(0, s_e^2); truth = mu (known). Crews are random 6-subsets, as in the real design.
- Grid: n operators in {20, 30, 41} (to cover the eligible-pool size we may actually get), the approved crew count, s_a in {0.15, 0.3, 0.5}, s_e in {0.25, 0.5}, **1,000 synthetic datasets per cell**, B = 2,000.
- Reported per cell: coverage of the 95% CI (Monte-Carlo SE about 0.007), mean width, n_degenerate, positively weighted crews and ESS; and, as a contrast, the **naive crew bootstrap** (expected to under-cover badly).
- **Pass criterion:** coverage >= 0.93 in the cell matching the actual eligible n (and the cells within +-10 operators), and the hard criteria above. If it fails: stop and report; remedies (more crews, a studentized bootstrap) require an amendment.
- Limitation: the simulated dependence is additive operator effects; operator x operation interactions and pair effects are not covered (U10).

**Prototype result already obtained (300 datasets per cell, B = 1,000, s_a = 0.3, s_e = 0.5; code `stage0/scripts/bootstrap_check_v3.py`, output `stage0/bootstrap_check_v3_report.txt`):**

| n operators | crews | pigeonhole coverage | naive crew-bootstrap coverage | positively weighted crews: median (p5) | ESS median | degenerate replicates |
|---|---|---|---|---|---|---|
| 41 | 300 | 0.983 | 0.243 | 16 (5) | 8.0 | 215 / 300,000 |
| 41 | 1,000 | 0.950 | 0.130 | 53 (20) | 23.4 | 1 / 300,000 |
| 41 | 3,000 | 0.923 | 0.080 | 157 (62) | 65.4 | 0 |
| 30 | 300 | 0.987 | 0.207 | 14 (4) | 8.0 | 761 / 300,000 |
| 30 | 1,000 | 0.930 | 0.130 | 48 (14) | 23.8 | 20 / 300,000 |
| 20 | 300 | 0.957 | 0.120 | 12 (2) | 7.7 | 4,509 / 300,000 (1.5%) |
| 20 | 1,000 | 0.910 | 0.070 | 41 (8) | 24.1 | 375 / 300,000 |

Reading: (i) the naive crew bootstrap covers 5-24% instead of 95%: it is invalid, as you suspected. (ii) The pigeonhole bootstrap is valid-to-conservative, but with **300 crews** only about 12-16 crews carry weight per replicate (ESS about 8), the CIs are very wide (mean width 1.55 vs 1.04-1.18 with 1,000-3,000 crews, whose widths approach the theoretical operator-level limit of about 1.1), and the degenerate share reaches 1.5% when only 20 operators are eligible; **300 crews would fail the hard criteria** (median positively weighted crews < 30). (iii) With few eligible operators the percentile bootstrap itself under-covers (0.91 at n = 20), so coverage must be re-checked at the actual n.

## 9. Experimental matrix [v3-1, v3-2]

| Block | Variation |
|---|---|
| Primary | Train-derived 100% DAG (seed 0); conf 0.67; coverage 50%; eps 0.10; B = 2; transition excluded; split seed 0; RULA exposure |
| Methods | M1, M2, M3(eps in {0, 0.05, 0.10, 0.20}); Pareto curve C_max vs E_max |
| DAG sensitivity | Train 99% and 97% DAGs; train DAGs from seeds 1-5; all-217 100% DAG (descriptive/sensitivity); held-out violation rates for each |
| Measurement sensitivity | conf 0.33; coverage 30/70%; any-valid-side; assumption variants; **alpha in {11, 17, 23}** for gravity-dependent outputs; roll +-6 degrees flagged |
| Secondary | REBA descriptive analysis (only if section 5 criteria are met) |
| Simulation sensitivity | B in {1, 2, 5}; transitions S-T1/S-T2; whole-trial sampling; 5 alternative splits |
| Outlier policy | None removed (op 9 heavy tail); sensitivity with 99th-percentile winsorization |

## 10. Gates (updated)

| Gate | Condition | If it fails |
|---|---|---|
| G1' | All 217 npz built, frames present = label rows, manifest verified | Retry; if a trial cannot be obtained stop and report |
| G2' | Labels and 17-operation structure per trial | Passed (Stage 0) |
| G3' | Train-derived DAG acyclic, counts cross-verified, held-out violations reported | Passed (section 3) |
| G4' | Coverage report; >= 12 eligible operators | Stop and report with coverage table |
| G5' | Scoring unit tests pass (RULA; REBA only if used) | Blocks |
| G6' | DP verification tests pass | Blocks |
| G7' | Bootstrap validated on simulated data (section 8) | Blocks; no CI published if it fails |
| **G8'** | **Gravity unit tests pass (section 5b) and per-camera tilt check passes** | **Flag/treat as unscorable as specified; stop if eligibility < 12** |

## 11. Pipeline layout and schedule (unchanged)

Pipeline files as in v2 section 11. Schedule as in v2 section 12 (unchanged): 11-19 download verified, G8' check and scoring + tests; 11-20 coverage/eligibility report (**report to you before continuing**); 11-21 segmentation and tables; 11-22 DP + tests; 11-23 SimPy + 30-crew run; 11-24 full run + G7'; 11-25 sensitivities and figures; 11-26 to 11-28 paper, internal submit 11-28; 11-29/30 buffer. Cut order if behind on 11-24 (v2): 5 alternative splits -> 2, whole-trial variant, winsorization, coverage 30/70%, replications 20 -> 10. G7' and G8' fit inside the existing days.

## 12. Approval requests and pushback

**A1. Crew count and replications (requested change; current v3 text still says 300/20).**
Evidence (section 8): with 300 crews of 6 and about 41 operators, only about 16 crews carry weight in a bootstrap replicate and the design fails its own criteria. Options:
1. Keep 300 crews x 20 replications: CIs very wide; expected to fail G7'; not recommended.
2. **Recommended: 1,000 crews x 10 replications** (10,000 crew-replications vs 6,000 in v2 = 1.7x the SimPy work). More crews reduce the operator-level bootstrap noise; fewer replications only increase within-crew simulation noise, which averages out over crews.
3. 1,000 crews x 20 replications (3.3x).
The DP stage is negligible either way (about 320k transitions per pass). **SimPy runtime has not been measured** (U8); it will be measured on the first 30-crew run (11-23) and may force replications down along the existing cut order.

**A2. Held-out fraction.** v2 required only >= 1 held-out and >= 2 train trials; the locked proposal mentioned 60/40. v3 concretizes this as 40% (floor, minimum 1 per operator), giving 144/73 trials. Requested for approval.

**Pushback / things I did not simply accept:**
- The bootstrap request was valid, but running it showed that the **crew count is the weak point, not the bootstrap formula**, hence A1.
- A train-derived DAG is the right correction, but it is **split-dependent**: seed 0 is on the restrictive side (401k maps vs 0.97-1.08M for seeds 1-5), so conclusions are presented with the seed 1-5 DAGs next to the primary and the held-out violation rates (0-3 of 73 trials).
- The gravity check caught a **sign mistake in my own first calculation** (forward lean is +z in the world frame because the operator faces the camera); the unit tests in section 5b include a sign-discrimination test so it cannot recur.

## 13. Change control

As in v2 and the locked proposal: bug fixes, plotting and wording are free; any change to a metric, method, objective, split, crew count, replication count, threshold or exclusion rule requires a written amendment approved by the user; stop gates halt the project and are reported, never worked around.

## 14. Limitations stated up front in the paper

Posture-only scoring (force/load/coupling assumptions); RULA is an exposure proxy, not injury risk, and its mean is an ordinal-scale convention; Kinect noise, especially wrist/neck and non-working-side joints; gravity correction handles pitch only (roll unknown); constructed line from lab trials of one product; precedence derived from one instructed assembly and split-dependent (6 irregular trials); operators have 3-20 trials; independence assumptions inside the simulation; the risk-duration association is not causal and does not measure fatigue.

## 15. Unresolved assumptions

| # | Item | Status |
|---|---|---|
| U1 | Crew count / replications (A1) | **Needs your decision** |
| U2 | What the 17-degree tilt is measured on (device vs IR axis); the depth-colour ~6 degree offset; lab-to-lab tilt | Not documented; tested by G8' and the alpha sensitivity |
| U3 | Roll (+5 to +9 degrees lateral offset seen) | Unresolved; roll-dependent metrics flagged, not corrected |
| U4 | Whether to also optimize HAE (fraction with RULA >= 5) as an alternative objective | Not adopted; would need an amendment. Currently HAE is evaluation-only. |
| U5 | G8' thresholds (+-10 degrees, 6 degrees) | A priori but judgement-based; examined on feasibility only |
| U6 | Train-DAG split dependence | Handled by reporting seeds 1-5 and held-out violations; seed 0 kept |
| U7 | REBA reliability criteria (section 5) | Defined; REBA dropped if not met |
| U8 | SimPy runtime | Not measured |
| U9 | Coverage criterion 0.93 and the remedy if it fails | Judgement-based; remedy requires amendment |
| U10 | Bootstrap validation covers additive operator effects only | Limitation |
| U11 | Joint index mapping (PELVIS = 0, NECK = 3) | From the standard SDK order; confirm against dataset Fig. 6 before scoring |
| U12 | Held-out 40% (A2) | Needs approval |
| U13 | Skeleton download completion (about 5-6 h from the start; resumable) | In progress |
