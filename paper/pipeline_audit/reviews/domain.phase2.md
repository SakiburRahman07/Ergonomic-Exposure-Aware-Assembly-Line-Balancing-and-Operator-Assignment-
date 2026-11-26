contract_role: domain

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: block
block_class: repairable
trigger: "Major domain inaccuracies or omissions requiring structural revision"

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Recommendation
Major Revision (repairable domain-accuracy and stakeholder-reporting gaps must be resolved before acceptance).

### Confidence Score
4 / 5 (High — evaluated directly from occupational ergonomics, RULA/REBA postural assessment, single-camera depth kinematics, ergonomic assembly line balancing, and stakeholder impact analysis).

### Summary Assessment
This manuscript integrates markerless 3D Azure Kinect skeletal trajectories from the public HA4M benchmark (`217` trials, `642,268` frames) into exact distributive-lattice dynamic programming (`J(P)`, `75` ideals, `401,307` partitions) and a trace-driven 6-station discrete-event simulation evaluated across `10` cross-fit splits (`3,000` crews) with Owen's pigeonhole bootstrap. From an occupational ergonomics and assembly-systems perspective, replacing worker-invariant task penalty tables with empirical operator–task kinematic matrices and rigorously diagnosing the failure of classical workload smoothing (`M2`/`M2v`) and naive cyclic rotation (`Table 4`) are genuine conceptual advances. The authors also demonstrate commendable restraint in disclosing post-hoc `M4` formulation (`Table 2`), ordinal-mean limits (`[P089]`), and known-operator evaluation boundaries (`[P093]`).

However, the manuscript currently warrants a repairable **block (`Major Revision`)** on domain accuracy (`D2`) due to four converging scientific and stakeholder gaps: (1) complete omission of the 3D-joint-to-RULA mapping and fixed unobservable parameter assumptions, paired with a fixed `muscle-use +1` term that eliminates Action Level 1 (`0%` across all `17` tasks in `Figure 2b`) and inflates baseline `RULA >= 5` from `7.6%` to `41.1%` (`Table 5`), undermining the headline `-6.43 pp` metric; (2) unfinished expert ergonomic corroboration (`[P089]`) and unaddressed missing-skeleton attrition (`16` of `41` operators, `39%`, excluded without bias audit); (3) unresolved camera–laboratory confounding (`14.7°` pitch discrepancy across unverified lab setups) where Limitation 2 highlights only the 9-operator cohort's positive/null result (`+0.089, CI [-0.171, +0.743]`) while omitting from the narrative that the 16-operator cohort ALSO spans zero (`-0.280, CI [-0.601, +0.001]` in `Figure 5`); and (4) critical stakeholder omissions (#1098), including unreported harm magnitude among the `22%` harmed crews, absence of within-crew per-worker redistribution diagnostics, neglect of cumulative fatigue/monotony and worker-sorting equity risks under permanent non-rotation, and misinterpretation of the within-operation duration–RULA slope (`[P013]`), Otto & Scholl (2011) (`[P024]`), and `M4(0.05)`'s `-4.0%` throughput loss (`[P061]`, `[P096]`).

### Strengths

### S1: Empirical per-operator kinematic parameterization without neutral-posture imputation
Using operator- and task-specific kinematic matrices derived from physical trials avoids unrealistic homogeneous-worker assumptions, and retaining tracking gaps as missing indicators avoids downward bias toward neutral posture.
**Evidence Anchor**: text: [P054] "intervals without sensor tracking were retained as missing indicators rather than substituted with neutral postures."

### S2: Multi-variant RULA re-scoring sensitivity analysis and ordinal-scale transparency
Re-scoring all `217` trials from raw joint coordinates across six scoring variants (`Table 5`) and explicitly stating that RULA averages reflect ordinal intensity rather than cumulative dose demonstrate strong scientific candor regarding sensitivity to fixed scoring assumptions.
**Evidence Anchor**: text: [P085] "all 217 trials were re-scored from raw joint coordinates across six scoring variants (Table 5)."

### S3: Scoped and disciplined interpretation of operator rotation experiments
Testing both naive cyclic rotation and cycle-time-capped ergonomic rotation (`Table 4`) and explicitly bounding conclusions to the tested simulated strategies rather than claiming rotation is universally ineffective reflects sound industrial-engineering judgment.
**Evidence Anchor**: text: [P083] "the results concern the tested rotation strategies on a simulated line and do not show that rotation is ineffective in general."

### S4: Clear empirical quantification of combinatorial collapse under throughput-capped rotation
Demonstrating that even a `+10%` cycle-time cap shrinks feasible crew permutations to a median of `2.0` out of `720` (`27.7%` restricted to the static assignment) provides a valuable mechanistic explanation for why rotation fails under tight pacing constraints.
**Evidence Anchor**: text: [P083] "at a +10% cap a median of only 2.0 of 720 permutations are feasible and 27.7% of crews admit only the static identity permutation."

### Weaknesses

### W1: Unspecified 3D-joint-to-RULA mapping, unobservable fixed assumptions inflating HAE, and structural elimination of AL1
**Severity**: Major
**Confidence**: High
**Evidence Anchor**: absence: Sections 3.1 and 4 — expected complete 3D-joint-to-RULA angle mapping and fixed wrist/twist/load/leg defaults; checked [P031]-[P054], [P089], Table 5, paper/figures/fig1_skeleton_rula_timeseries.png
Neither Section 3 nor Section 4 specifies how Azure Kinect 32-joint coordinates map to RULA Table A/B/C components (upper/lower arm, wrist flexion/deviation, wrist pronation/supination twist, neck/trunk twist and lateral bend, leg support, and external load/force). Limitation 1 (`[P089]`) notes that `"fixed muscle-use +1 term and other fixed unobservable terms inflate absolute exposure levels"`, and `Table 5` shows `M1 time at RULA >= 5` drops 5.4-fold (`41.1%` to `7.6%`) when `muscle-use +1` is removed. Adding `+1` to both Score A and Score B places the RULA Table C minimum at `3`, making Action Level 1 (`RULA 1–2`) mathematically unreachable (`0%` across all `17` tasks in `Figure 2b`, which also uses informal `low/medium/high` labels instead of McAtamney & Corlett's action definitions). Consequently, Equation (5)'s threshold `5` and the headline `-6.43 pp` `HAE` claim (`Table 2`) reflect the unverified `+1` baseline shift (`~1.5 pp` equivalent at the `7.6%` no-muscle-use baseline).

### W2: Unfinished expert ergonomic validation and unaddressed single-camera Kinect occlusion limits
**Severity**: Major
**Confidence**: High
**Evidence Anchor**: text: [P089] "A 100-frame double-blind validation sample has been curated but awaits human panel scoring."
The RULA pipeline has zero completed corroboration against certified human ergonomists or optical motion-capture ground truth, with validation explicitly pending (`[P089]`). In tight benchtop gear-train assembly (`Op 1–12`), single-camera Azure Kinect depth tracking faces severe tabletop and self-occlusion of distal joints (wrists, forearms) and trunk/neck axial rotation—constraints documented by Plantard et al. (2015) and Scataglini et al. (2025) that are omitted when citing Scataglini et al. optimistically in `[P025]`. Additionally, `REBA` (Hignett & McAtamney 2000) is introduced in Section 2 (`[P025]`, `[P116]`) without stating why it was excluded or whether operators worked seated vs. standing throughout trials (`fig0_framework.png` depicts standing).

### W3: Unresolved camera–laboratory confounding with both within-camera subgroups failing significance
**Severity**: Major
**Confidence**: High
**Evidence Anchor**: text: [P090] "(HA4M was recorded in two laboratories; we did not verify the camera-to-laboratory mapping), so camera, laboratory and operator group are confounded."
Two camera setups (`000099302712` at `9.65°` vs. `000124702712` at `24.35°`, `14.7°` apart vs. documented `17°`) are completely confounded with unverified laboratory differences and operator groups (`[P054]`, `[P090]`). Critically, `Figure 5` (`paper/figures/fig6_forest.png`) shows that **neither within-camera cohort achieves statistical significance**: the 16-operator cohort (`124702712`) spans zero (`-0.280, CI [-0.601, +0.001]`), while the 9-operator cohort (`99302712`) trends positive/harmful (`+0.089, CI [-0.171, +0.743]`). Limitation 2 (`[P090]`) omits the 16-operator null (`+0.001`) from its prose. Subtracting a global camera mean (`Camera-neutralized exposure`, `-0.169`) removes additive bias but cannot remove task-specific viewing-angle distortion or workbench-height confounding across mixed-camera crews.

### W4: High operator exclusion rate (39%) without missing-skeleton attrition or bias audit
**Severity**: Major
**Confidence**: High
**Evidence Anchor**: absence: Sections 4 and 5.4 — expected attrition and occlusion-bias comparison for the 16 excluded HA4M operators; checked [P051], [P054], [P088]-[P094]
Applying the `>= 50%` scorable bilateral frames criterion across all `17` operations in both partitions excludes `16` of the `41` HA4M operators (`39%`). No comparison of excluded versus retained operators (e.g., by camera cohort, stature/reach occlusion, or operation duration) is reported. If `c >= 0.67` tracking dropouts correlate with bent postures, faster hand speeds, or camera setup, the `25`-operator cohort suffers unexamined survivorship bias.

### W5: Ambiguous clinical/ergonomic meaning of ΔE_max = -0.189, barrier sensitivity (p = 2..4), and bilateral averaging
**Severity**: Major
**Confidence**: High
**Evidence Anchor**: text: [P085] "the peak-exposure effect depended on the exponent: −0.165 and −0.181 (CIs including zero) for exponents 2 and 4"
While `M4(0.10)` yields a `-17.1%` to `-22.6%` relative cut in high-posture share across `Table 5`, `ΔE_max = -0.189` (`5.077 -> 4.888`) is under one-fifth of an ordinal RULA unit with no established clinical link to lower musculoskeletal incidence, loses nearly half its training effect out-of-sample (`-0.404 -> -0.207`, `[P061]`), includes zero for barrier exponents `p = 2` and `p = 4` (`[P085]`), and loses significance under bilateral `mean(left, right)` scoring (`-0.139 [-0.365, +0.048]`, `Table 5`). Although `max(left, right)` matches asymmetric RULA evaluation rules, the manuscript omits any biomechanical interpretation explaining why unilateral peak loading drives significance while bilateral averaging collapses it.

### W6: Stakeholder Coverage (#1098) — Unreported harm tail, hidden within-crew redistribution, static-job fatigue, and worker-sorting risks
**Severity**: Major
**Confidence**: High
**Evidence Anchor**: text: [P061] "Out-of-sample, M4(0.10) protects 65% of crews while slightly degrading peak posture in 22%; this 22% harmed rate is consistent with finite-sample selection optimism:"
Three stakeholder impacts remain unaddressed. First, `22%` of crews suffer higher `E_max` out-of-sample under `M4(0.10)` (`20%` under `M3(0.10)`), yet `[P061]` calls this `"slightly degrading"` without reporting the distribution or upper tail (e.g., 95th percentile) of exposure increases in harmed crews. Second, reducing crew `E_max` can shift demanding tasks onto previously lower-exposure stations; no within-crew per-worker Δ-exposure or utilization distribution is reported to verify who pays for peak relief. Third, favoring permanent static assignment over rotation (`Table 4`) ignores cumulative localized muscle fatigue, psychosocial monotony, and algorithmic worker-sorting inequities (penalizing slower, taller/shorter, or occluded operators rather than adjusting station ergonomics), alongside omitted hand-grip/pinch forces, torque/vibration, and unseen/float workers (`Limitation 5`).

### W7: Conflation of within-operation duration–RULA association with across-operation task grouping
**Severity**: Minor
**Confidence**: High
**Evidence Anchor**: text: [P013] "this inverse coupling suggests that rapid operations may coincide with more demanding postures; leveling station times could therefore group fast, kinematically intense tasks together"
Because `[P013]` includes `Operation` fixed effects, `β = -0.0577` reflects *within-operation* variance (faster vs. slower executions of the same task—potentially confounded by hurried kinematics or Kinect tracking lag), not an across-operation contrast between short (`2a–3c`) and long (`Op 9, 12`) tasks in `Table 1`. Moreover, duration-variance leveling (`M2`) mixes tasks toward `T_mean` rather than selectively clustering fast tasks together.

### W8: Mischaracterization of Otto & Scholl (2011) and over-broad novelty framing on worker-invariant constants
**Severity**: Minor
**Confidence**: High
**Evidence Anchor**: text: [P024] "Ergonomic considerations were incorporated into line balancing by Otto and Scholl (2011), who enforced limits on predetermined energy expenditure scores"
Otto & Scholl (2011) formulated ergonomic ALB ceilings using OCRA, EAWS, and NIOSH lifting scores rather than predetermined energy expenditure scores (energy expenditure and rest allowances were introduced primarily by Battini et al. 2016). Additionally, `[P024]`'s blanket statement that prior ergonomic ALB studies treat task penalties as worker-invariant constants overlooks heterogeneous-worker ergonomic ALWABP extensions, even though prior literature did not derive worker penalties from markerless 3D skeletal motion capture.

### W9: Statistical-vs-practical misframing of M4(0.05) throughput loss and minor figure annotation/asset discrepancies
**Severity**: Minor
**Confidence**: High
**Evidence Anchor**: text: [P096] "while M4(0.05) delivered substantial posture protection with no statistically detectable throughput loss."
Framing `M4(0.05)` (`-4.0%` throughput, `95% CI [-9.4%, +1.1%]`) as having `"no statistically detectable throughput loss"` (`[P061]`, `[P096]`) conflates non-significance with negligible production cost when the CI permits up to a `9.4%` loss. Additionally, in `Figure 1` (`paper/figures/fig0_framework.png`, Panel 4), `(-6.43 pp)` is parenthetically attached to `ΔDose = -4.22 s/job`, conflating high-posture dose (`s/job`) with pooled high-posture share (`pp`), and superseded v1 assets (`fig2_pareto_cmax_emax.png`, `fig4_sensitivity_forest.png`) remain alongside v2 figures in `paper/figures/`.

### Detailed Comments

1. **RULA Kinematics, Unobservable Terms, and Figure 2b (`W1`, `W2`)**:
   In McAtamney & Corlett (1993), RULA Grand Score depends nonlinearly on Group A (upper arm, lower arm, wrist flexion/deviation, wrist twist, plus muscle-use and force/load) and Group B (neck, trunk, legs, plus muscle-use and force/load) via Table C. Because Azure Kinect single-camera skeletons cannot reliably measure wrist pronation/supination twist, hand grip/pinch forces, or seated/standing leg balance (`Plantard et al. 2015`; `Scataglini et al. 2025`), any fixed defaults used for wrist, twist, neck/trunk lateral/axial tilt, leg support, and external force (`0` vs. nonzero) MUST be tabulated explicitly in Methods (e.g., an appendix table listing exact 3D vector definitions and fixed constants). Furthermore, adding `muscle-use +1` to both Table A and Table B forces Table C's minimum possible score to `3`, explaining why `Figure 2b` (`paper/figures/fig1_skeleton_rula_timeseries.png`) displays `0%` in Action Level 1 (`RULA 1–2`) across all `17` tasks and why `M1 time at RULA >= 5` drops from `41.1%` to `7.6%` when removed (`Table 5`). Reporting `HAE` absolute percentage-point reductions (`-6.43 pp`) directly alongside the `muscle-use = 0` baseline (`~ -1.5 pp` equivalent) is essential so readers are not misled by the `+1` inflation. Note also that `Figure 2b` should use McAtamney & Corlett's canonical Action Level labels (`AL2: investigate/may change`, `AL3: investigate/change soon`, `AL4: change immediately`) rather than `"low/medium/high"`, and the paper should clarify why REBA (cited in `[P025]`) was excluded and confirm whether operators stood throughout all HA4M trials. Finally, citing `"awaits human panel scoring"` (`[P089]`) reads as incomplete submission work; either complete and report agreement metrics (e.g., weighted κ / ICC on the 100-frame sample) or explicitly bound the paper as a kinematics-proxy proof-of-concept pending field ergonomics validation.

2. **Camera Pitch Confounding & Within-Camera Subgroup Results (`W3`, `W4`)**:
   Inspecting `Figure 5` (`paper/figures/fig6_forest.png`) reveals a critical nuance understated in Limitation 2 (`[P090]`): not only does the 9-operator camera cohort (`000099302712`, `84` crews) yield a positive (harmful) point estimate `+0.089 [-0.171, +0.743]`, the larger 16-operator cohort (`000124702712`) ALSO fails to exclude zero (`-0.280 [-0.601, +0.001]`). When crews combine operators from two laboratories whose cameras differ by `14.7°` in calibrated pitch (`9.65°` vs. `24.35°`), subtracting a single camera-level mean offset (`Camera-neutralized exposure: -0.169`) cannot correct operation-dependent perspective distortion, occlusion rate differences, or unmeasured bench-height differences across labs. The authors should report *both* within-camera CIs transparently in Section 5.4 and verify the camera-to-laboratory mapping from Cicirelli et al. (2022) metadata if available. They should also analyze the `16` excluded operators (`39%` of the `41` HA4M subjects) to test whether exclusion correlates with camera ID, task duration, or specific operations.

3. **Clinical Significance, Additive Ordinal Math, and Barrier Sensitivity (`W5`)**:
   In Equation (1), `E_k` time-averages ordinal RULA scores (1–7), which is problematic when used as a primary objective (`M3`) because Table C intervals are non-linear; pairing `M4`'s threshold-crossing `dose_k` (`s/job` at `RULA >= 5`) with `E_max` helps, yet `M4` still relies on `(E_k/5)^8` and `ΔE_max = -0.189` (`5.077 -> 4.888`) loses statistical significance at `p = 2, 4` (`[P085]`) and under `mean(left, right)` (`Table 5`). Providing a clear biomechanical justification for `max(left, right)` (capturing asymmetric dominant-arm loading during bimanual gear assembly) and tempering clinical claims around a `0.19`-point ordinal shift while emphasizing task-level high-posture duration reduction (`-17%` to `-23%` relative) will align the claims with ergonomics evidence.

4. **Stakeholder Coverage (#1098) & Workplace Governance (`W6`)**:
   From an occupational health perspective, balancing a line using individual workers' tracked postures creates distinct winners and losers that require explicit reporting:
   - **Harmed crews (`22%`) and within-crew shifts**: Report the 5th/50th/95th percentiles (or histogram/IQR) of `ΔE_max` across the `3,000` crews, and report how individual station exposures `E_k` and station utilizations `T_k / C_max` shift for non-peak workers inside the `65%` "helped" crews.
   - **Permanent static assignment vs. rotation**: Locking workers indefinitely into the same subset of operations (`M3`/`M4` static schedules) eliminates rotation variety and misses cumulative localized fatigue (cf. Abdous et al. 2023) and monotony costs. Discuss hybrid mitigation (e.g., engineering workstation adjustments first, or bounded rotation across ergonomically compatible stations with fatigue recovery modeling).
   - **Equity, privacy, and engineering-control hierarchy**: Using camera-derived posture scores to sort workers risks penalizing older, taller, shorter, or less flexible workers rather than modifying workstation height, reach envelopes, or fixture orientation (the NIOSH/OSH hierarchy of controls prioritizes engineering controls over administrative worker selection). Add a brief subsection or limitation addressing worker consent, anthropometric accommodation, and omitted physical stressors (grip/pinch forces, fastener torque, vibration).

5. **Literature, Regression Interpretation, and Figure Hygiene (`W7`, `W8`, `W9`)**:
   - In `[P013]`, clarify that `β = -0.0577` is a *within-operation* correlation (reflecting faster vs. slower execution of the same operation) rather than an across-operation contrast (`Table 1`), and explain accurately how `M2` mixes short high-RULA tasks (`2a–3c`) with other tasks to match `T_mean` rather than grouping fast tasks selectively.
   - In `[P024]`, correct Otto & Scholl (2011) to OCRA/EAWS/NIOSH risk limits (reserving energy expenditure for Battini et al. 2016) and qualify the worker-invariant claim to reflect lack of *empirical 3D-kinematic* worker parameterization rather than all heterogeneous-worker ALB models.
   - In `[P061]` and `[P096]`, replace `"no statistically detectable throughput loss"` for `M4(0.05)` with accurate reporting (`−4.0%` mean throughput difference, `95% CI [−9.4%, +1.1%]`, consistent with either modest gain or up to `9.4%` throughput reduction).
   - Inspecting all PNGs in `paper/figures/`: `fig0_framework.png` (Fig. 1), `fig1_skeleton_rula_timeseries.png` (Fig. 2), `fig5_frontier.png` (Fig. 3), `fig3_paired_differences_ci.png` (Fig. 4), and `fig6_forest.png` (Fig. 5) are high-resolution, legible, and numerically consistent with Tables 1–5 aside from Fig. 1 Panel 4's `ΔDose = -4.22 s/job (-6.43 pp)` label conflation and Fig. 2b's missing `AL1` legend/non-standard risk labels. Legacy files `fig2_pareto_cmax_emax.png` and `fig4_sensitivity_forest.png` should be archived or removed from `paper/figures/` to prevent mismatched inclusion during LaTeX/PDF assembly.

### Questions for Authors

1. **Exact RULA Specification & `muscle-use +1`**: Which exact 3D joint vectors were computed from Azure Kinect coordinates for each RULA sub-score (upper arm, lower arm, wrist flexion/deviation, wrist twist, neck/trunk flexion, twist, side-bend, leg support), and what fixed constants were assigned to unobservable joints and external force/load? How many percentage points (rather than relative %) does `M4(0.10)` reduce `time at RULA >= 5` when `muscle-use +1` is removed from `7.6%` (`Table 5`)?
2. **Expert Validation Status**: Can the authors complete and report human ergonomist inter-rater reliability (e.g., weighted κ, percent agreement, action-level confusion matrix) on the curated 100-frame sample, or re-scope the study explicitly prior to submission?
3. **Within-Camera Confounding & 39% Operator Attrition**: Why did Limitation 2 (`[P090]`) omit that the larger 16-operator camera cohort (`124702712`) also spans zero (`-0.280, CI [-0.601, +0.001]`), and how do the `16` excluded HA4M operators compare to the `25` eligible operators across camera cohort, posture occlusion, and trial duration?
4. **Harm Tail & Worker-Level Redistribution**: Among the `22%` of crews harmed under `M4(0.10)`, what are the median and 95th-percentile increases in `E_max` and `dose`? Within the `65%` of helped crews, what share of individual operators experience increased personal exposure or higher station utilization (`T_k / C_max`) to absorb tasks shifted away from the peak workstation?
5. **Hierarchy of Controls & Static-Job Fatigue**: How do the authors envision deploying operator-specific kinematics without creating worker-selection inequities or localized repetitive-strain accumulation under non-rotating assignments (`Table 4`), as opposed to prioritizing adjustable bench heights and tooling controls?
