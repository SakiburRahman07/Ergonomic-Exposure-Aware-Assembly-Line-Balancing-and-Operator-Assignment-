# LOCKED PROPOSAL — IEOM Bangladesh 2026 (Paper 1)

**Title:** Ergonomic-Risk-Aware Assembly Line Balancing Using 3D Skeletal Analysis and Discrete-Event Simulation

**Research question:** Can incorporating skeleton-derived posture risk into assembly line balancing and worker assignment reduce worst-station posture exposure without unacceptable loss of throughput?

**Status:** Design frozen. Changes to anything below require an explicit written amendment (section 12), not an in-flight tweak.

---

## 1. Scope decisions (final)

| Item | Decision |
|---|---|
| Data | HA4M skeleton data only (Azure Kinect, 32 joints, 3D + confidence, 12 actions, 217 trials, 41 operators) |
| MediaPipe / monocular pose | **Removed** (future work) |
| Physiological fatigue | **Removed.** No fatigue variable, no cycle-time-drift model |
| Ergonomic metric | **Posture-based** RULA and REBA (force/load/muscle factors are fixed assumptions, listed in section 4). Never called "full RULA/REBA" |
| Contribution | The optimization: ergonomic-aware task + operator allocation, evaluated by DES |
| Real vs simulated | Task/risk data are observed. The 6-station line is a **constructed simulation**. No factory-improvement claims |
| Significance claims | None pre-promised. Report effect sizes + bootstrap CIs of whatever comes out |
| Expert rater study | **Optional add-on only.** Default paper has no agreement claim (see 9) |

## 2. Data and units

- Task set: the 12 HA4M action classes (A1..A12).
- Per (operator w, action a, trial k) we derive: duration t[w,a,k] and posture risk r[w,a,k].
- Trials per operator are split into **train** (allocation decisions) and **held-out** (simulation), by trial, fixed seed. Operators with fewer than 3 usable trials covering all 12 actions are excluded.
- The unit of inference is the **crew**, never the frame. Frames are never treated as independent.

## 3. Stage 0: data gate (day 1, must pass before anything else)

| Check | Pass condition | Pre-decided outcome if it fails |
|---|---|---|
| G1 Skeleton.zip downloads and parses | frames x 32 joints x (x,y,z,conf), fps known | **STOP**, report to user |
| G2 Per-frame/segment action labels exist | durations computable for all 12 actions | **STOP** |
| G3 Operator coverage | >= 12 operators with all 12 actions in >= 3 trials | If < 12: stop. If 12-29: continue, crew pool is smaller, stated in paper |
| G4 Joint quality | >= 80% of frames have usable (conf >= medium) shoulder/elbow/neck/trunk joints | Failing joints are dropped from scoring and their term set to the default value; stated in paper |
| G5 Assembly order | One dominant action order across trials (>= 80%) | Use the modal order as precedence. If < 80%, **STOP** and report |
| G6 Posture context (standing/seated) | Determined from the HA4M paper | Legs score fixed accordingly (section 4) |

## 4. Posture risk computation (fixed)

**Preprocessing:** drop joints with confidence below medium; linearly interpolate gaps <= 5 frames, drop longer gaps; Savitzky-Golay smoothing with window ~0.3 s (converted to frames from G1 fps), polyorder 2.

**Angles** (vector dot-product method on 3D joints, body-frame referenced to pelvis/spine, both sides computed, **worse side** used): upper arm flexion/abduction, lower arm flexion, wrist flexion/deviation (elbow-wrist-handtip), neck flexion/twist/side-bend, trunk flexion/twist/side-bend.

**Scores:** RULA grand score (1-7) and REBA (1-15) per frame, using lookup tables transcribed from McAtamney & Corlett (1993) and Hignett & McAtamney (2000).

**Fixed assumptions (documented in paper, tested in sensitivity analysis):**
- Muscle use +1 (repetitive, >= 4/min), force/load = 0 (light parts), coupling = 0 (good), wrist twist = 1 (not observable), activity score default per method. Legs per G6.
- Alternative settings (muscle use 0; force +1) rerun as a sensitivity check.

**Primary risk r[w,a,k]:** time-weighted mean frame RULA over the action segment. Secondary: REBA mean, and fraction of time with RULA >= 5.

**Unit tests (blocking):** synthetic skeletons with hand-computed angles/scores; the pipeline must reproduce them exactly before real data is scored.

## 5. Optimization problem (formal)

- Tasks A = {1..12}, precedence = the order from G5 (chain). Stations S = {1..6}. Crew W = 6 operators.
- Decision 1: x maps tasks to stations, monotone along the chain, every station gets >= 1 task. That is a contiguous partition: C(11,5) = 462 options.
- Decision 2: y is a bijection of operators to stations: 6! = 720 options.
- Inputs from **train** trials: mean times tbar[w,a], mean risks rbar[w,a].
- Station time T_s = sum over tasks a at s of tbar[y(s),a]; Cmax = max_s T_s.
- Station risk R_s = sum(tbar * rbar) / T_s; Rmax = max_s R_s.
- **Exact solution by full enumeration** (about 332k feasible allocations per crew). No heuristics, no solver dependency.

**Methods compared:**
| ID | Name | Objective |
|---|---|---|
| M1 | Conventional | min Cmax |
| M2 | Balance-oriented (ergonomic-blind) | min smoothness index sqrt(sum_s (Cmax - T_s)^2), ties -> lower Cmax |
| M3(eps) | Ergonomic-aware | min Rmax s.t. Cmax <= (1+eps) * Cmax(M1), ties -> lower Cmax |

Primary eps = 0.10. Sweep eps in {0, 0.05, 0.10, 0.20} gives the productivity-ergonomics Pareto curve. Deterministic tie-breaking everywhere.

## 6. Discrete-event simulation (SimPy)

- 6 serial stations, finite buffer B = 2 between stations (sensitivity B in {1, 2, 5}).
- Station service time per job = sum over its tasks of a duration sampled with replacement from that operator's **held-out** durations for that action. Allocation decided on train data, evaluated on held-out data (no optimistic bias).
- 2000 jobs per run after 200-job warm-up; 30 replications per crew per method; fixed seeds.
- Metrics: throughput, mean WIP, station utilization, bottleneck frequency, Rmax and fraction of time at RULA >= 5 (held-out risk).

## 7. Experimental design

- Crews: 200 random crews of 6 operators from the eligible pool (seeded). Each crew is run through M1, M2, M3(eps) (paired design).
- Primary outcomes (paired, M3(0.10) vs M1): change in held-out Rmax; change in throughput.
- Pre-registered expectation: Rmax falls and throughput loss is roughly <= eps. **Reported as found, even if wrong.**
- Reporting: median paired difference with 95% bootstrap CI over crews; Wilcoxon signed-rank as supplementary only, with a stated caveat that crews share operators (not independent). No p-value is a headline result.

## 8. Exploratory analysis (separate from the main claim)

Association of posture risk with action duration: log(duration) ~ within-action-centered risk + action (fixed) + (1 | operator), mixed model. Labeled **association, not causation, not fatigue**.

## 9. Validation (what we claim, exactly)

1. Scoring correctness: unit tests against hand-computed cases (always).
2. Robustness: sensitivity to filter parameters, assumption settings (section 4), buffer size, eps (always).
3. Agreement with human raters: **only if** >= 2 raters with ergonomics training independently score >= 60 frames, decided by **day 3**. Then report weighted Cohen's kappa. Otherwise the paper says so and lists it as a limitation. The paper's core is written to be complete either way.

## 10. Pipeline layout (one command, fixed seeds)

```
config.yaml            all parameters above, one place
src/01_load.py         parse skeletons + labels, run gate checks G1-G6
src/02_preprocess.py   confidence filter, interpolate, smooth
src/03_angles.py       3D joint angles
src/04_scoring.py      RULA / REBA per frame
src/05_segment.py      per (operator, action, trial): duration, risk; train/held-out split
src/06_optimize.py     enumerate allocations: M1, M2, M3(eps) per crew
src/07_simulate.py     SimPy, held-out sampling
src/08_analyze.py      CIs, sensitivity, mixed model, tables, figures
tests/                 unit tests for 03, 04
run_all.py             runs 01..08, writes results/ with logs and config snapshot
```

Every stage writes its output file; a rerun is deterministic.

## 11. Paper deliverables

- Fig 1: 3D skeleton with per-joint risk coloring + risk time-series over one assembly cycle.
- Fig 2: Pareto curve (Cmax vs Rmax) across eps, all crews.
- Fig 3: Paired differences (Rmax, throughput) M1 vs M2 vs M3, with CIs.
- Fig 4: Sensitivity (buffer size, assumption settings).
- Table 1: Per-action mean duration, RULA, REBA.
- Table 2: Method comparison (throughput, WIP, Rmax, fraction RULA >= 5).
- Table 3: Assumptions and limitations.
- Limitations stated up front: posture-only scoring, Kinect noise (wrist/neck), constructed line, no causal or fatigue claim, assembly of one product.

## 12. Schedule (today 2026-11-18; internal submit target 11-28; verify the 11-30 deadline on the IEOM site)

| Day | Work |
|---|---|
| 1 (11-18/19) | Stage 0 gates G1-G6, parsing |
| 2-3 | Preprocess, angles, scoring + unit tests. Rater decision |
| 4 | Segmentation, durations, risk table, association model |
| 5-6 | Optimization + verification of exactness |
| 7 | SimPy + replication runs |
| 8 | Analysis, sensitivity, figures |
| 9-11 | Paper in IEOM template |
| 12 | Buffer, proofread, submit |

## 13. Change control

Allowed without amendment: bug fixes, plotting, wording. **Not allowed without a written amendment to this file:** changing a metric, method, objective, split, crew size, or dropping a result because it is inconvenient. Stop gates (section 3) halt the project and are reported to the user rather than worked around.
