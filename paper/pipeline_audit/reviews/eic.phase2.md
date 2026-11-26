contract_role: eic
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: warn
trigger: "Localized exposition ambiguities, minor notation or terminology slips (such as imprecise phrasing around exposure versus injury risk), dense or suboptimally formatted tables or figures, or minor proceedings-style discrepancies correctable via copyediting and minor revision."

### D6: venue_fit_and_contribution
score: warn
trigger: "Core contribution clearly fits IEOM Bangladesh 2026 and is broadly supported by the stated methodology, yet framing nuances—such as mildly inflated practical takeaways, under-stated boundary conditions, or incomplete positioning against adjacent assembly line balancing and ergonomics studies—require tightening during minor revision."

## Review Body

### Recommendation

- [x] Minor Revision

### Confidence Score

4 — Senior Industrial Engineering conference proceedings editor and Operations Research area chair experienced in assembly line balancing, occupational ergonomics (RULA), discrete-event simulation, and IEOM full-paper editorial readiness. Calibration status: `NOT_CALIBRATED`.

### Summary Assessment

This submission integrates markerless 3D skeletal kinematics from the public HA4M benchmark (217 trials, 25 eligible operators), exact dynamic programming over the distributive lattice of precedence order ideals J(P), trace-driven discrete-event simulation with finite intermediate buffers, and Owen's (2007) pigeonhole bootstrap extended to six-member crews. The problem, methods, and scholarly references align directly with IEOM Bangladesh 2026's readership across production systems, human factors, and applied optimization. Notably, the paper contributes useful empirical evidence challenging two common industrial engineering heuristics—duration-based workload smoothing (M2/M2v) and naive cyclic job rotation—while achieving substantial reductions in peak postural exposure and high-posture dose through exact combinatorial balancing.

From an editorial oversight perspective, the manuscript shows commendable scientific candor inside the body text: camera–operator confounding and unvalidated posture scores appear in the Abstract, Section 1 explicitly avoids causal claims for the duration–RULA association, Table 2 and Limitation 4 disclose that M4 and the 10-split cross-fit were post-hoc, and Section 5.4 documents six clear methodological boundaries. Nevertheless, minor revision is warranted to tighten positioning and cross-surface consistency before proceedings publication. Specifically, the Abstract, Figure 1, and Conclusion omit the post-hoc status of M4/cross-fit and the known-operator evaluation boundary; Section 5.1 and the Conclusion overextend practical M4(0.05) equivalence and factory-deployment advice; Figure 1, Figure 4(b), and Figure 5 contain localized attribution and split-labeling ambiguities; and Sections 3.1–3.3 exhibit symbol collisions (`w`, `B`/`R`) and an under-specified buffer-blocking and arrival protocol.

### Strengths

#### S1: Strong IEOM Bangladesh 2026 venue alignment and well-defined literature gap

- **Evidence Anchor**: text: Section 2 [P024], "these models treat task ergonomic penalties as worker-invariant lookup constants, overlooking that two operators performing the identical assembly task exhibit distinct joint kinematics"

The paper directly addresses a core industrial engineering and human-factors challenge suited to IEOM Bangladesh 2026, accurately synthesizing classical and contemporary ergonomic assembly line balancing studies (Scholl 1999; Otto and Scholl 2011; Battini et al. 2016; Abdous et al. 2023, 2025; Alfaro-Pozo and Bautista-Valhondo 2024) alongside vision-based ergonomics work (Cicirelli et al. 2022; Scataglini et al. 2025) to isolate a clear methodological gap around worker-specific empirical kinematics.

#### S2: Transparent internal disclosure of post-hoc design and methodological boundaries

- **Evidence Anchor**: text: Section 5.4 Limitation 4 [P092], "The composite M4 formulation and cross-fitting protocol were developed post-hoc following initial single-split findings and require prospective validation on external manufacturing benchmarks."

Unlike many applied modeling manuscripts that obscure exploratory model selection or sensor limitations, the authors explicitly disclose camera–operator confounding and unvalidated posture scoring in the Abstract, distinguish associative from causal evidence in Sections 1 and 5.3, document post-hoc M4/cross-fit development in Table 2 and Limitation 4, and provide a dedicated AI-use statement (`[P099]`–`[P100]`).

#### S3: Clear graphical presentation and statistical restraint on trade-off interpretation

- **Evidence Anchor**: figure: Figure 3 (fig5_frontier.png), exposure-throughput trade-off plot with 95% Owen pigeonhole CIs

The five figures are crisp, readable, and adhere to proceedings publication standards. In particular, Figure 3 pairs point estimates across policies with two-dimensional 95% Owen pigeonhole confidence intervals, while Section 5.2 (`[P066]`) explicitly cautions readers not to interpret overlapping intervals as a statistically established Pareto frontier.

#### S4: Compelling practical counter-evidence on workload smoothing and naive job rotation

- **Evidence Anchor**: table: Table 4 [P081], operator rotation versus static M3(0.10) digital twin comparison across 300 crews

For IEOM practitioners and researchers, demonstrating that traditional duration smoothing (`M2`/`M2v`) yields no detectable posture benefit while naive cyclic rotation cuts throughput by 31.2%—nearly matching a fixed mismatched control (`−34.4%`)—provides high-value, actionable insight into why operator–task kinematic matching outperforms time-only heuristics in the studied setting.

### Weaknesses

### W1: Post-hoc M4/cross-fit status and known-operator scope omitted from Abstract, Figure 1, and Conclusion

- **Severity**: Minor
- **Evidence Anchor**: text: Abstract [P007], "Across 10 cross-fit splits (3,000 crews), the composite posture-dose policy M4(ε = 0.10) lowers peak exposure by 0.189 RULA points"
- **Confidence**: 5 — direct verification across Abstract [P007], Objectives [P018], Figure 1, Table 2 [P058], Section 4 [P054], Section 5.4 [P092]–[P093], and Conclusion [P096]

Although Table 2 (`[P058]`) and Limitations 4–5 (`[P092]`–`[P093]`) honestly state that M4 and the 10-split cross-fit were designed post-hoc and that out-of-sample evaluation tests only new trials of known operators, those qualifiers are omitted from the Abstract (`[P007]`), Objectives (`[P018]`), Methods 3.1 (`[P039]`), Figure 1 (which highlights `"Proposed M4(ε)"` and `"Validated Outcomes (M4, ε = 0.10)"`), and Conclusion (`[P096]`). Readers relying on headline sections alone cannot tell that the pre-specified primary formulation was `M3(0.10)` on the single split (`seed-0`) or that generalization to unseen workers was not evaluated. Briefly adding both qualifiers to the Abstract, Section 3.1, Figure 1, and Conclusion will align headline positioning with the disclosed study design.

### W2: Overextended deployment advice and equivalence phrasing for M4(0.05) in Section 5.1 and Conclusion

- **Severity**: Minor
- **Evidence Anchor**: text: Section 6 [P096], "while M4(ε = 0.05) delivered substantial posture protection with no statistically detectable throughput loss."
- **Confidence**: 5 — direct comparison of Section 5.1 [P061], Table 2 [P058], and Conclusion [P096]

Section 5.1 (`[P061]`) issues prescriptive plant advice (`"plants prioritizing zero statistically detectable throughput loss should deploy M4(0.05)... whereas facilities willing to trade 7.1% throughput for maximum worker protection should select M4(0.10)"`), while the Conclusion (`[P096]`) claims M4(0.05) delivered substantial protection with `"no statistically detectable throughput loss"` without reiterating the `−4.0%` point estimate or the `95% CI [−9.4%, +1.1%]` reported in Section 5.1 and Table 2. Because non-significance under a wide clustered CI (`median Kish ESS = 23.5`) is not equivalence to zero throughput loss—and because M4 was designed post-hoc on a synthetic tandem recombination of 25 known laboratory subjects with unvalidated posture scores and a 22% harmed-crew rate under `M4(0.10)`—the factory deployment wording and Conclusion summary should be tempered and accompanied by the numeric CI bounds and practical meaning of a `0.189` shift on an ordinal 1–7 RULA scale.

### W3: Runtime and metric attribution discrepancies in Figure 1 (system framework)

- **Severity**: Minor
- **Evidence Anchor**: figure: Figure 1 (fig0_framework.png), panel (2) M4(ε) runtime label and panel (4) ΔDose summary line
- **Confidence**: 5 — direct inspection of fig0_framework.png compared against Section 3.2 [P044], Table 2 [P058], and Table 3 [P077]

Two summary labels in Figure 1 conflict with the body text and tables. First, panel (2) places `"Exact DP: 62 ms median/crew"` directly beneath `"Proposed M4(ε)"`, whereas Section 3.2 (`[P044]`) and Table 3 (`[P077]`) indicate that `62.1 ms` applies to the 30-crew `M1–M3` GA comparison benchmark, while `M4(0.10)` required `457.0 ms` (`229.5 ms` for the M4 call; `315.7 ms` for `M1–M3(∞)`) on the evaluation workstation (and the Abstract and Conclusion similarly quote `62 ms` without noting the hardware/model difference). Second, panel (4) combines `"ΔDose = −4.22 s/job (−6.43 pp)"` onto one line, conflating cumulative high-posture dose (`s/job`) with the change in pooled share of time at `RULA ≥ 5` (`−6.43 pp`), which are distinct metrics in Table 2. Clarifying both labels in Figure 1 and explaining the `62 ms` vs. `315.7 ms` / `457.0 ms` hardware context in Section 3.2, Abstract, and Conclusion will remove reader confusion.

### W4: Ambiguous non-degeneracy threshold span across Kish ESS in Figure 4(b)

- **Severity**: Minor
- **Evidence Anchor**: figure: Figure 4(b) (fig3_paired_differences_ci.png), Non-degeneracy threshold line at 30 spanning Kish ESS bar
- **Confidence**: 5 — direct visual inspection of fig3_paired_differences_ci.png and caption [P071]

In Figure 4(b), the horizontal dashed line labeled `"Non-degeneracy threshold (≥ 30)"` extends across the entire panel over both `"Positively weighted crews"` (median `45.0`) and `"Kish effective sample size (ESS)"` (median `23.5`). Because `23.5` falls below `30`, readers inspecting the graphic without prior familiarity with the bootstrap diagnostics can easily misread the plot as indicating that Kish ESS failed the non-degeneracy criterion, when `≥ 30` applies to positively weighted crews. Restricting the threshold segment (or annotation) to the positively-weighted-crews bar and explicitly stating the distinction in caption `[P071]` will resolve this ambiguity.

### W5: Ambiguous "primary" designation, missing split scope, and internal stage label in Figure 5

- **Severity**: Minor
- **Evidence Anchor**: text: Figure 5 caption [P074], "Row 1 reports the Stage 8 split-comparison analytic bootstrap for seed 0"
- **Confidence**: 5 — direct inspection of fig6_forest.png and caption [P074] against Figure 4 [P071] and Table 2 [P058]

Figure 5 (`fig6_forest.png`) labels the 10-split cross-fit `M3(0.10)` row `"Cross-fit (primary pooled)"` alongside Row 1 `"Pre-specified single split"`, which conflicts with Figure 4 caption `[P071]` (`"seed-0 primary"`) and with Limitation 4's statement that the cross-fit was post-hoc; meanwhile, `M4` is absent from all 24 rows of Figure 5 despite serving as the Abstract and Table 2 headline model. Additionally, caption `[P074]` references `"Stage 8"`—an unexplained internal workflow label—and neither Figure 5 nor `[P074]` specifies which split (`seed-0`) generated the `Baselines, ablations & placebo` (`M2 +0.014` vs. Table 2's `+0.026`), `Camera confound controls`, and `RULA scoring variants` rows. Standardizing the `"pre-specified"` vs. `"post-hoc cross-fit"` naming, removing `"Stage 8"`, and stating the split scope in `[P074]` will make the diagnostic summary fully self-contained.

### W6: Symbol `w` overloaded between assembly task (Section 3.1) and operator (Section 3.2)

- **Severity**: Minor
- **Evidence Anchor**: text: Section 3.2 [P042], "station k is staffed by some operator w ∈ U (U contains the operators used so far, not the remaining ones)"
- **Confidence**: 5 — direct inspection of Sections 3.1–3.2 [P037]–[P043]

In Section 3.1 (`[P037]`–`[P038]`), `w` indexes an assembly task (`t[w, π(k)]`, `E[w, π(k)]`, `w ∈ Sk`), whereas in Section 3.2 (`[P042]`–`[P043]`), `w` switches to indexing an operator (`w ∈ U`, `T(I∖I′, w)`), while Section 3.3 (`[P048]`) uses `o` for operator (`a_o`, `o_ck`). Standardizing on distinct symbols (e.g., `a` or `j` for assembly task and `w` or `o` exclusively for operator) across Equations (1)–(7) and Figure 1 will prevent unnecessary notation friction.

### W7: Symbol `B` overloaded for finite buffer capacity and bootstrap replicates alongside `R`

- **Severity**: Minor
- **Evidence Anchor**: text: Section 1.1 [P020], "Implement Owen's (2007) pigeonhole bootstrap, extended to six-member crews (R = 2,000 replicates)"
- **Confidence**: 5 — direct inspection of [P019], [P020], [P046], [P047], [P071], and [P074]

Bootstrap replicate count is denoted `R = 2,000` in Sections 1.1 (`[P020]`), 3.3 (`[P047]`), Figure 1, and Figure 4(a)'s y-axis, but switches to `B = 2,000` and `B = 1,000` in the captions of Figures 4 (`[P071]`) and 5 (`[P074]`), colliding with `B = 2` defined throughout (`[P019]`, `[P030]`, `[P046]`) as the finite intermediate buffer capacity. Using `R` consistently for bootstrap replicates and reserving `B` for buffer capacity eliminates the clash.

### W8: Incomplete operational specification of the simulated tandem line in Section 3.3

- **Severity**: Minor
- **Evidence Anchor**: absence: Section 3.3 [P046] — expected job-arrival protocol (saturated source vs. interarrival rate) and buffer-blocking discipline (blocking-after-service vs. before-service); checked Sections 1.1, 3.3, 5.3, and Figure 1
- **Confidence**: 5 — verified absence of arrival/blocking assumptions across Sections 1.1, 3.3, 5.3, and Figure 1

Section 3.3 (`[P046]`) specifies a 6-station tandem line with `B = 2` intermediate buffers, Common Random Numbers, a 200-job warm-up, and 2,000 completed jobs, and notes `"an event-equivalent recursion that reproduces SimPy exactly"`, yet does not state whether Station 1 operates under saturated/infinite supply or stochastic job arrivals (`"demand streams"`), how held-out trial task times are sampled per job (e.g., bootstrap/empirical draw with replacement across held-out trials per operator–task cell), or whether finite buffers enforce blocking-after-service. Clarifying these rules—and noting which runs used the recursion versus SimPy directly (`[P080]`)—will strengthen reproducibility and venue readiness for operations research readers.

### W9: Table 1 and Figure 2(b) omit caption caveats regarding absolute RULA inflation

- **Severity**: Minor
- **Evidence Anchor**: table: Table 1 [P052], Time at RULA ≥ 5 [%] column lacking footnote on fixed muscle-use inflation
- **Confidence**: 5 — cross-check of Table 1 [P052], Figure 2 [P065], Table 5 [P086], and Limitation 1 [P089]

Limitation 1 (`[P089]`) rightly cautions that fixed unobservable terms such as muscle-use `+1` inflate absolute posture levels (raising M1 `time at RULA ≥ 5` from `7.6%` to `41.1%` in Table 5) so `"absolute percentages (including Table 1) should not be interpreted, only differences between models"`. However, neither Table 1 (`[P052]`) nor Figure 2(b) (`fig1_skeleton_rula_timeseries.png` / `[P065]`) carries a footnote or caption caveat explaining this dependence, leaving early-section readers likely to interpret the `18.5%–64.6%` rates at face value as absolute ergonomic risk levels. Adding a one-line footnote/caption note to Table 1 and Figure 2 will prevent misreading.

### W10: Unfinished human validation phrasing in Limitation 1

- **Severity**: Minor
- **Evidence Anchor**: text: Section 5.4 Limitation 1 [P089], "A 100-frame double-blind validation sample has been curated but awaits human panel scoring."
- **Confidence**: 5 — direct reading of Section 5.4 Limitation 1 [P089]

Reporting in a full conference paper submission that a validation sample `"awaits human panel scoring"` reads like an interim project-status note rather than a finalized proceedings disclosure. In camera-ready revision, the authors should rephrase this cleanly as planned future validation work (or report completed panel results if scored prior to publication).

### Detailed Comments

#### Journal Fit
The paper is a strong thematic fit for IEOM Bangladesh 2026 (Full Conference Paper). It bridges core Industrial Engineering and Operations Management topics—assembly line balancing, worker assignment, occupational ergonomics, discrete-event simulation, and robust statistical evaluation—and cites the appropriate canonical literature across both communities. At 5,689 words with numbered sections, structured figures/tables, acknowledgements, availability disclosures, and author biographies, it conforms closely to IEOM full-paper formatting expectations.

#### Originality
Integrating operator-specific empirical joint kinematics from 3D depth tracking directly into an exact distributive lattice dynamic program (`J(P)`), followed by finite-buffer digital twin evaluation and Owen's (2007) multi-way pigeonhole bootstrap extended to six-member crews, represents a distinctive, non-trivial methodological synthesis beyond standard lookup-table ergonomic ALBP papers. The empirical falsification of duration smoothing (`M2`/`M2v`) and naive cyclic job rotation adds further scholarly novelty.

#### Significance
Showing that classical workload leveling (`M2`) and naive rotation degrade throughput without detectable posture protection—while worker-aware exact balancing (`M3`/`M4`) yields consistent out-of-sample reductions in peak posture and high-posture time—offers meaningful insights for human-centered manufacturing design. At the same time, the authors should calibrate the practical magnitude of a `0.189`-point mean RULA shift (and the 22% harmed-crew rate under `M4(0.10)`) more conservatively, avoiding prescriptive shop-floor deployment directives (`"should deploy M4(0.05)"`) until external multi-camera factory trials and human expert scoring corroborate the kinematic model.

#### Structural Coherence
The IMRaD narrative flows logically from empirical motivation (`[P013]`) through mathematical formulation, data preprocessing, out-of-sample cross-fitting, algorithmic benchmarking, rotation experiments, and robustness diagnostics. Two localized structural cleanups will make the hierarchy seamless: (1) harmonize `"primary"` vs. `"post-hoc"` labeling consistently across Abstract, Section 3.1, Table 2, Figure 1, Figure 4, Figure 5, and Conclusion; and (2) introduce the per-camera eligible operator breakdown (`9` vs. `16`) and the source of the `17°` documented pitch baseline (`[P054]`) upfront in Section 4 rather than deferring the cohort sizes to Limitation 2 (`[P090]`) and Figure 5.

#### Title & Abstract
The title accurately reflects the manuscript's components without overclaiming clinical injury prevention. The Abstract (`[P007]`) efficiently summarizes dataset scale, methodology, main numeric outcomes, and two critical caveats (camera confounding and unvalidated posture scores), and would become fully balanced by adding brief clauses noting that `M4` and the 10-split cross-fit were post-hoc and that held-out evaluation tests known operators rather than unseen workers (plus clarifying the `62 ms` benchmark scope).

#### Conclusion
The Conclusion (`[P096]`) aligns well with the empirical sections overall, including non-causal caveats on `M2/M2v` and rotation. However, it repeats `"no statistically detectable throughput loss"` for `M4(0.05)` without the `−4.0%` (`[−9.4%, +1.1%]`) interval, omits the post-hoc and known-operator qualifiers, and cites `62 ms` without specifying the `M1–M3` 30-crew benchmark. Revising those three phrases will ensure complete proportionality between the Conclusion and Sections 3.2 and 5.4.

#### Minor Formatting & Reference Notes
1. In Section 3.1–3.2 (`[P032]`, `[P044]`) and Section 5.4 (`[P085]`), consider briefly explaining the scale-free normalization formula for `M4` (or summarizing the exponent sweep `2..32` in a compact note) and citing Birkhoff's Representation Theorem / Kish ESS for completeness.
2. In Section 4 (`[P054]`), summarize the primary exclusion reasons for the 16 non-eligible HA4M operators alongside the `9` (`000099302712`) and `16` (`000124702712`) camera split.
3. Ensure the Data and Code Availability statement (`[P102]`) provides a persistent repository placeholder or archival plan prior to camera-ready submission, and note `[P116]` (`Hignett and McAtamney 2000`) is cited only for background (REBA is not used empirically, which is acceptable).

### Questions for Authors

1. **Pre-specified vs. post-hoc hierarchy**: Can you clarify cleanly across the Abstract, Figure 1, Figure 4, Figure 5, and Conclusion that `M3(0.10)` on the single `seed-0` split was the pre-specified primary endpoint, while `M4(ε)` and the 10-split cross-fit are post-hoc exploratory analyses—and confirm how `M4(0.10)` performs on the pre-specified `seed-0` split as well as `M3(0.10)`?
2. **Runtime comparison (`62 ms` vs. `315.7 ms` / `457.0 ms`)**: What hardware/software environment produced the `62.1 ms` median runtime in Table 3 relative to the `315.7 ms` (`M1–M3(∞)`) and `457.0 ms` (`M4(0.10)`) workstation timings in Section 3.2, and can you state both environments explicitly where `62 ms` is highlighted (Abstract, Figure 1, Table 3, Conclusion)?
3. **Digital twin specification (`Section 3.3`)**: Could you briefly state the Station 1 arrival/supply model, finite-buffer blocking rule (`B = 2`), and per-job held-out task-time sampling mechanism in Section 3.3, and clarify which experiments ran directly in SimPy versus the event-equivalent recursion?
4. **Camera cohort split (`Section 4`)**: Why were 16 of the 41 HA4M operators excluded by the `≥ 50%` bilateral scorable-frame filter, and what are the exact eligible operator counts (`9` vs. `16`) per camera in Section 4?
5. **Status of the 100-frame human validation sample (`Limitation 1`)**: Will the human panel scoring be completed prior to the IEOM Bangladesh 2026 camera-ready deadline, or should `"awaits human panel scoring"` be reframed as planned future validation?
