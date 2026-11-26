# Review Letter

## Decision

The editorial decision for your submission is **Major Revision**. The panel recognizes clear value in coupling markerless 3D skeletal tracking with exact distributive-lattice dynamic programming, finite-buffer discrete-event simulation, and Owen's (2007) operator-level pigeonhole bootstrap for the industrial engineering and operations management community. However, three core areas require substantial revision before acceptance can be considered: (1) missing pitch-calibration sensitivity bounds alongside both within-camera subgroups crossing zero; (2) incomplete 3D-joint-to-RULA mapping and five-fold baseline inflation from the unobservable muscle-use constant plus interim validation phrasing; and (3) missing simulation replication specifications, six-way bootstrap effective-sample-size diagnostics, multiplicity control, operator attrition bias comparison, and stakeholder harm/equity distributions.

## Strengths

- Direct fit for human-centered assembly line balancing, bridging classical and ergonomic SALBP/ALWABP research with empirical operator–task kinematics rather than worker-invariant penalty constants.
- Clean value isolation between training optimization parameters and held-out trial evaluations, preserving tracking dropouts as missing indicators instead of imputing neutral postures.
- Exact combinatorial optimization over the 75-ideal distributive lattice (`401,307 × 720` allocations), including the bounded parametric target-grid formulation for variance smoothing and exhaustive full-scale checks.
- Compelling empirical critique of duration-based workload smoothing and naive cyclic rotation, backed by six re-scoring variants, placebo checks, and recognition that naive crew resampling understates confidence widths nearly ten-fold.
- Transparent internal disclosures of post-hoc composite objective development, known-operator evaluation boundaries, and camera–laboratory confounding inside Section 5.4 and Table 2.

## Required Changes

### Headline Positioning & Framing

1. [Abstract, Section 3.1, Section 5.1, Figure 1, and Conclusion] Headline sections present post-hoc `M4` and 10-split cross-fit outcomes without full design qualifiers, omit that `M4(0.10)` achieves the identical peak `E_max = 4.888` as pre-specified `M3(0.10)` while incurring a larger throughput drop and increasing peak posture in 22% of crews, and characterize `M4(0.05)` (`-4.0%`, `95% CI [-9.4%, +1.1%]`) as having zero statistically detectable throughput loss. Add post-hoc and known-operator qualifiers prominently in the Abstract, Section 3.1, Figure 1, and Conclusion, present `M4(0.05)` alongside its full confidence bounds rather than implying negligible capacity impact, and report the harmed-crew rate and comparison to `M3(0.10)` evenly.

### Camera Calibration, Attrition, & Measurement Validity

2. [Section 5.4, Limitation 2, and Figure 5] After the pre-specified camera-equivalence gate failed by `14.7°` (`9.65°` vs. `24.35°`), the manuscript omits sensitivity bounds for global `17°` pitch, anchor perturbations `θ0 ± 5°`, and per-trial standing baselines, while Limitation 2 highlights only the 9-operator camera cohort's null result and omits that the 16-operator cohort (`[-0.601, +0.001]`) also crosses zero. Report all omitted camera-calibration sensitivity estimates with 95% intervals in Section 5.4 and state both within-camera null results clearly in Limitation 2.

3. [Sections 4 and 5.4] Gate `G4'` excludes 16 of 41 HA4M operators (`39%`) using held-out trial availability without auditing selection bias, and the manuscript does not state whether the 25-operator cohort and precedence DAG were held fixed from seed 0 or re-derived per cross-fit split. Provide a comparison of excluded versus retained operators (camera cohort, missingness rate, execution speed, scorable exposure) and state explicitly how cross-fit splits handled eligibility and precedence induction.

4. [Sections 3.1 and 4, Table 1, Figure 2b, and Section 5.4] The manuscript omits the 3D-joint-to-RULA vector angle formulas and fixed defaults for unobservable components, leaves unexplained why Action Level 1 is `0%` in Figure 2b (`muscle-use +1` forces Table C minimum to `3` and inflates baseline `RULA >= 5` from `7.6%` to `41.1%`), and omits the equivalent percentage-point cut under `muscle-use = 0`. Tabulate the exact angle formulas and fixed parameters, report the `muscle-use = 0` percentage-point reduction alongside `-6.43 pp`, label Figure 2b using standard RULA Action Levels (`AL2`, `AL3`, `AL4`), and add explicit absolute-inflation footnotes to Table 1 and Figure 2.

5. [Sections 2, 4, and 5.4 Limitation 1] Limitation 1 states that the curated 100-frame human validation sample is still awaiting panel scoring, reading as unfinished work, while omitting discussion of single-Kinect distal joint occlusion, operator posture (standing vs. seated), and why REBA was excluded after being introduced in Section 2. Integrate completed human-panel agreement metrics if available or reframe Limitation 1 cleanly as future validation scoping the study as a kinematics-proxy proof-of-concept, discuss optical occlusion of tabletop hand/wrist segments, verify standing/seated protocol, and explain omitting REBA empirically.

6. [Sections 5.1 and 5.4] The practical meaning of a `-0.189` RULA change on a 1–7 ordinal scale, the loss of significance at barrier exponents `p = 2` and `p = 4`, and the collapse of significance under bilateral averaging (`[-0.365, +0.048]`) require clear interpretation. Add a concise ordinal-proxy caveat bounding practical significance relative to high-posture duration reductions and justify selecting `max(left, right)` over bilateral averaging on asymmetric biomechanical grounds.

### Optimization, Digital Twin Simulation, & Clustered Inference

7. [Sections 3.3 and 5.3] Key discrete-event simulation parameters are omitted, including Station 1 arrival/supply assumptions, the finite-buffer `B = 2` blocking rule, the exact algebraic recursion equations, Common Random Numbers indexing across differing task partitions, SimPy equivalence verification counts, rotation boundary WIP rules, and the impact of resampling only `1–2` held-out trials per cell on variance. Document all replication parameters explicitly and note zero within-cell variance implications when cells contain single held-out instances.

8. [Sections 3.3, 5.1, and 5.3, Figure 4b] Six-way Owen product weights concentrate sharply (`45.0` positively weighted crews median; Kish ESS `23.5`, falling below the plotted `>= 30` reference line on Figure 4b), no ESS or degeneracy diagnostics are reported for Table 2 (`3,000` cross-fit crews sharing the same `73` held-out trials across splits), Table 4 (`300` crews), or camera `000099302712` (`84` crews), and Monte Carlo validation did not test non-linear DP allocations. Report positive-crew counts, Kish ESS, and degeneracy metrics for Table 2, Table 4, and the small camera cohort, clarify cross-split non-independence, and bound Monte Carlo validation claims accordingly.

9. [Tables 2 and 4, Sections 5.1–5.4] Twenty simultaneous intervals in Table 2, fifteen in Table 4, and twenty-four in Figure 5 are presented without family-wise multiplicity control despite post-hoc `M4` selection and sensitivity to exponent choice. Report Holm-Bonferroni adjusted p-values (or clearly separate pre-specified confirmatory hypotheses from post-hoc exploratory families with adjusted inference).

10. [Section 3.2 and Equation (6)] Equation (6) uses a single-pass scalar recurrence that cannot enforce lexicographic `(C_max, Σ T_k^2)` tie-breaking simultaneously for `M3`, and `M2v` omits its `τ`-grid `[τ_min, τ_max]` search endpoints. Document the two-stage nested binary search over `E_cap` and `C_max` implemented in the solver and state the exact `τ`-grid interval formula.

11. [Abstract, Section 3.2, Table 3, Figure 1, and Conclusion] Hardware and Numba-JIT compilation parity are unstated in Table 3 (`62 ms` vs. GA `1.0 s` and `3.6 s`), while `62.1 ms` applies to a 30-crew `M1–M3` run that conflicts with `315.7 ms` (`M1–M3(∞)`) and `457.0 ms` (`M4(0.10)`) logged on the evaluation workstation. Reconcile the exact model sets, compilation environments (pure Python GA vs. Numba DP), and hardware behind every timing claim and add clear scalability bounds regarding the exponential crew-size factor.

12. [Section 1] The exploratory mixed-effects regression (`N = 2,243`) omits which partition supplied the data, omits `(1 | Trial)` random intercepts, applies unadjusted Wald inference despite `N = 25` operators, omits variance components and p-value tail convention, and extrapolates a within-operation slope to between-operation grouping under `M2`. State the exact partition and variance components, clarify two-tailed inference, verify sensitivity to trial-level clustering and small-sample degrees of freedom, and align narrative mechanism claims with within-operation variation.

### Stakeholder Impact, Factory Realism, & Rotation Fairness

13. [Sections 5.1 and 5.4] Although `M4(0.10)` increases peak exposure in `22%` of crews, the harm magnitude tail is unquantified, within-crew worker redistribution (`E_max - E_min` and non-peak station loading) is unreported, permanent static schedules neglect localized muscle fatigue and monotony, worker-sorting risks overlooking OSH engineering-control hierarchy, force/torque stressors are absent, and workplace privacy governance for continuous optical tracking is unaddressed. Report percentiles (median and 95th) for harmed crews alongside within-crew exposure spread and add dedicated engineering-hierarchy, fatigue, and worker-privacy governance limits.

14. [Abstract, Section 5.3 Table 4, Section 5.4, and Conclusion] Recombining solo trials into a 6-station serial line overlooks tooling duplication, handoff delays, Operation 9 divisibility, and relaxed precedence sets beyond strict observed-order tightening (`99%`, `97%`); moreover, `M4` is missing from Table 3, Table 4, and Figure 5, and Abstract/Conclusion over-generalize rotation failure without qualifying that tested rotation cycled operators over fixed `M3` partitions with stationary execution times and no fatigue-recovery dynamics. Address shop-floor fixture/handoff realism, explain or expand `M4` diagnostic coverage across exhibits, and add the stationary/static-partition qualification wherever rotation results appear.

## Suggested Changes

15. [Figures 1, 4, and 5; figure directory] Separate dose (`s/job`) from high-posture share (`pp`) in Figure 1 Panel 4, restrict the `>= 30` reference line on Figure 4b cleanly to positively weighted crews (`45.0`), standardize pre-specified vs. post-hoc cross-fit naming in Figure 5 (removing internal stage wording and clarifying split scope), and archive or remove obsolete image files (`fig2_pareto_cmax_emax.png` and `fig4_sensitivity_forest.png`) before final asset generation.

16. [Sections 1.1 and 3.1–3.3; Figures 4–5 captions] Disambiguate index `w` (used for assembly tasks in Section 3.1 and operators in Section 3.2 alongside `o` in Section 3.3) and reserve `B` strictly for intermediate buffer capacity (`B = 2`) while using `R` consistently for bootstrap replicates across text and captions.

17. [Section 4, Table 1, and Table 4] Define how peak worker exposure change is aggregated across the four periods and workers in Table 4, document the per-operator integer rounding rule producing `144/73` (`66.4%/33.6%`), state the exact frame-gap interpolation threshold for low-confidence joints, and add cell sample sizes `N` and partition source to Table 1.

18. [Section 2] Correct the description of Otto and Scholl (2011) to reflect predetermined ergonomic ceilings (OCRA, EAWS, NIOSH) while crediting Battini et al. (2016) for energy-expenditure rest allowances, and narrow the worker-invariant claim to emphasize the absence of empirical 3D-kinematic worker matrices rather than all heterogeneous-worker ALB models.

19. [Section 5.4 and Conclusion] Add a brief practical note on shop-floor data-collection and calibration overhead per worker and potential zone-decomposition fallbacks when workstation count exceeds 6-station exact DP tractability.

## Questions for the Authors

- Under `M4(0.10)` with the unobservable `+1` muscle-use constant set to zero (`7.6%` baseline in Table 5), what is the absolute percentage-point reduction in time at `RULA >= 5` corresponding to `-17.1%` relative (`-20.0%` for removed muscle-use), and will the 100-frame human validation sample be scored before final submission?
- Why did Limitation 2 omit that the 16-operator camera cohort interval (`[-0.601, +0.001]`) also crosses zero, and how do the 16 excluded operators compare kinematically and demographically to the 25 retained operators?
- Were the 25-operator eligibility list and primary precedence DAG re-derived independently inside each of the 10 cross-fit splits or frozen from split seed 0?
- How much do within-crew exposure spread (`E_max - E_min`), station time utilizations, and peak increases in the 22% harmed crews shift under `M4(0.10)` compared with `M1` and `M3(0.10)`?
- How was the memetic GA compiled/implemented in Table 3 relative to the Numba-compiled DP solver, and what exact hardware produced the `62.1 ms` baseline versus the `315.7 ms` / `457.0 ms` evaluation workstation log?
- How do Station 1 arrival assumptions, finite-buffer `B = 2` blocking rules, CRN stream indexing, and 500-job rotation switch boundaries operate in the event-equivalent recursion compared to SimPy?
- Why is static per-crew re-partitioning combined with fixed operator assignment feasible when fixture/tooling transfer costs, Operation 9 divisibility, and worker privacy/ergonomic hierarchy-of-controls constraints are considered on active shop floors?

## Appendix

### How This Review Was Run
This review was conducted through an AI-simulated five-seat role-separated sprint-contract panel (`Journal-Fit Reviewer`, `Reviewer 1` methodology, `Reviewer 2` domain, `Reviewer 3` cross-disciplinary/industrial deployment, and fixed `Devil's Advocate`) executing paper-blind pre-commitment followed by paper-visible evaluation in separate fresh invocation contexts with peer outputs withheld, synthesized mechanically into an editorial decision package and rewritten into this author-facing review letter. Note that this letter is a human-readable summary for the authors; downstream re-review and revision tracking operate strictly against the formal Editorial Decision Package and Revision Roadmap.

### Limits of This Review
This review is AI-simulated and has not been calibrated against human peer-review scoring; additionally, all five panel seats ran on the same underlying session model family runtime without cross-model diversity, so correlated reasoning biases remain possible despite role separation and peer-output blinding. All main body sections, five tables, five synchronized figures, disclosures, and references of the manuscript were read in full (there are no appendices in the submission).

### Reviewer Summaries
- **Journal-Fit Reviewer (`Minor Revision`, Confidence 4/5):** Finds strong thematic fit and transparent internal caveats in Section 5.4, recommending Minor Revision to propagate post-hoc and known-operator qualifiers into headline sections, clarify figure metrics/notation collisions, and document digital-twin simulation assumptions cleanly.
- **Reviewer 1 — Methodology (`Major Revision`, Confidence 4/5):** Praises exact distributive-lattice DP, clean train/held-out value isolation, and recognizing `9.8×` naive bootstrap error deflation, while identifying repairable methodological blocks on omitted camera-calibration sensitivities, missing simulation/CRN specs, six-way pigeonhole ESS sparsity (`23.5 < 30`) and omitted Table 2/4 ESS diagnostics, unadjusted multiplicity, DP tie-breaking specification, GA/workstation timing parity, mixed-model trial clustering/tail declaration, and 39% operator attrition.
- **Reviewer 2 — Domain Ergonomics (`Major Revision`, Confidence 4/5):** Highlights per-operator kinematic matrices without neutral-posture imputation and multi-variant re-scoring, while finding repairable domain blocks on missing 3D-to-RULA mapping and five-fold `+1` HAE inflation, unfinished human-panel phrasing and occlusion bounds, both within-camera subgroups crossing zero in confounding diagnostics, unexamined 39% attrition bias, ordinal magnitude/bilateral averaging nuances, and Stakeholder Coverage gaps around harm tails, within-crew shifts, engineering controls, and equity.
- **Reviewer 3 — Industrial Perspective (`Minor Revision`, Confidence 4/5):** Commends the empirical falsification of duration smoothing and accessible takt-slack parameterization (`M4`), while raising deployment concerns over solo-trial recombination without tooling/handoff costs, stationary M3-locked rotation lacking fatigue kinetics, over-claiming zero throughput loss at `M4(0.05)`, workforce exclusion, privacy governance, and exponential DP scaling.
- **Devil's Advocate (Fixed Stress-Test Seat — 0 Critical, 8 Major):** Stress-tests known-operator reuse (`1–2` held-out instances/cell), confounded cameras where both cohorts cross zero, five-fold muscle-use inflation feeding M4's threshold, post-hoc M4 selection vs M3-centered validation exhibits, Kish ESS concentration (`23.5 < 30`), synthetic line/rotation framing, 39% attrition without bias audit, and omitted intra-crew equity/expert validation.

### Advisory Checks
- **Suggested-reference check:** Ran cleanly over Reviewer 2 and Reviewer 3 reports; neither report included a separate suggested-references block (`0` external suggestions to verify).
- **Reviewer claim check:** An AI audit of all 44 reviewer findings against the manuscript marked 43 findings as factually supported or non-manuscript-checkable and flagged 1 factual wording nuance in Reviewer 2's regression commentary conflating sum-of-squares `M2` with variance-minimization `M2v` (`Section 5.1`), which was left advisory without altering consensus or decision.
- **Acronym check:** Audited acronym definitions across the snapshot body, noting minor ordering items (such as `RULA` defined at first Section 2 use after Abstract mention, and domain acronyms `DP`, `HA4M`, `DAG`, `GA`, `ESS`, `OWAS`, `ICC`, `MC` flagged for explicit expansion consistency).

### Item Map

| Item | Record ref |
|---|---|
| 1 | R1 |
| 2 | R2 |
| 3 | R9 |
| 4 | R10 |
| 5 | R11 |
| 6 | R12 |
| 7 | R3 |
| 8 | R4 |
| 9 | R5 |
| 10 | R6 |
| 11 | R7 |
| 12 | R8 |
| 13 | R13 |
| 14 | R14 |
| 15 | S1 |
| 16 | S2 |
| 17 | S3 |
| 18 | S4 |
| 19 | S5 |
