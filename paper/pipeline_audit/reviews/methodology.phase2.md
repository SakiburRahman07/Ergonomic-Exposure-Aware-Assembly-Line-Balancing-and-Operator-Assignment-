contract_role: methodology
## Dimension Scores

### D1: methodology_rigor
score: block
block_class: repairable
trigger: "omission of essential stochastic simulation parameters and calibration sensitivity analyses required for replication"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "minor gaps in connecting sensitivity checks back to primary conclusions, or under-explained scope caveats regarding excluded operators or camera-specific calibration limitations"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Recommendation

- [ ] Accept
- [ ] Minor Revision
- [x] Major Revision
- [ ] Reject

### Confidence Score

4 / 5 — High competence in exact combinatorial optimization over precedence posets, discrete-event queueing systems, and multi-way clustered resampling inference; moderate-to-high familiarity with markerless 3D skeletal angle calibration.

### Summary Assessment

This manuscript integrates markerless Azure Kinect 3D skeletal posture scoring from the HA4M dataset with exact dynamic programming over the distributive lattice of precedence order ideals J(P), trace-driven discrete-event simulation, and Owen's (2007) pigeonhole bootstrap extended to six-operator crews. The core algorithmic formulation over J(P) is mathematically clean, the strict separation of training-partition task matrices from held-out evaluation trials eliminates direct parameter leakage, and recognizing that naive crew-level resampling severely understates standard errors (by a factor of 9.8) is an important methodological strength.

However, critical replication and inferential gaps currently preclude acceptance without major revision. First, after the pre-specified camera equivalence check failed by 14.7° (9.65° vs. 24.35°), the manuscript relies on conditional camera-specific standing baselines while omitting the pitch-calibration sensitivity bounds (global 17° pitch, θ0 ± 5° offsets, per-trial standing baseline) from its reported tables, text, and Figure 5. Second, the discrete-event digital twin omits its finite-buffer blocking protocol, event-equivalent recursion equations, Common Random Numbers (CRN) indexing rule, and rotation-boundary work-in-process (WIP) protocol. Third, extending Owen's product-weight pigeonhole bootstrap to six factors collapses Kish effective sample size (ESS) to 23.5 on 1,000 crews (below the manuscript's own plotted >= 30 threshold) and lacks any ESS or degeneracy diagnostics for Table 4 (300 crews), Table 2 (3,000 pooled cross-fit crews), or within-camera subgroups. Fourth, no family-wise multiplicity control (e.g., Holm-Bonferroni) is applied across 20 simultaneous post-hoc Table 2 intervals, Table 4, or Figure 5. Additional concerns involve M3 tie-breaking vs. Eq. (6), GA benchmark hardware/JIT parity against contradictory DP timings (62.1 ms vs. 315.7 ms), mixed-effects model specification and partition scope, and uncharacterized exclusion of 39% of operators.

### Strengths

### S1: Exact Distributive Lattice DP Formulation with Exhaustive Verification
**Evidence Anchor**: text: §3.2 [P044] "Correctness was verified against exhaustive enumeration of all 401,307 × 720 allocations for M1, M2 and M3(0.10) (3 crews)"
Formulating the 17-operation precedence poset as a finite distributive lattice J(P) (22 Hasse edges, 75 order ideals, 401,307 surjective 6-station partitions) reduces an otherwise intractable 288,941,040-state search space into an acyclic dynamic program. The parametric τ-grid reduction for non-additive variance smoothing (M2v) is mathematically sound: by the parallel-axis identity with m = 6 stations and Δτ = 0.05 s, the worst-case suboptimality is bounded by 6 × (0.05 / 2)^2 = 1.5 × 0.05^2 = 0.00375 ≈ 0.004 s^2 prior to polishing, and the DP matched exhaustive enumeration on checked full-scale instances and 1,000 random toy instances.

### S2: Strict Value Isolation Between Training Optimization and Held-Out Evaluation
**Evidence Anchor**: text: §4 [P054] "intervals without sensor tracking were retained as missing indicators rather than substituted with neutral postures."
The experimental pipeline enforces clean value-level isolation: precedence graphs, mean task durations t[w,a], mean RULA exposures E[w,a], and high-posture shares hae[w,a] are estimated strictly on the training trials, whereas evaluation metrics and simulation durations are drawn exclusively from held-out trials. Retaining sensor dropouts as missing indicators rather than substituting neutral postures avoids systematic downward bias in exposure metrics.

### S3: Diagnosis of Multi-Way Crew Dependence via Owen's Pigeonhole Bootstrap
**Evidence Anchor**: figure: Figure 4(a)
The manuscript correctly identifies that sampling synthetic 6-operator crews from a finite 25-worker pool induces cross-classified cluster correlation that invalidates standard crew-level bootstrap inference (naive 95% CI [-0.227, -0.187], 10.7% Monte Carlo coverage, underestimating CI width by 9.8× relative to Owen pigeonhole [-0.434, -0.041]). Implementing Owen's (2007) operator-level resampling scheme with Monte Carlo coverage benchmarking represents a substantial methodological advance over standard practice in line-balancing simulation studies.

### S4: Comprehensive Scoring-Variant Re-Scoring and Honest Limitation Disclosures
**Evidence Anchor**: table: Table 5
Re-scoring all 217 raw skeletal trials across six RULA operationalizations demonstrates transparent sensitivity checks—importantly revealing that removing the unobservable +1 muscle-use term shifts M1 high-posture time from 41.1% to 7.6% while preserving relative M4 reductions (-17.1% to -22.6%). Combined with empirical-Bayes shrinkage, shuffled-exposure placebo checks, and explicit Limitations 1–6, the empirical diagnostics expose key boundary conditions rather than concealing them.

### Weaknesses

### W1: Omission of Pitch-Calibration Sensitivity Bounds After Failed Camera Equivalence
**Severity**: Major
**Evidence Anchor**: absence: Section 5.4 and Figure 5 — expected RULA and ΔEmax sensitivity bounds under global 17° pitch, θ0 ± 5° offset, and per-trial standing baseline; checked §4 [P054], §5.4 [P085]–[P090], Table 5, and Figure 5
**Confidence**: 5 / 5 — Directly verified failed equivalence test in §4 and total omission of pitch-calibration sensitivity results from text, tables, and Figure 5.
In §4 [P054], the pre-specified equivalence check requiring the two Azure Kinect sensors to agree within 6° at the documented 17° pitch failed (calibrated standing baselines were 9.65° for '000099302712' and 24.35° for '000124702712', 14.7° apart). Adopting camera-specific baselines relies on the unverified assumption that the two operator cohorts—recorded in two unverified laboratories—share identical true standing posture. Despite this failed check, the manuscript reports no calibration sensitivity results (e.g., global α = 17°, θ0 ± 5° offset perturbations, or per-trial standing baselines) anywhere in Section 5.4, Table 5, or Figure 5. (An obsolete, unreferenced file `fig4_sensitivity_forest.png` remains in `paper/figures/` displaying point estimates for those variants without CIs, while the published Figure 5 drops them.) Furthermore, in Figure 5 and §5.4 [P090], both within-camera subgroups fail to exclude zero ('000124702712': -0.280 [-0.601, +0.001]; '000099302712': +0.089 [-0.171, +0.743]), and camera-neutralized exposure (-0.169 [-0.375, -0.019]) only subtracts a global camera mean offset without addressing camera-by-task variance or elevation-dependent angle distortion.

### W2: Incomplete Specification of the Finite-Buffer Digital Twin, Recursion, and CRN Indexing
**Severity**: Major
**Evidence Anchor**: absence: Section 3.3 [P046] and Section 5.3 [P080] — expected finite-buffer blocking rule, recursion equations, CRN indexing key, and rotation-boundary WIP rules; checked §3.3 [P046], §5.3 [P080], and Figure 1
**Confidence**: 5 / 5 — Directly audited simulation protocol text across §3.3, §5.3, and Figure 1.
Although the abstract, objectives, and Figure 1 describe a SimPy digital twin, §3.3 [P046] states that production runs used an "event-equivalent recursion that reproduces SimPy exactly (maximum difference 0.0 on the verification runs)." The manuscript omits four parameters essential for replication: (1) the finite-buffer blocking discipline (blocking-after-service vs. communication blocking for B = 2, plus station-1 arrival and station-6 departure boundaries); (2) the algebraic recursion equations and the sample scope (number of crews, policies, and replications) of the SimPy equivalence checks; (3) the Common Random Numbers (CRN) indexing scheme (whether draws are indexed per job-operation or per job-station across policies with differing task partitions); and (4) whether the 4-period rotation simulation in §5.3 [P080] ran directly in SimPy or in the recursion and how in-process WIP is handled at each 500-job switch. Moreover, §5.4 [P094] notes only 1–2 held-out instances per (operator, operation) cell; resampling 2,200 jobs from single-trial cells collapses within-operator duration variance to zero and distorts finite-buffer blocking dynamics.

### W3: Severe Weight Concentration in 6-Way Owen Pigeonhole Bootstrap (ESS < 30) and Missing Diagnostics for Table 2 and Table 4
**Severity**: Major
**Evidence Anchor**: figure: Figure 4(b)
**Confidence**: 5 / 5 — Directly read from Figure 4(b) bar metrics and analytically corroborated for 6-factor multinomial product weights.
Extending Owen's (2007) two-way pigeonhole scheme to six-operator crews assigns each crew the six-fold product weight W_c* = Π_{k=1}^6 M_{o_{ck}}*. Because each operator appears with probability 1 - (24/25)^25 ≈ 0.640, only ~5.5% of crews receive positive weight in a typical draw (Figure 4(b): median 45.0 of 1,000 crews; 5th percentile 11.0), and Kish effective sample size (ESS) drops to 23.5 (5th percentile 6.0)—falling below the manuscript's own plotted "Non-degeneracy threshold (>= 30)" in Figure 4(b). Product-weight variance concentration inflates crew-level residual noise by roughly 1000/23.5 ≈ 42×, explaining why the realistically calibrated Monte Carlo check in §3.3 [P049] exhibited conservative over-coverage (99.0–99.2% nominal 95% coverage), while non-linear DP optimization contrasts were never tested in Monte Carlo ("coverage for other dependence structures was not tested"). Crucially, no ESS, positively weighted crew counts, or degeneracy rates are reported for Table 4 (300 crews—where median positive crews scales down to ~13 and Kish ESS to ~7–8, with ~2–3 positive crews in the 5th percentile tail), for Figure 5's '000099302712' cohort (84 possible crews), or for Table 2's 3,000 pooled cross-fit crews (where operator-only resampling omits cross-split correlation from reusing the same 73 held-out trials per split).

### W4: Unadjusted Multiple Comparisons Across 20 Post-Hoc Table 2 Intervals, Table 4, and Figure 5
**Severity**: Major
**Evidence Anchor**: table: Table 2
**Confidence**: 5 / 5 — Verified absence of any Holm, Bonferroni, or FWER/FDR multiplicity correction across the manuscript.
Table 2 evaluates 5 policies against M1 across 4 outcomes (20 simultaneous 95% CIs), Table 4 evaluates 5 policies across 3 outcomes (15 simultaneous CIs), and Figure 5 and §5.4 examine 24 sensitivity runs plus barrier exponents 2 to 32. Yet every claim of statistical significance or "detectable" difference rests on unadjusted marginal 95% intervals without Holm-Bonferroni or simultaneous-band control. Multiplicity control is especially important because M4 (with barrier exponent 8) and the 10-split cross-fit were constructed post-hoc after inspecting single-split results (§5.1 [P058], §5.4 [P092]), and §5.4 [P085] shows that M4's ΔEmax effect loses statistical significance at lower barrier exponents (2 and 4).

### W5: Discrepancy Between Eq. (6) Recurrence and M3 Lexicographic Tie-Breaking, Plus Unstated M2v Grid Endpoints
**Severity**: Major
**Evidence Anchor**: equation: Eq. (6)
**Confidence**: 5 / 5 — Verified via Bellman dominance counterexample for non-additive lexicographic (max T_k, sum T_k^2) states.
Section 3.2 [P044] specifies that M1 and M3 locate C*max and E*max via binary search and break ties lexicographically (M1: ΣT^2, then fixed order; M3: Cmax, then ΣT^2, then fixed order). For M1, minimizing additive ΣT_k^2 subject to T_k <= C*max is exact. For M3, however, simultaneously minimizing lexicographic (Cmax, ΣT_k^2) cannot be implemented by the single-value recurrence in Eq. (6) or a single additive DP pass under E_cap: lexicographic (max T_k, ΣT_k^2) violates Bellman's principle of optimality because a prefix with smaller max T and larger ΣT^2 can be beaten after adding a bottleneck station T_k by a prefix with larger max T and smaller ΣT^2. Either M3 performs an undisclosed nested binary search on Cmax within each E_cap step (or maintains Pareto-undominated prefix labels), or tie-breaking is approximate when ties occur. Additionally, M2v omits the explicit endpoints [τ_min, τ_max] used for the 0.05 s grid scan.

### W6: Ambiguous DP-vs-GA Hardware/JIT Parity and Contradictory DP Timing Claims
**Severity**: Major
**Evidence Anchor**: table: Table 3
**Confidence**: 4 / 5 — Directly verified conflicting runtime definitions between Table 3 and §3.2 [P044]; GA compilation backend unstated.
In §3.2 [P044], 62.1 ms is defined as the *combined* median runtime of M1, M2, M3(0.10), and M3(∞) on the 30-crew benchmark, whereas on the 8-core Intel/Windows evaluation workstation (Numba 0.61.2), M1–M3(∞) took 315.7 ms (5× slower) and M4(0.10) took 457.0 ms. Table 3 and §5.3 [P079] instead present "62 ms" directly as the M3(0.10) DP runtime compared against memetic GA budgets (1.0 s and 3.6 s), claiming DP is "16 to 59 times faster" (exact ratios: 16.1× and 58.1×). The manuscript omits what hardware executed Table 3, whether the GA used equivalent Numba JIT compilation or pure Python loops, whether JIT compilation overhead is excluded, and why GA failed cap feasibility in 17% of 80×60 runs despite operating over the exact order-ideal encoding, leaving equal-wall-clock competitiveness unclear.

### W7: Mixed-Effects Regression Uses Unspecified/Pooled Partition, Omits Trial Random Effects, and Mismatches Narrative Level
**Severity**: Major
**Evidence Anchor**: text: §1 [P013] "N = 2,243 task instances across 25 eligible operators from the HA4M benchmark"
**Confidence**: 5 / 5 — Directly audited regression specification, N = 2,243 trial arithmetic, and omitted clustering/variance/tail details.
Five issues limit the exploratory mixed-effects regression in §1 [P013]: (1) N = 2,243 instances across 25 operators (~132 trials × 17 operations) indicates the model pools across training and held-out trials without stating the data partition; (2) task instances are clustered within trials (~132 trials) and operator-operation cells, yet (1 | Trial) random intercepts are omitted; (3) with only 25 Level-2 operators (< 30), the analysis reports asymptotic Wald z and normal 95% CIs without Kenward-Roger/Satterthwaite small-sample correction, omits variance components (τ_0^2, σ^2), and leaves the p-value tail convention unstated (verified in AR1); (4) RULA_centered with Operation fixed effects estimates a *within-operation* association (still subject to between-operator and camera confounding) rather than a *between-operation* grouping mechanism ("leveling station times could therefore group fast, kinematically intense tasks together"); and (5) although non-causality is acknowledged, alternative measurement mechanisms (e.g., faster motions inducing tracking blur or angle shifts) are not examined.

### W8: Operator Exclusion (39%) Conditioned on Held-Out Availability Without Characterizing Excluded Workers
**Severity**: Major
**Evidence Anchor**: text: §5.4 [P094] "Eligibility requires scorable data for all 17 operations in both partitions, which uses the availability (not the values) of held-out data."
**Confidence**: 5 / 5 — Directly observed 16/41 exclusion count and absence of any excluded-vs-included operator diagnostics.
Requiring >= 50% bilaterally scorable frames across all 17 operations in *both* partitions conditions cohort inclusion on held-out trial availability (and it is unstated whether the same 25-operator pool was frozen from seed 0 across the 10 cross-fit splits). Excluding 16 of 41 HA4M operators (39%) leaves a major premise unsupported: the manuscript provides no comparison of excluded versus included operators by camera ID, missingness rate, task speed, or posture severity, so it is unknown whether slower, taller, or more heavily occluded operators were systematically dropped.

### W9: Headline Claims Omit Post-Hoc M4 Status, 22% Harmed-Crew Rate, and M4(0.05) Equivalence Uncertainty
**Severity**: Major
**Evidence Anchor**: text: §6 [P096] "while M4(ε = 0.05) delivered substantial posture protection with no statistically detectable throughput loss."
**Confidence**: 5 / 5 — Directly verified Abstract, Conclusion, Table 2, and §5.1 text discrepancies.
While Table 2 footnote [P058], §5.1 [P061], and Limitation 4 [P092] candidly disclose that M4 and the 10-split cross-fit were post-hoc, that 22% of crews experienced higher held-out Emax under M4(0.10), and that M4(0.05)'s throughput CI [-9.4%, +1.1%] still permits a ~9% loss, the Abstract [P007] and Conclusion [P096] promote M4 as the primary framework without noting its post-hoc status or the 22% harmed rate. Furthermore, Table 2 shows M4(0.10) attains the exact same mean Emax (4.888, ΔEmax = -0.189) as pre-specified M3(0.10) while incurring a larger point-estimate throughput loss (-7.1% vs. -4.6%), and §6 [P096] summarizes M4(0.05) as having "no statistically detectable throughput loss"—an absence-of-evidence claim given a conservative CI spanning -9.4%.

### W10: Undefined Per-Period Worker Exposure Aggregation in Table 4
**Severity**: Minor
**Evidence Anchor**: table: Table 4
**Confidence**: 5 / 5 — Directly observed column header shift between Table 2 (Emax) and Table 4 (peak worker E).
Table 2 evaluates static station peak exposure (Emax), whereas Table 4 compares 4-period dynamic rotation against static M3(0.10) using "Δ peak worker E" without defining mathematically whether worker exposure is averaged over each 500-job period, taken as the maximum over all worker-periods, or accumulated across the 2,000-job shift.

### W11: Effective Split Ratio (66.4% / 33.6%), Missing Interpolation Gap Rule, and Table 1 Provenance
**Severity**: Minor
**Evidence Anchor**: table: Table 1
**Confidence**: 4 / 5 — Directly computed 144/217 = 66.4% and checked Figure 2(b) against Table 1 rightmost column.
Section 4 [P054] labels the split "60% train: 144 trials; 40% held-out: 73 trials," yet 144/217 = 66.4% and 73/217 = 33.6%; the per-operator integer rounding rule producing this ratio should be stated explicitly. In addition, §4 [P054] does not state the frame-gap threshold (e.g., max gap length for interpolation vs. rejection) applied to c < 0.67 frames, and Table 1's caption [P052] omits which partition (train, held-out, or pooled—matching Figure 2(b)'s training bars) underlies the rightmost column ("Time at RULA >= 5 [%]") as well as per-operation instance counts N.

### W12: Visual Conflation in Figure 1 and Orphaned/Misnumbered Artifacts in `paper/figures/`
**Severity**: Minor
**Evidence Anchor**: figure: Figure 1
**Confidence**: 5 / 5 — Directly inspected all seven PNG files in `paper/figures/` against manuscript figure captions.
In Figure 1 (`fig0_framework.png`, Panel 4), the label "ΔDose = -4.22 s/job (-6.43 pp)" places -6.43 percentage points in parentheses directly after dose in seconds per job, visually conflating two distinct metrics (`Δ dose` and `Δ time RULA >= 5`). Additionally, `paper/figures/` retains two obsolete PNGs (`fig2_pareto_cmax_emax.png` reporting single-split "60,000 runs" and "3.5%" loss; `fig4_sensitivity_forest.png` showing 18 variants labeled "Figure 4") alongside mismatched filenames (`fig5_frontier.png` for Figure 3, `fig3_paired_differences_ci.png` for Figure 4, `fig6_forest.png` for Figure 5).

### Detailed Comments

**1. Exact Dynamic Programming Formulation and Verification (M1–M4, M2v)**
The poset lattice DP formulation over J(P) (75 order ideals, 22 Hasse edges, 401,307 station mappings × 720 permutations = 288,941,040 states) is algebraically verified and well motivated. In M2v, the parametric target trick Σ(T_k - τ)^2 = Σ(T_k - T_mean)^2 + m(T_mean - τ)^2 yields an exact worst-case additive approximation error of 6 × (0.05/2)^2 = 0.00375 s^2 before polishing. As detailed in W5, however, M3's tie-breaking tuple (Cmax, ΣT^2) conflicts with the single-pass recurrence in Eq. (6), and M2v omits grid endpoints. In addition, the exact runtime benchmark needs reconciliation (W6): Abstract [P007], Table 3 [P077], and Conclusion [P096] quote 62 ms, whereas §3.2 [P044] reports 62.1 ms as a *combined* M1–M3(∞) time on one setup and 315.7 ms (M4: 457.0 ms) on the Intel/Windows Numba workstation. Note also that Table 2's M4(0.00) Emax difference (5.022 - 5.077 = -0.055 vs. reported -0.054) reflects minor 3-decimal rounding of unrounded means, and all Table 2 relative throughput deltas match (T - T_M1)/T_M1 to 0.1 pp.

**2. Train / Held-Out Split Boundary and Operator Eligibility**
Optimization parameters (DAG, t, E, hae) do not leak held-out values, and single-split retention from training (-0.404) to held-out (-0.207, 51%) in §5.1 [P061] provides an honest diagnostic of finite-sample optimization optimism (explaining the 22% harmed rate). Still, three boundary issues remain: (i) evaluating "new trials of known operators" limits external generalization (§5.4 [P093]), while conditioning eligibility on held-out availability excludes 39% of operators without diagnostic comparison (W8); (ii) the deterministic per-operator split yields 144/73 (66.4%/33.6%) rather than 60/40 (W11); and (iii) in the 10-split cross-fit (3,000 crews), it is unclear whether the 25-operator eligibility set and precedence DAG were re-derived per split or held fixed from seed 0.

**3. Discrete-Event Simulation Equivalence and CRN Discipline**
Replacing SimPy overhead with a mathematically equivalent tandem-line recursion with Common Random Numbers is sound in principle for B = 2 serial lines, provided the blocking protocol, boundary conditions, CRN indexing rule, and rotation period-switch behavior are explicitly documented (W2). Given only 1–2 held-out instances per (operator, operation) cell (§5.4 [P094]), the simulated queue understates real within-operator execution variability, which likely makes throughput gaps appear slightly sharper than under parametric or bootstrapped within-cell variance.

**4. Owen Pigeonhole Bootstrap Diagnostics, Coverage, and Multiple Testing**
Comparing Owen pigeonhole against naive resampling demonstrates why operator-level clustering is indispensable (9.8× CI width ratio: 0.393 / 0.040 = 9.825). Yet pushing product weights to six dimensions creates severe weight sparsity (45/1000 positive crews; Kish ESS = 23.5 < 30 in Figure 4(b)), over-covers in realistic variance regimes (99.0–99.2%), and becomes critically sparse on 300-crew rotation experiments and 84-crew camera subsets (W3). Moreover, across 20 simultaneous endpoints in Table 2 (post-hoc M4), 15 in Table 4, and 24 in Figure 5, no Holm-Bonferroni or simultaneous multiplicity control is applied (W4).

**5. Calibration Confounding, GA Comparison, Mixed Model, and Reporting Completeness**
The failed a-priori camera equivalence test (14.7° apart) and two null within-camera subgroups ('000124702712': [-0.601, +0.001]; '000099302712': [+0.089, CI [-0.171, +0.743]]) remain the central empirical threat to internal validity, made more acute by omitting the 17°, θ0 ± 5°, and per-trial standing-baseline sensitivities (W1). The GA comparison (W6) lacks compilation/hardware parity, and the exploratory mixed-effects model (W7) omits trial random effects, small-sample df adjustment, variance components, and tail convention.

Synthesizing statistical reporting completeness (narrative criterion-bound check, without numeric scoring):
- *Descriptive statistics*: PARTLY_COMPLETE — Table 1 reports means ± SDs in train/held-out, but omits cell-level instance counts N and partition scope for the rightmost column (affects clarity/completeness).
- *Effect sizes*: COMPLETE — Standardized/interpretable units (RULA points, s/job, pp, % throughput, exp(β)-1) reported throughout.
- *Confidence intervals*: PARTLY_COMPLETE — 95% Owen pigeonhole CIs reported across Tables 2 and 4 and Figures 3–5, but without multiplicity control (Holm), without cross-split variance modeling in Table 2, and with severe ESS degradation unquantified in Table 4 and subgroup analyses (affects substantive inference).
- *Assumption checks*: PARTLY_COMPLETE — MC pigeonhole validation and scoring-variant re-scoring are thorough, but mixed-model normality/homoscedasticity/trial-clustering checks, blocking-protocol assumptions, and pitch-calibration sensitivity checks are missing (affects substantive replication).
- *Power or precision justification*: PARTLY_COMPLETE — No a-priori power/precision analysis for the 25-operator pool or 9-operator within-camera cohort; post-hoc CI widths clarify precision in Table 2 and Figure 5.
- *Missing-data handling*: PARTLY_COMPLETE — Non-imputation of missing frames is stated, but interpolation gap thresholds and characteristics of the 16 excluded operators are omitted (affects selection-bias assessment).
- *Format and table requirements*: PARTLY_COMPLETE — Tables are clean, but Table 1/4 footnotes omit provenance/aggregation definitions and Figure 1/obsolete PNGs create minor inconsistencies.
- *Red-flag follow-up*: PARTLY_COMPLETE — Uncorrected multiple comparisons (Table 2/4/Fig. 5), Level-2 N = 25 HLM Wald z without KR/Satterthwaite, and unstated tail convention in §1 [P013] remain unresolved; `[P013]` p = 4.66 × 10^-6 matches two-tailed normal z = -4.58 within rounding (`AR1`).

### Questions for Authors

1. **Calibration Sensitivity Matrix (W1)**: Please restore and report full 95% pigeonhole CIs for the omitted camera calibration sensitivities (global α = 17°, anchor perturbations θ0 ± 5°, and per-trial standing baselines) on both single-split and cross-fit outcomes, and clarify why both within-camera cohorts include zero while camera-neutralized exposure excludes zero.
2. **Digital Twin & CRN Specification (W2)**: Please state the exact finite-buffer blocking rule (blocking-after-service vs. communication blocking), write out the event-equivalent recursion equations, report how many crews/policies were verified against SimPy (max diff 0.0), specify the CRN indexing key across policies, and document how WIP is handled at 500-job rotation switches.
3. **Bootstrap ESS & Cross-Fit Validity (W3)**: Please report median/5th-percentile positively weighted crew counts, Kish ESS, and degenerate replicate rates for Table 2 (3,000 crews), Table 4 (300 crews), and the '000099302712' subgroup, and justify applying operator-only weights across overlapping 10-split cross-fit folds without resampling held-out trials (or verify via MC simulation with non-linear DP contrasts and trial-level correlation).
4. **Multiplicity Control & Post-Hoc Framing (W4, W9)**: Please apply Holm-Bonferroni (or simultaneous bands) across Table 2 and Table 4 comparisons, and clearly mark M4 and the 10-split cross-fit as post-hoc (alongside the 22% harmed rate and identical Emax = 4.888 vs. M3(0.10)) in the Abstract and Conclusion, while rephrasing the M4(0.05) throughput claim to reflect its [-9.4%, +1.1%] uncertainty.
5. **DP Tie-Breaking & GA Parity (W5, W6)**: Please clarify how M3 enforces lexicographic (Cmax, ΣT^2) tie-breaking without violating Bellman optimality in Eq. (6), state M2v's τ-grid endpoints, and confirm identical hardware and Numba/JIT settings between Exact DP and the memetic GA in Table 3 while reconciling 62.1 ms vs. 315.7 ms.
6. **Mixed-Effects Model & Excluded Operators (W7, W8, W11)**: Please specify which data partition yielded N = 2,243 in §1 [P013], add trial-level random effects and Kenward-Roger/Satterthwaite small-sample inference (plus variance components and tail convention), summarize the 16 excluded operators vs. the 25 eligible operators, and document the interpolation gap rule and per-operator split rounding behind 144/73 (66.4%/33.6%).

## Arithmetic Receipts

### AR1
procedure_id: p_from_test_statistic
evidence_anchor: text: §1 [P013] "β = −0.0577, SE = 0.0126, z = −4.58, p = 4.66 × 10−6, 95% CI [−0.0825, −0.0330]"
reported_inputs: test_family = z; statistic_value = -4.58; df = none (normal z approximation); reported_p = 4.66e-6; beta = -0.0577; SE = 0.0126; N = 2243
assumptions: standard normal reference distribution for mixed-effects Wald z-statistic; tail convention unstated in manuscript text (no silent two-tailed default)
derivation: for reported z = -4.58 (3-sig-fig rounding interval [-4.585, -4.575)), two-tailed normal p = erfc(4.58/sqrt(2)) = 4.6498e-6 (interval [4.539e-6, 4.763e-6], matching 4.6639e-6 from unrounded beta/SE = -4.5794) and one-tailed normal p = 0.5*erfc(4.58/sqrt(2)) = 2.3249e-6 (interval [2.270e-6, 2.382e-6])
derived_value_or_range: two-tailed: 4.65e-6 (z-rounding interval [4.54e-6, 4.76e-6]; 4.66e-6 from unrounded beta/SE); one-tailed: 2.32e-6 (z-rounding interval [2.27e-6, 2.38e-6])
comparison_rule: reported_p = 4.66e-6 falls inside the two-tailed z-rounding interval [4.54e-6, 4.76e-6] (consistent under two-tailed) but is outside and twice the one-tailed interval [2.27e-6, 2.38e-6] (mismatch under one-tailed); because tail_convention is unstated and tail choice flips the verdict, #610 classifies status as not_computable
status: not_computable
not_computable_reason: tail_ambiguous
tail_convention: unstated

### AR2
procedure_id: grim
evidence_anchor: text: Table 1 [TABLE 1] "3.89 ± 0.67"
reported_inputs: reported_mean = 3.89; reported_sd = 0.67; n = unavailable (only partition trial totals 144 train and 73 held-out are stated, not valid instance counts per operation)
assumptions: Table 1 RULA entries are unweighted means of continuous per-trial frame-averaged RULA scores rather than single integer-valued discrete item responses, and per-operation instance counts N are unstated
derivation: GRIM reachability requires an integer-valued discrete scale with known granularity and known item-specific analytic N; neither the per-operation sample size N nor discrete trial-level granularity is available from Table 1
derived_value_or_range: not computable outside discrete-scale known-N GRIM domain
comparison_rule: outside bounded GRIM prerequisite domain (missing cell N and continuous trial-averaged RULA means)
status: not_computable
not_computable_reason: analytic_n_ambiguous
