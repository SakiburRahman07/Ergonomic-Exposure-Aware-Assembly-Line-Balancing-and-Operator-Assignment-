# Editorial Decision Package — Stage 3

## Manuscript Information
- **Title**: Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment: Integrating 3D Skeletal Kinematics, Exact Lattice Dynamic Programming, and Stochastic Digital Twins
- **Manuscript ID**: `ieom2026-pipe-001` (`paper_draft_v2`, `sha256: 84616c650afb92a2aab21d78976b403c9c2ee46ef9dce59c7392fa1f1bbac640`)
- **Submission Date**: 2026-11-26
- **Decision Date**: 2026-11-26
- **Review Round**: Round 1 (5-seat Sprint Contract v2 Peer Review)
- **Target Venue**: `IEOM Bangladesh 2026` (Track: `none given`, Article Type: `Full Conference Paper`; `#684` criteria binding: `criteria_binding_unavailable`)

## Review Panel Provenance (#540/#740)

- **Typed artifact**: `paper/pipeline_audit/reviews/panel_provenance.json`
- **Panel ID**: `ieom2026-pipe-001-round1`
- **Contract**: `reviewer/reviewer_full/v2` (`lf sha256: d958bc2ade7d9d154954c33fd424766697a8b6ef664854800a3106d804ee7e5c`, Windows CRLF checkout `900290ba23430f802dd6a880a29eb7018ac07a38b9d6019288ebe735dfcdb300`)
- **Fresh-context scope**: `within_panel_attempt_only`

| Seat | Role ID | Actor type | Context ID | Peer outputs visible | Model family | Provider | Human reviewer ID |
|---|---|---|---|---|---|---|---|
| EIC | eic | model | cc2beebf-be4c-485c-8044-f589052a7065 | false | unknown | unknown | null |
| R1 | methodology | model | ea24ca17-b83d-452e-8e6b-111e56851da5 | false | unknown | unknown | null |
| R2 | domain | model | 4f23e976-b057-4aca-bc7a-97cd4f59937f | false | unknown | unknown | null |
| R3 | perspective | model | 26ff66a3-ad0f-4fac-9cd2-8daa11bcf0ce | false | unknown | unknown | null |
| DA | da | model | a22df608-2566-4021-88db-4c5eea2f74dd | false | unknown | unknown | null |

| Provenance axis | Status (`true` / `false` / `unknown`) |
|---|---|
| Role-separated | `true` |
| Within-panel invocation-context separation | `true` |
| Blind to peer outputs | `true` |
| Model-family distinct | `unknown` |
| Provider distinct | `unknown` |
| Human-reviewer distinct | `false` |

- **Binary independence claim**: Not computed. Persona or role diversity proves only `role_separated`; do not relabel the panel as independent.
- **Correlated-error disclosure**: All five panel seats ran on the same active session runtime (`ARS_CROSS_MODEL` not enabled; `model_family`/`provider` recorded as `unknown` rather than inferred). Role separation, distinct invocation contexts, and peer-output blinding do not establish independent error processes; correlated reasoning biases across seats remain possible.

---

## Decision

### Major Revision

dimension_verdicts: [D1=block, D2=block, D3=block, D4=warn, D5=warn, D6=warn]
fired_conditions: [F2, F3, F5]
da_critical_adjudications: []
editorial_decision=major_revision

*(Mechanical Sprint Contract derivation: three mandatory dimensions — `D1: methodology_rigor`, `D2: domain_accuracy`, `D3: argumentative_coherence` — scored `block` [`repairable`], triggering `F2` [severity 90] and `F3` [severity 70] -> `major_revision`. Zero `CRITICAL` rows were filed by the Devil's Advocate, and eight `MAJOR` rows `M1..M8` are integrated in synthesis below.)*

---

## Blocking Issues (Top 3 Decision-Bearing Blockers in Source Order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| R1 | Camera–laboratory confounding (`14.7°` pitch gap) omits required pitch-calibration sensitivities (`17°`, `θ0 ± 5°`, per-trial baseline) and omits from §5.4 prose that the 16-operator cohort (`[−0.601, +0.001]`) also spans zero alongside the 9-operator cohort (`[+0.089]`). | R1 (`W1`), R2 (`W3`), DA (`M2`) | `absence: Section 5.4 and Figure 5 — expected RULA and ΔEmax sensitivity bounds under global 17° pitch, θ0 ± 5° offset, and per-trial standing baseline; checked §4 [P054], §5.4 [P085]–[P090], Table 5, and Figure 5` | R1 |
| R2 | Unspecified 3D-joint-to-RULA mapping and unobservable fixed assumptions (`muscle-use +1`) eliminate AL1 (`0%`), inflate baseline `RULA >= 5` five-fold (`41.1%` vs. `7.6%`), and leave expert RULA validation unfinished (`"awaits human panel scoring"`). | R2 (`W1`, `W2`), EIC (`W9`, `W10`), DA (`M3`, `M8`) | `absence: Sections 3.1 and 4 — expected complete 3D-joint-to-RULA angle mapping and fixed wrist/twist/load/leg defaults; checked [P031]-[P054], [P089], Table 5, paper/figures/fig1_skeleton_rula_timeseries.png` | R9 |
| R3 | Six-way Owen pigeonhole bootstrap weight concentration drops Kish ESS to `23.5` (below Figure 4b's `>= 30` threshold) while omitting ESS/degeneracy diagnostics for Tables 2/4 and within-camera subsets, and Table 2/Table 4/Figure 5 lack multiplicity control (`Holm-Bonferroni`). | R1 (`W3`, `W4`), DA (`M5`) | `figure: Figure 4(b)` | R3 |

---

## Reviewer Summary

| Reviewer | Role | Recommendation | Confidence |
|---|---|---|---|
| Journal-Fit Reviewer | Senior IE conference proceedings editor & OR area chair | Minor Revision | 4 / 5 |
| Reviewer 1 | Operations research & biostatistics methodologist | Major Revision | 4 / 5 |
| Reviewer 2 | Senior occupational ergonomics & Kinect biomechanics researcher | Major Revision | 4 / 5 |
| Reviewer 3 | Manufacturing plant engineering & socio-technical deployment practitioner | Minor Revision | 4 / 5 |
| Devil's Advocate | Fixed adversarial stress-test seat | N/A — findings only (`0` Critical, `8` Major) | N/A — per-finding |

---

## Step 1b: Weakness Sub-Claim Inventory

| sub_claim_id | parent_weakness | reviewer_id | position | evidence_pointer | severity | confidence |
|---|---|---|---|---|---|---|
| SC-01 | EIC W1 / R1 W9 / DA M1,M4 | EIC | raised | `text: Abstract [P007], "Across 10 cross-fit splits (3,000 crews), the composite posture-dose policy M4(ε = 0.10) lowers peak exposure by 0.189 RULA points"` | minor | 5 |
| SC-01 | EIC W1 / R1 W9 / DA M1,M4 | R1 | corroborated | `text: §6 [P096] "while M4(ε = 0.05) delivered substantial posture protection with no statistically detectable throughput loss."` | major | 5 |
| SC-01 | EIC W1 / R1 W9 / DA M1,M4 | DA | raised | `text: "M4 and the cross-fit were designed after the single-split results (post-hoc)."` | major | High |
| SC-02 | EIC W2 / R1 W9 / R2 W9 / R3 W3 | EIC | raised | `text: Section 6 [P096], "while M4(ε = 0.05) delivered substantial posture protection with no statistically detectable throughput loss."` | minor | 5 |
| SC-02 | EIC W2 / R1 W9 / R2 W9 / R3 W3 | R1 | corroborated | `text: §6 [P096] "while M4(ε = 0.05) delivered substantial posture protection with no statistically detectable throughput loss."` | major | 5 |
| SC-02 | EIC W2 / R1 W9 / R2 W9 / R3 W3 | R2 | corroborated | `text: [P096] "while M4(ε = 0.05) delivered substantial posture protection with no statistically detectable throughput loss."` | minor | 5 |
| SC-02 | EIC W2 / R1 W9 / R2 W9 / R3 W3 | R3 | corroborated | `text: [P061] "From a managerial perspective, plants prioritizing zero statistically detectable throughput loss should deploy M4(0.05) (throughput −4.0%, 95% CI [−9.4%, +1.1%],"` | minor | 4 |
| SC-03 | EIC W3 / R1 W6 / R3 W5 | EIC | raised | `figure: Figure 1 (fig0_framework.png), panel (2) M4(ε) runtime label and panel (4) ΔDose summary line` | minor | 5 |
| SC-03 | EIC W3 / R1 W6 / R3 W5 | R1 | disputed | `table: Table 3` | major | 4 |
| SC-03 | EIC W3 / R1 W6 / R3 W5 | R3 | corroborated | `text: [P044] "the combined M1, M2, M3(0.10), and M3(∞) solve finishes in 62.1 ms (median) per crew."` | minor | 4 |
| SC-04 | EIC W3,W4,W5 / R1 W12 / R2 W9 | EIC | raised | `figure: Figure 4(b) (fig3_paired_differences_ci.png), Non-degeneracy threshold line at 30 spanning Kish ESS bar` | minor | 5 |
| SC-04 | EIC W3,W4,W5 / R1 W12 / R2 W9 | R1 | corroborated | `figure: Figure 1` | minor | 5 |
| SC-04 | EIC W3,W4,W5 / R1 W12 / R2 W9 | R2 | corroborated | `text: [P096] "while M4(ε = 0.05) delivered substantial posture protection with no statistically detectable throughput loss."` | minor | 5 |
| SC-05 | EIC W6,W7 | EIC | raised | `text: Section 3.2 [P042], "station k is staffed by some operator w ∈ U (U contains the operators used so far, not the remaining ones)"` | minor | 5 |
| SC-06 | EIC W8 / R1 W2 | EIC | raised | `absence: Section 3.3 [P046] — expected job-arrival protocol (saturated source vs. interarrival rate) and buffer-blocking discipline (blocking-after-service vs. before-service); checked Sections 1.1, 3.3, 5.3, and Figure 1` | minor | 5 |
| SC-06 | EIC W8 / R1 W2 | R1 | disputed | `absence: Section 3.3 [P046] and Section 5.3 [P080] — expected finite-buffer blocking rule, recursion equations, CRN indexing key, and rotation-boundary WIP rules; checked §3.3 [P046], §5.3 [P080], and Figure 1` | major | 5 |
| SC-07 | R1 W1 / R2 W3 / DA M2 | R1 | raised | `absence: Section 5.4 and Figure 5 — expected RULA and ΔEmax sensitivity bounds under global 17° pitch, θ0 ± 5° offset, and per-trial standing baseline; checked §4 [P054], §5.4 [P085]–[P090], Table 5, and Figure 5` | major | 5 |
| SC-07 | R1 W1 / R2 W3 / DA M2 | R2 | corroborated | `text: [P090] "(HA4M was recorded in two laboratories; we did not verify the camera-to-laboratory mapping), so camera, laboratory and operator group are confounded."` | major | 5 |
| SC-07 | R1 W1 / R2 W3 / DA M2 | DA | raised | `absence: Section 5.4 Limitation 2 ([P090]) — expected disclosure that the 16-operator camera cohort CI [−0.601, +0.001] in Figure 5 also spans zero; checked [P072], [P090], fig6_forest.png` | major | High |
| SC-08 | R1 W3 / DA M5 | R1 | raised | `figure: Figure 4(b)` | major | 5 |
| SC-08 | R1 W3 / DA M5 | DA | raised | `absence: Section 3.3 and Section 5.2 ([P049], [P071]) — expected justification for empirical Kish ESS 23.5 (5th percentile 6.0) below the >= 30 threshold and cross-fit ESS diagnostics; checked [P049], [P071], fig3_paired_differences_ci.png` | major | High |
| SC-09 | R1 W4 | R1 | raised | `table: Table 2` | major | 5 |
| SC-10 | R1 W5 | R1 | raised | `equation: Eq. (6)` | major | 5 |
| SC-11 | R1 W7 / R2 W7 | R1 | raised | `text: §1 [P013] "N = 2,243 task instances across 25 eligible operators from the HA4M benchmark"` | major | 5 |
| SC-11 | R1 W7 / R2 W7 | R2 | disputed | `text: [P013] "this inverse coupling suggests that rapid operations may coincide with more demanding postures; leveling station times could therefore group fast, kinematically intense tasks together"` | minor | 5 |
| SC-12 | R1 W8 / R2 W4 / R3 W3 / DA M7 | R1 | raised | `text: §5.4 [P094] "Eligibility requires scorable data for all 17 operations in both partitions, which uses the availability (not the values) of held-out data."` | major | 5 |
| SC-12 | R1 W8 / R2 W4 / R3 W3 / DA M7 | R2 | corroborated | `absence: Sections 4 and 5.4 — expected attrition and occlusion-bias comparison for the 16 excluded HA4M operators; checked [P051], [P054], [P088]-[P094]` | major | 5 |
| SC-12 | R1 W8 / R2 W4 / R3 W3 / DA M7 | R3 | disputed | `text: [P061] "From a managerial perspective, plants prioritizing zero statistically detectable throughput loss should deploy M4(0.05) (throughput −4.0%, 95% CI [−9.4%, +1.1%],"` | minor | 4 |
| SC-12 | R1 W8 / R2 W4 / R3 W3 / DA M7 | DA | raised | `absence: Sections 4 and 5.1 ([P054], [P086], [P094]) — expected demographic or kinematic comparison of the 16 excluded operators and profile of the 22% harmed crews; checked [P054], [P086], [P094]` | major | High |
| SC-13 | R1 W10,W11 | R1 | raised | `table: Table 4` | minor | 5 |
| SC-14 | R2 W1,W2 / EIC W9,W10 / DA M3,M8 | EIC | raised | `table: Table 1 [P052], Time at RULA ≥ 5 [%] column lacking footnote on fixed muscle-use inflation` | minor | 5 |
| SC-14 | R2 W1,W2 / EIC W9,W10 / DA M3,M8 | R2 | disputed | `absence: Sections 3.1 and 4 — expected complete 3D-joint-to-RULA angle mapping and fixed wrist/twist/load/leg defaults; checked [P031]-[P054], [P089], Table 5, paper/figures/fig1_skeleton_rula_timeseries.png` | major | 5 |
| SC-14 | R2 W1,W2 / EIC W9,W10 / DA M3,M8 | DA | raised | `text: "absolute percentages (including Table 1) should not be interpreted, only differences between models; RULA is an ordinal score"` | major | High |
| SC-15 | R2 W5 | R2 | raised | `text: [P085] "the peak-exposure effect depended on the exponent: −0.165 and −0.181 (CIs including zero) for exponents 2 and 4"` | major | 5 |
| SC-16 | R2 W6 / R3 W3,W4 / DA M7,M8 | R2 | raised | `text: [P061] "Out-of-sample, M4(0.10) protects 65% of crews while slightly degrading peak posture in 22%; this 22% harmed rate is consistent with finite-sample selection optimism:"` | major | 5 |
| SC-16 | R2 W6 / R3 W3,W4 / DA M7,M8 | R3 | disputed | `absence: Entire manuscript — expected socio-technical deployment, worker privacy, or optical surveillance governance discussion for per-operator tracking; checked [P006]–[P102]` | minor | 4 |
| SC-16 | R2 W6 / R3 W3,W4 / DA M7,M8 | DA | raised | `text: "A 100-frame double-blind validation sample has been curated but awaits human panel scoring."` | major | High |
| SC-17 | R2 W8 | R2 | raised | `text: [P024] "Ergonomic considerations were incorporated into line balancing by Otto and Scholl (2011), who enforced limits on predetermined energy expenditure scores"` | minor | 5 |
| SC-18 | R3 W1,W2 / DA M6 | R3 | raised | `text: [P032] "precedence relations inferred from the observed task order in the training partition (observed-order precedence, not a technological specification)"` | major | 4 |
| SC-18 | R3 W1,W2 / DA M6 | DA | raised | `text: "precedence relations inferred from the observed task order in the training partition (observed-order precedence, not a technological specification)"` | major | High |

---

## Consensus Analysis

### Points of Agreement (Consensus)

**[CONSENSUS-4]** (All 4 non-DA scoring reviewers agree, `agree = 4, conflict = 0`):
1. **`SC-02` — `M4(0.05)` equivalence wording and statistical-vs-practical capacity risk**: All four scoring seats (`EIC W2`, `R1 W9`, `R2 W9`, `R3 W3`, plus `DA M4`) warn that summarizing `M4(0.05)`'s `-4.0%` throughput point estimate (`95% CI [-9.4%, +1.1%]`) as `"no statistically detectable throughput loss"` in `[P061]` and `[P096]` conflates statistical non-significance under clustered noise with operational safety (`[-9.4%, +1.1%]` still allows up to `9.4%` capacity loss).

**[CONSENSUS-3]** (3/4 non-DA scoring reviewers agree, the 4th silent, `agree = 3, conflict = 0`):
1. **`SC-04` — Figure hygiene, panel conflation, and superseded assets in `paper/figures/`**: `EIC` (`W3`, `W4`, `W5`), `R1` (`W12`), and `R2` (`W9` & `Detailed Comment 5`) identify Figure 1 Panel 4's `"ΔDose = −4.22 s/job (−6.43 pp)"` metric conflation, Figure 4(b)'s `>= 30` dashed threshold spanning the `23.5` Kish ESS bar, Figure 5's `"primary"`/`"Stage 8"` labels, and stale v1 files (`fig2_pareto_cmax_emax.png`, `fig4_sensitivity_forest.png`) remaining in `paper/figures/`. (`R3` also noted figure hygiene in Detailed Comments #3 without raising it as a numbered weakness.)

### Below the Consensus Bar (#1100)

**[CORROBORATED]** (2/4 non-DA scoring reviewers agree, none disputes):
1. **`SC-01` (`EIC` + `R1`, DA-corroborated `M1`/`M4`)**: Omission of post-hoc `M4`/cross-fit and known-operator qualifiers in Abstract `[P007]`, Figure 1, and Conclusion `[P096]`, alongside reporting `M4(0.10)`'s identical `E_max = 4.888` vs. `M3(0.10)`. *(Note: `EIC` rates this Minor in editorial scope while `R1` raises the `M4` equivalence/harmed-rate framing as Major; both require headline calibration.)*
2. **`SC-07` (`R1 W1` + `R2 W3`, DA-corroborated `M2`)**: Omitted camera pitch-calibration sensitivities (`17°`, `θ0 ± 5°`, per-trial baseline) and omission from §5.4 Limitation 2 prose that the 16-operator camera cohort (`[-0.601, +0.001]`) also spans zero alongside the 9-operator cohort.

**[SINGLE-REVIEWER]** (`agree = 1, conflict = 0`):
1. **`SC-05` (`EIC W6,W7`, Minor)**: Symbol overloading of `w` (task vs. operator) across §3.1–§3.2 and `B` (buffer `B=2` vs. bootstrap replicates) in Fig 4–5 captions.
2. **`SC-08` (`R1 W3`, Major, DA-corroborated `M5`)**: Owen 6-way product-weight concentration (`Kish ESS = 23.5 < 30`), cross-fit non-independence (`73` held-out trials reused across `10` splits), and omitted ESS/degeneracy diagnostics for Table 2, Table 4, and within-camera subsets.
3. **`SC-09` (`R1 W4`, Major)**: Lack of FWER/Holm-Bonferroni multiplicity control across simultaneous post-hoc CIs (`Table 2`, `Table 4`, `Figure 5`).
4. **`SC-10` (`R1 W5`, Major)**: Discrepancy between Eq. (6)'s single-value DP recurrence and `M3`'s lexicographic `(C_max, sum T^2)` tie-breaking, plus omitted `M2v` grid endpoints.
5. **`SC-13` (`R1 W10,W11`, Minor)**: Undefined per-period worker exposure aggregation in Table 4, integer split rounding (`144/217 = 66.4%`), missing `c >= 0.67` gap threshold, and missing cell `N`/partition in Table 1.
6. **`SC-15` (`R2 W5`, Major)**: Clinical/practical interpretation of `ΔE_max = -0.189`, exponent `p=2..4` CI loss, and justification of `max(left, right)` over bilateral averaging.
7. **`SC-17` (`R2 W8`, Minor)**: Correction of Otto & Scholl (2011) risk-limit citation vs. Battini et al. (2016) energy expenditure.
8. **`SC-18` (`R3 W1,W2`, Major, DA-corroborated `M6`)**: Physical station-repartitioning/transfer-time feasibility (`Op 9` bottleneck, tooling duplication, observed-order DAG loosening) and rotation comparison fairness (static `M3` partition lock-in, missing muscle fatigue/recovery kinetics).

### Points of Disagreement (Arbitrated SPLITs)

**Disagreement 1: `SC-03` — DP vs. GA Hardware/JIT Parity and Workstation Timing Scope (`EIC W3` [Minor], `R3 W5` [Minor] vs. `R1 W6` [Major])**
- **EIC / R3 view**: `EIC` treats `62 ms` vs. `315.7/457.0 ms` in Figure 1/Abstract/Conclusion primarily as an exposition clarity slip (`Minor`), while `R3` focuses on `2^|C|` scaling limits on larger lines (`Minor`).
- **R1 view**: Contradictory definitions (`M1–M3(∞)` bundle vs. `M3(0.10)` column in Table 3) and undocumented GA hardware/Numba compilation parity leave equal-wall-clock claims unverified (`Major`).
- **Disagreement type**: Severity & scope disagreement (`Minor` vs. `Major`).
- **Editor's Resolution**: Uphold **`Major` (`must_fix`)** per Domain/Methodology authority (`R1`), requiring explicit Table 3 hardware/JIT environment parity, clear reconciliation between the 30-crew GA benchmark (`62.1 ms`) and 35-crew workstation runtimes (`315.7 ms` / `457.0 ms`), and explicit scaling caveats (`2^|C|`).

**Disagreement 2: `SC-06` — Finite-Buffer Digital Twin & CRN Specification (`EIC W8` [Minor] vs. `R1 W2` [Major])**
- **EIC / R1 views**: `EIC` flags omitted arrival and blocking rules as presentation completeness (`Minor`), whereas `R1` shows that omitting blocking-after-service vs. communication blocking, recursion equations, CRN indexing keys, rotation-boundary WIP rules, and 1–2-trial held-out resampling variance blocks replication (`Major`).
- **Editor's Resolution**: Defer to Methodology authority (`R1` `Major`, `must_fix`). All four digital twin simulation parameters and SimPy equivalence verification scope must be specified explicitly in §3.3 / Appendix.

**Disagreement 3: `SC-11` — Exploratory Mixed-Effects Duration–RULA Regression (`R1 W7` [Major] vs. `R2 W7` [Minor])**
- **R1 / R2 views**: Both identify the within-operation vs. between-operation conceptual leap in §1 `[P013]`; `R1` further documents unstated partition pooling (`N = 2,243`), omitted `(1 | Trial)` random effects, unadjusted `N_op = 25` Wald `z` without Kenward-Roger/Satterthwaite correction, and `tail_ambiguous` status (`AR1`).
- **Editor's Resolution**: Uphold **`Major` (`must_fix`)**, requiring exact specification of data partition, trial-level clustering / small-sample df test (`KR`/`Satterthwaite`), variance components, two-tailed p declaration (`AR1`), and accurate within-operation interpretation.

**Disagreement 4: `SC-12` — 39% Operator Exclusion (`16/41`) Without Bias Audit (`R1 W8` [Major], `R2 W4` [Major], `DA M7` [Major] vs. `R3 W3` [Minor])**
- **Views**: `R3` treats exclusion alongside deployment workforce coverage (`Minor`), while `R1`, `R2`, and `DA` identify held-out availability conditioning and unexamined survivorship/occlusion bias (`Major`).
- **Editor's Resolution**: Uphold **`Major` (`must_fix`)**, requiring an explicit attrition diagnostic table/summary comparing the 16 excluded vs. 25 retained operators (by camera ID, missingness rate, speed, posture) and split-invariance disclosure.

**Disagreement 5: `SC-14` — Unspecified 3D-to-RULA Mapping, `+1` Muscle-Use HAE Inflation, & Pending Expert Validation (`EIC W9,W10` [Minor] vs. `R2 W1,W2` [Major], `DA M3,M8` [Major])**
- **Views**: `EIC` flags caption transparency (`W9`) and `"awaits human panel scoring"` wording (`W10`) as Minor edits; `R2` and `DA` establish that `muscle-use +1` eliminates `AL1` (`0%` in Fig. 2b), inflates baseline `RULA >= 5` five-fold (`41.1%` vs. `7.6%`), distorts `-6.43 pp` vs. `~1.5 pp`, omits REBA justification, and lacks exact 3D-to-RULA vector definitions (`Major`).
- **Editor's Resolution**: Uphold **`Major` (`must_fix`)** per Domain Ergonomics authority (`R2`). Authors must publish the exact RULA joint-angle table/constants (or verified implementation appendix), report `HAE` percentage-point cuts under `muscle-use = 0`, fix Fig. 2b canonical RULA action labels, remove `"awaits..."` interim language (either reporting completed human-panel agreement metrics if available or scoping honestly as kinematics-proxy proof-of-concept).

**Disagreement 6: `SC-16` — Stakeholder Harm Tail, Within-Crew Equity, and Shop-Floor Privacy Governance (`R2 W6` [Major], `DA M7,M8` [Major] vs. `R3 W4` [Minor])**
- **Views**: `R3` treats continuous optical worker profiling governance as a Minor socio-technical gap; `R2` (the designated #1098 Stakeholder Coverage seat) and `DA` flag omitted 5th/95th percentile harm tails among the 22% harmed crews, omitted per-worker `E_max - E_min` redistribution diagnostics, NIOSH hierarchy-of-controls caveats, and missing grip/torque/monotony impacts (`Major`).
- **Editor's Resolution**: Uphold **`Major` (`must_fix`)** per Domain Stakeholder Coverage authority (`R2`) plus Minor socio-technical/GDPR privacy integration (`R3`).

---

## Decision Rationale

Across all five independent review seats, the panel recognizes genuine methodological and practical strengths: (i) formulating 17-operation, 6-station assembly line balancing over the distributive lattice of order ideals `J(P)` (`401,307 × 720 = 288.9M` states) yields provably optimal allocations; (ii) training matrices are cleanly isolated in value from held-out trials; (iii) diagnosing the `9.8×` variance understatement of naive crew resampling via Owen's (2007) pigeonhole bootstrap exposes a real inferential flaw; and (iv) falsifying duration-smoothing heuristics (`M2`/`M2v`) and naive cyclic job rotation offers high value to `IEOM Bangladesh 2026`.

Nevertheless, three mandatory dimensions (`D1`, `D2`, `D3`) hit repairable `block` gates (`editorial_decision=major_revision`) on scientifically fixable, decision-bearing gaps: omitted pitch-calibration sensitivity bounds (`17°`, `θ0 ± 5°`, per-trial baseline) where *both* within-camera subgroups (`[-0.601, +0.001]` and `[+0.089, CI ...]`) fail significance (`R1 W1`, `R2 W3`, `DA M2`); missing 3D-to-RULA specifications, five-fold `+1` muscle-use `HAE` baseline inflation (`41.1%` vs. `7.6%`), and unfinished validation phrasing (`R2 W1–W2`, `DA M3`); Owen 6-way ESS sparsity (`23.5 < 30`), missing cross-fit/Table 4 ESS diagnostics, and unadjusted multiplicity (`R1 W3–W4`); incomplete digital-twin blocking/CRN/tie-breaking/GA-parity specs (`R1 W2,W5,W6`); omitted attrition diagnostics for the `39%` excluded operators (`R1 W8`, `R2 W4`); unreported within-crew equity & 22%-harmed tail metrics (`R2 W6`, #1098); and headline proportionality fixes for post-hoc `M4` and `M4(0.05)` (`CONSENSUS-4`). These weaknesses do not invalidate the mathematical or empirical framework, so Major Revision (rather than Reject or Minor Revision) is warranted.

---

### Required Revisions (Must Fix)

> All items remain in immutable source-traceability order (`EIC -> R1 -> R2 -> R3 -> DA`). Authors decide triage (`will_address`, `wont_address`, `not_on_point`) separately before Stage 4.

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Calibrate Abstract, Objectives, Methods, Figure 1, and Conclusion to disclose post-hoc M4/cross-fit status, known-operator evaluation scope, identical `E_max = 4.888` vs `M3(0.10)`, 22% harmed rate, and tempered `M4(0.05)` `[-9.4%, +1.1%]` throughput uncertainty. | SC-01, SC-02 | major | `text: §6 [P096] "while M4(ε = 0.05) delivered substantial posture protection with no statistically detectable throughput loss."` | 5 — verified across Abstract, §5.1, Table 2, Conclusion | EIC, R1, R2, R3, DA | must_fix | section: Abstract, §3.1, §5.1, Fig 1, §6 | resolves `EIC W1/W2` & `R1 W9` headline overclaim |
| R2 | Restore and report full camera pitch-calibration sensitivity results (`alpha=17°`, `theta0 +- 5°`, per-trial baseline) in §5.4 / Table / Figure 5, and explicitly state in Limitation 2 `[P090]` that BOTH within-camera cohorts (`16`-op `[-0.601, +0.001]` and `9`-op `[+0.089]`) cross zero. | SC-07 | major | `absence: Section 5.4 and Figure 5 — expected RULA and ΔEmax sensitivity bounds under global 17° pitch, θ0 ± 5° offset, and per-trial standing baseline; checked §4 [P054], §5.4 [P085]–[P090], Table 5, and Figure 5` | 5 — verified from §4, §5.4, and existing sensitivity results | R1, R2, DA | must_fix | re_analysis: §5.4 & `results/` pitch sensitivity check | resolves `D1`/`D2` camera-confounding gap |
| R3 | Complete digital twin replication specs in §3.3 / §5.3: Station 1 supply/arrival rule, `B=2` blocking-after-service discipline, algebraic recursion equations, CRN indexing key across policies, SimPy equivalence run count, rotation boundary WIP rule, and single-cell held-out variance caveat. | SC-06 | major | `absence: Section 3.3 [P046] and Section 5.3 [P080] — expected finite-buffer blocking rule, recursion equations, CRN indexing key, and rotation-boundary WIP rules; checked §3.3 [P046], §5.3 [P080], and Figure 1` | 5 — audited §3.3, §5.3, and simulator source | EIC, R1 | must_fix | section: §3.3 & §5.3 replication protocol | removes `D1` simulation replication block |
| R4 | Explain Owen 6-way ESS collapse (`23.5 < 30`), report empirical positive-crew & ESS/degeneracy diagnostics for Table 2 (`3,000` cross-fit crews, noting held-out trial reuse across splits), Table 4 (`300` crews), and `000099302712` (`84` crews), and qualify MC coverage limits for non-linear DP / cross-split correlation. | SC-08 | major | `figure: Figure 4(b)` | 5 — audited Figure 4(b) & bootstrap files | R1, DA | must_fix | re_analysis: §3.3, §5.1, §5.3 bootstrap diagnostics | removes `D1`/`D3` cluster-inference gap |
| R5 | Apply and report Holm-Bonferroni (or simultaneous FWER) multiplicity adjustment across simultaneous policy contrasts in Table 2, Table 4, and Figure 5, explicitly qualifying post-hoc inferences and `p = 2..4` loss of significance. | SC-09 | major | `table: Table 2` | 5 — checked `v4_inference.json` & manuscripts | R1 | must_fix | re_analysis: Table 2, Table 4, §5.1–§5.4 | resolves `D1` post-hoc multiplicity risk |
| R6 | Reconcile Eq. (6) single-pass DP recurrence vs `M3`'s lexicographic `(C_max, sum T^2)` tie-breaking mechanism and state `M2v` `tau`-grid `[tau_min, tau_max]` search bounds explicitly. | SC-10 | major | `equation: Eq. (6)` | 5 — verified DP solver Bellman condition | R1 | must_fix | section: §3.1–§3.2 Eqs (1)–(6) | resolves `D1` DP exactness ambiguity |
| R7 | Clarify hardware & Numba-JIT parity in Table 3 (Exact DP vs memetic GA compilation backend and machine) and clearly distinguish the 30-crew GA benchmark (`62.1 ms`) from the 35-crew workstation log (`315.7 ms` / `457.0 ms` / `5.99 s`), adding `2^|C|` scaling caveats. | SC-03 | major | `table: Table 3` | 4 — verified `ga_benchmark_v2` vs `dp_model_timings` | EIC, R1, R3 | must_fix | section: §3.2, §5.3 Table 3, Fig 1, Abstract | resolves `D1`/`D5` runtime contradiction |
| R8 | Specify exact partition scope behind `N = 2,243` in §1 `[P013]`, test/report trial-clustered & small-sample (`N_op = 25` KR/Satterthwaite) robustness, state variance components and two-tailed p convention (`AR1`), and correct within-operation vs between-operation grouping phrasing. | SC-11 | major | `text: §1 [P013] "N = 2,243 task instances across 25 eligible operators from the HA4M benchmark"` | 5 — audited regression summary & `AR1` | R1, R2 | must_fix | re_analysis: §1 mixed-model audit & prose | resolves `D1` regression & `AR1` tail gap |
| R9 | Compute and report an attrition/selection-bias comparison between the `16` excluded HA4M operators (`39%`) and `25` eligible operators (camera cohort, missingness rate, task duration, posture), and clarify whether the 25-operator pool & DAG were fixed or recomputed per cross-fit split. | SC-12 | major | `text: §5.4 [P094] "Eligibility requires scorable data for all 17 operations in both partitions, which uses the availability (not the values) of held-out data."` | 5 — checked `eligibility_summary.json` | R1, R2, R3, DA | must_fix | re_analysis: §4 & §5.4 attrition table/text | resolves `D1`/`D2` selection-bias block |
| R10 | Tabulate exact 3D-joint-to-RULA vector formulas and fixed defaults (wrist/twist/load/leg/muscle-use `+1`), explain structural `AL1 = 0%` in Fig 2b, report `M4(0.10)` `HAE` percentage-point reduction under `muscle-use = 0` (`7.6%` baseline), and replace informal Fig 2b legend labels (`AL2/AL3/AL4`) plus Table 1/Fig 2 caveats. | SC-14 | major | `absence: Sections 3.1 and 4 — expected complete 3D-joint-to-RULA angle mapping and fixed wrist/twist/load/leg defaults; checked [P031]-[P054], [P089], Table 5, paper/figures/fig1_skeleton_rula_timeseries.png` | 5 — checked `rula.py` & `fig1` | EIC, R2, DA | must_fix | section: §3.1/§4/Appendix RULA mapping & `Fig 2b` | removes `D2` RULA specification block |
| R11 | Resolve pending validation phrasing in Limitation 1 (`"awaits human panel scoring"`) — either integrate completed expert panel IRR metrics if scored or frame cleanly as kinematics-proxy proof-of-concept with future panel validation; discuss Kinect distal-joint occlusion (`Plantard 2015`; `Scataglini 2025`), seated/standing posture, and REBA omission rationale. | SC-14 | major | `text: [P089] "A 100-frame double-blind validation sample has been curated but awaits human panel scoring."` | 5 — audited §2, §4, §5.4 | EIC, R2, DA | must_fix | section: §2, §4, §5.4 Limitation 1 | removes `D2` incomplete-validation block |
| R12 | Contextualize ergonomic significance of `ΔE_max = -0.189` on an ordinal 1–7 scale alongside `p = 2..4` loss of statistical significance and provide biomechanical rationale for unilateral `max(left, right)` vs bilateral averaging (`Table 5`, `[-0.365, +0.048]`). | SC-15 | major | `text: [P085] "the peak-exposure effect depended on the exponent: −0.165 and −0.181 (CIs including zero) for exponents 2 and 4"` | 5 — verified `Table 5` & `§5.4` | R2, DA | must_fix | section: §5.1 & §5.4 ergonomic interpretation | resolves `D2` clinical/bilateral gap |
| R13 | Quantify Stakeholder Coverage (#1098): report harmed-crew upper tail (`50th/95th` percentiles of the `22%` harmed crews), within-crew per-worker exposure & utilization redistribution (`E_max - E_min`), and discuss static monotony, NIOSH hierarchy of controls, unmeasured force/torque, and worker-sorting privacy/equity (`GDPR`/consent). | SC-16 | major | `text: [P061] "Out-of-sample, M4(0.10) protects 65% of crews while slightly degrading peak posture in 22%; this 22% harmed rate is consistent with finite-sample selection optimism:"` | 5 — checked #1098 & `partA`/`crossfit` | R2, R3, DA | must_fix | re_analysis: §5.1 & §5.4 stakeholder/equity analysis | resolves `D2`/`D3` stakeholder & equity block |
| R14 | Address physical shop-floor constraints & rotation fairness: discuss tooling/fixture duplication, station-transfer times, `Op 9` divisibility vs workstation redesign, relaxed precedence beyond observed-order tightening (`99%/97%`), M4 coverage gaps in Tables 3–4/Fig 5, and clarify in Abstract/Conclusion that rotation tested fixed `M3` partitions without fatigue-recovery dynamics. | SC-18 | major | `text: [P032] "precedence relations inferred from the observed task order in the training partition (observed-order precedence, not a technological specification)"` | 4 — audited §4, §5.3 Table 4, Abstract, Conclusion | R3, DA | must_fix | section: Abstract, §5.3, §5.4, Conclusion | resolves `D3`/`D4` shop-floor & rotation block |

### Required Item Details

**R1: Headline Positioning & M4(0.05) Equivalence Calibration**
- **Problem**: Abstract `[P007]`, Objectives `[P018]`, Methods `[P039]`, Figure 1, and Conclusion `[P096]` present post-hoc `M4`/cross-fit results as primary without post-hoc or known-operator caveats, omit `M4(0.10)` having identical `E_max = 4.888` to `M3(0.10)` (`-7.1%` vs `-4.6%` thr) and 22% harmed crews, and call `M4(0.05)` (`[-9.4%, +1.1%]`) `"no statistically detectable throughput loss"`.
- **Source**: `EIC` (`W1`, `W2`), `R1` (`W9`), `R2` (`W9`), `R3` (`W3`), `DA` (`M1`, `M4`).
- **Requirement**: Explicitly state post-hoc `M4`/cross-fit and known-operator evaluation in Abstract, §3.1, Fig 1, and Conclusion; pair `M4(0.05)` claims with its `-4.0% [-9.4%, +1.1%]` interval; state `M4(0.10)`'s identical `E_max` to `M3(0.10)` and `22%` harmed rate.
- **Acceptance criteria**: Abstract, §3.1, §5.1, Figure 1, and Conclusion consistently label `M3(0.10)` single-split as pre-specified primary, `M4`/cross-fit as post-hoc, evaluation as known-operator, and avoid equating non-significance in `M4(0.05)` with zero throughput loss.

**R2: Camera Pitch Sensitivity Bounds & Full Within-Camera Null Disclosure**
- **Problem**: After camera baseline equivalence failed (`9.65°` vs `24.35°`, `14.7°` gap), §5.4 and Figure 5 omit pitch-calibration sensitivity (`alpha=17°`, `theta0 +- 5°`, per-trial baseline) while Limitation 2 `[P090]` omits that the 16-operator cohort (`[-0.601, +0.001]`) also crosses zero alongside the 9-operator cohort.
- **Source**: `R1` (`W1`), `R2` (`W3`), `DA` (`M2`).
- **Requirement**: Compute/retrieve and report 95% pigeonhole CIs for `alpha = 17°`, `theta0 +- 5°`, and per-trial standing baselines in §5.4 (or supplementary table), and report both within-camera cohort CIs transparently in Limitation 2 `[P090]`.
- **Acceptance criteria**: §5.4 explicitly reports both within-camera CIs (`[-0.601, +0.001]` and `[+0.089, CI ...]`) and tabulates numerical RULA / `ΔE_max` bounds across `17°`, `θ0 ± 5°`, and per-trial pitch baselines verified against `results/`.

**R3: Digital Twin Replication Protocol Specification**
- **Problem**: §3.3 `[P046]` and §5.3 `[P080]` omit Station 1 arrival assumptions, finite-buffer blocking rule (`B=2`), algebraic recursion equations, CRN key indexing across differing partitions, SimPy equivalence verification count, and 500-job rotation boundary WIP rules, while resampling `1–2` held-out trials per cell omits zero-variance implications.
- **Source**: `EIC` (`W8`), `R1` (`W2`).
- **Requirement**: Document blocking-after-service discipline, arrival supply, recursion equations, CRN random-stream indexing, SimPy verification scope (`n` crews/policies), rotation period-switch WIP policy, and within-cell resampling variance limits in §3.3 and §5.3.
- **Acceptance criteria**: §3.3 and §5.3 contain complete mathematical and operational simulation specifications directly matching `src/ergo/des_simpy.py` and `tests/verify_simpy_recursion.py`.

**R4: Owen 6-Way Bootstrap Sparsity & Subgroup/Cross-Fit ESS Diagnostics**
- **Problem**: Empirical Kish ESS is `23.5` (`< 30` line plotted on Fig 4b), MC validation only tests additive/pairwise contracts, and Table 2 (`3,000` cross-fit crews reusing the same `73` held-out trials), Table 4 (`300` crews), and `000099302712` (`84` crews) lack ESS and degenerate-replicate reporting.
- **Source**: `R1` (`W3`), `DA` (`M5`).
- **Requirement**: Compute from saved bootstrap/cross-fit outputs and report median/5th-percentile positive crews, Kish ESS, and degenerate rate for Table 2, Table 4, and within-camera subsets; clarify non-independence of reused 73 held-out trials across 10 splits and MC validation scope boundaries.
- **Acceptance criteria**: §3.3, §5.1, §5.3 report verified ESS and degeneracy diagnostics for Table 2, Table 4, and camera subsets alongside an explicit explanation of 6-factor weight concentration (`ESS = 23.5`) vs Fig 4b's `>= 30` threshold (`45.0` crews).

**R5: Family-Wise Multiplicity Control Across Post-Hoc Contrasts**
- **Problem**: 20 CIs in Table 2, 15 in Table 4, and 24 in Figure 5 are reported as unadjusted marginal 95% CIs without Holm-Bonferroni or simultaneous bands, despite `M4` and cross-fitting being post-hoc and `p=2..4` losing significance.
- **Source**: `R1` (`W4`).
- **Requirement**: Compute Holm-Bonferroni adjusted p-values (or declare confirmatory vs. exploratory family structure rigorously) for primary/post-hoc contrasts in `v4_inference.json`/`final_method_table.csv`/Table 4 and label Table 2/Table 4 intervals cleanly.
- **Acceptance criteria**: Confirmatory vs. exploratory inferential families are explicitly bounded and Holm-adjusted p-values from `v4_inference.json` (and newly computed Table 2/4 multiplicity adjustments) are reported accurately.

**R6: DP Tie-Breaking Recurrence & M2v Grid Bounds**
- **Problem**: Eq. (6) describes a single additive/max scalar DP state, which cannot minimize lexicographic `(C_max, sum T^2)` simultaneously in one pass for `M3`, and `M2v` omits `[tau_min, tau_max]` search endpoints.
- **Source**: `R1` (`W5`).
- **Requirement**: Describe the exact two-stage / nested binary-search procedure used by `M3` (`src/ergo/dp_solver.py` lines 325–354) to enforce `(E_max, C_max, sum T^2)` lexicographically and state `M2v`'s exact grid endpoints (`0.5 * sum min_w t / 6` to `2 * C_max*(M1)`, step `0.05 s`) from `v4tools.py`.
- **Acceptance criteria**: §3.2 accurately describes `M3`'s nested `E_cap -> C_max` binary searches followed by `sum T^2` pass and states exact `M2v` `tau`-grid formulas matching `src/ergo/`.

**R7: GA Benchmark Parity & Workstation Runtime Reconciliation**
- **Problem**: Table 3 labels `62 ms` as `M3(0.10)` runtime vs non-Numba/unspecified GA (`1.0 s`, `3.6 s`), conflicting with §3.2 (`62.1 ms` combined `M1–M3(∞)` vs `315.7 ms` / `457.0 ms` on Windows Intel/Numba 0.61.2) and omitting hardware parity and `2^|C|` scaling limits.
- **Source**: `EIC` (`W3`), `R1` (`W6`), `R3` (`W5`).
- **Requirement**: Check `src/experiments/benchmark_ga_vs_dp_v2.py` compilation/hardware details, distinguish Table 3's 30-crew benchmark environment from the 35-crew Windows timing log across Abstract/§3.2/Table 3/Conclusion/Fig 1, disclose pure-Python vs Numba parity for GA, and bound `O(m |J(P)|^2 |C| 2^|C|)` line-size scalability.
- **Acceptance criteria**: Every runtime occurrence (`62.1 ms`, `315.7 ms`, `457.0 ms`) matches logged JSON artifacts with explicit machine/compiler scope and clear `2^|C|` scalability caveats.

**R8: Mixed-Effects Regression Partition Scope, Trial Clustering, & Tail Convention**
- **Problem**: §1 `[P013]` omits which partition generated `N = 2,243`, omits `(1 | Trial)` random intercepts, uses asymptotic Wald `z` with `N_op = 25` without Satterthwaite/Kenward-Roger correction, omits variance components and tail convention (`AR1`), and extrapolates a within-operation slope to between-operation grouping.
- **Source**: `R1` (`W7`), `R2` (`W7`), `R1 AR1`.
- **Requirement**: Audit `src/05_segment_and_split.py` / `results/stage3_segments/` to verify exact partition & fit a sensitivity check adding `(1 | Trial)` / small-sample correction if feasible, report `τ_0^2 = 0.0796, σ^2 = 0.1026`, state two-tailed `p`, and correct the within- vs. between-operation causal/grouping explanation.
- **Acceptance criteria**: §1 reports the exact dataset scope of `N = 2,243`, variance components, explicit two-tailed test declaration, trial-cluster sensitivity check, and accurate within-operation interpretation.

**R9: Attrition & Occlusion Bias Audit for 39% Excluded Operators**
- **Problem**: Gate `G4'` drops `16/41` (`39%`) HA4M operators using held-out trial availability without checking whether excluded workers differ systematically in camera ID, posture, speed, or missingness, or clarifying whether the 25-op cohort & DAG were frozen or re-estimated per split in Table 2.
- **Source**: `R1` (`W8`), `R2` (`W4`), `R3` (`W3`), `DA` (`M7`).
- **Requirement**: Run a compact read-only diagnostic on `results/stage2_scoring/operation_instances.csv` / `eligibility_summary.json` comparing the `16` excluded vs `25` eligible operators (camera cohort breakdown, missingness/duration/scorable RULA distributions) and document per-split eligibility/DAG handling in Table 2 cross-fit (`src/19_v5_m4.py`, `v4tools.py`).
- **Acceptance criteria**: §4 and §5.4 report exact comparison metrics for the 16 excluded vs 25 eligible operators and state cleanly how cross-fit splits handled operator eligibility and precedence DAG learning.

**R10: Full 3D-to-RULA Specification, `+1` Muscle-Use HAE Transparency, & Fig 2b Fix**
- **Problem**: Manuscript omits exact 3D vector-to-angle definitions and fixed unobservable defaults (wrist twist, external force, leg support, `muscle-use +1`), fails to clarify why `AL1 = 0%` in Fig 2b (`low/medium/high` labels instead of McAtamney & Corlett Action Levels), and omits the `muscle-use = 0` (`7.6%`) baseline percentage-point reduction corresponding to `-6.43 pp`.
- **Source**: `EIC` (`W9`), `R2` (`W1`), `DA` (`M3`).
- **Requirement**: Document exact RULA joint-vector equations & fixed parameters from `src/ergo/angles.py` & `rula.py` in §3.1/§4/Appendix, compute `M4(0.10)` pp HAE change under `mu0` (`7.6%` baseline) from `results/stage9_measurement/v6_variants.parquet`, add caveats to Table 1 & Fig 2b captions, and label Fig 2b with canonical RULA Action Levels (`AL2/AL3/AL4`).
- **Acceptance criteria**: Methods explicitly specify every RULA angle rule and fixed parameter, report `mu0` pp change alongside `-6.43 pp`, and update Table 1/Figure 2 captions & labels cleanly.

**R11: Reframe Unfinished Validation Wording & Occlusion / REBA Scope**
- **Problem**: Limitation 1 (`"awaits human panel scoring"`) reads as uncompleted project status; Kinect wrist/forearm self-occlusion (`Plantard 2015`, `Scataglini 2025`), seated vs standing posture, and REBA omission rationale are absent.
- **Source**: `EIC` (`W10`), `R2` (`W2`), `DA` (`M8`).
- **Requirement**: Check `results/stage9_measurement/` / `src/27_expert_validation_analysis.py` (incorporate expert scores if already completed in repo; otherwise cleanly rephrase as kinematics-proxy proof-of-concept with prospective human-panel validation planned), verify sitting/standing trial posture in HA4M, cite Kinect distal occlusion limits cleanly, and explain RULA primary vs REBA exclusion.
- **Acceptance criteria**: §2, §4, and §5.4 Limitation 1 read as complete proceedings-ready scientific disclosures without interim status phrasing and clearly explain Kinect occlusion bounds and REBA scope.

**R12: Clinical Significance of `ΔE_max = -0.189`, `p = 2..4`, & Bilateral Averaging**
- **Problem**: Paper does not contextualize how modest a `-0.189` mean ordinal shift is clinically/ergonomically, why CIs include zero for barrier exponents `p = 2, 4`, or why unilateral `max(left, right)` drives significance while bilateral averaging collapses to `[-0.365, +0.048]`.
- **Source**: `R2` (`W5`), `DA` (`M4`).
- **Requirement**: Add explicit biomechanical & ordinal-scale discussion in §5.1/§5.4 clarifying why asymmetric unilateral peak loading aligns with `max(left, right)` RULA rules (and why bilateral averaging attenuates unilateral differences), alongside transparent discussion of `p=2..4` exponent sensitivity and non-clinical ordinal effect magnitude.
- **Acceptance criteria**: §5.1 and §5.4 frame `-0.189` as an ordinal proxy reduction concentrated in high-posture durations (`RULA >= 5`) rather than clinical MSD protection, with explicit biomechanical rationale for `max(left, right)` and `p=8` sensitivity.

**R13: Stakeholder Harm Tail, Within-Crew Redistribution, Fatigue/Hierarchy of Controls, & Privacy**
- **Problem**: `22%` harmed crews lacks upper-tail (`50th/95th`) severity reporting, within-crew worker redistribution (`E_max - E_min`, non-peak station shifts) is hidden, permanent non-rotation misses localized fatigue/monotony & NIOSH engineering-control priority, and GDPR/worker-surveillance governance is missing (#1098).
- **Source**: `R2` (`W6`), `R3` (`W3`, `W4`), `DA` (`M7`, `M8`).
- **Requirement**: Compute from saved `results/stage8_v4/v5_crossfit.parquet` / `v5_m4.parquet` / `partA_per_crew.parquet` exact distributional percentiles (50th/95th) of harmed crews and intra-crew worker exposure spread (`E_max - E_min`) / station shifts; add dedicated socio-technical, engineering-controls hierarchy, unmeasured force/torque, and privacy/consent governance paragraphs in §5.4.
- **Acceptance criteria**: §5.1 and §5.4 report verified harm-tail and intra-crew spread distributions alongside explicit OSH hierarchy-of-controls, cumulative fatigue, and workplace privacy governance disclosures.

**R14: Shop-Floor Station Transfer Feasibility, M4 Cross-Checks, & Rotation Fairness**
- **Problem**: Synthetic 6-station recombination ignores tooling duplication, handoff transfers (`Op 9` bottleneck), and relaxed precedence beyond `99%/97%` observed-order subsets; `M4` is omitted from Table 3, Table 4, and Fig 5 despite headline prominence; and Abstract/Conclusion over-generalize rotation failure without static-partition/no-fatigue qualifiers.
- **Source**: `R3` (`W1`, `W2`), `EIC` (`W5`), `DA` (`M4`, `M6`).
- **Requirement**: Add explicit shop-floor engineering discussion of fixture/handoff costs, `Op 9` divisibility, and observed-order vs relaxed DAG boundaries; evaluate or explain `M4(0.10)` status on Figure 5 / Tables 3–4 (including adding `M4` cross-fit row to Fig 5 if regenerable from existing data); and qualify Abstract/Conclusion rotation statements explicitly.
- **Acceptance criteria**: Abstract, §5.3, §5.4, and Conclusion explicitly bound rotation conclusions to tested static-partition stationary simulations without fatigue kinetics, discuss fixture/transfer prerequisites, and clarify `M4` scope across diagnostic exhibits.

---

### Suggested Revisions (Should Fix / Consider)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source Reviewer | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Fix Fig 1 Panel 4 `ΔDose = −4.22 s/job (−6.43 pp)` conflation, restrict Fig 4(b) `>= 30` threshold line visually to positively weighted crews (`45.0`), remove `"Stage 8"` / `"primary"` cross-fit ambiguity in Fig 5, and archive stale PNGs (`fig2_pareto_cmax_emax.png`, `fig4_sensitivity_forest.png`) before Stage 4/5 LaTeX/DOCX/Poster rebuild. | SC-04 | minor | `figure: Figure 1 (fig0_framework.png), panel (2) M4(ε) runtime label and panel (4) ΔDose summary line` | 5 — inspected all 7 PNGs in `paper/figures/` | EIC, R1, R2 | should_fix | section: Figures 1–5 & `paper/figures/` cleanup | resolves `EIC W3/W4/W5` & `R1 W12` |
| S2 | Disambiguate symbol `w` (task index vs operator index vs `o`) across Eqs (1)–(7) and reserve `B` strictly for buffer capacity (`B = 2`) and `R` for bootstrap replicates across §1.1, §3.3, Fig 1, and Fig 4–5 captions. | SC-05 | minor | `text: Section 3.2 [P042], "station k is staffed by some operator w ∈ U (U contains the operators used so far, not the remaining ones)"` | 5 — audited mathematical notation §3.1–§3.3 & captions | EIC | should_fix | section: §1.1, §3.1–§3.3, Fig 4–5 captions | resolves `EIC W6/W7` notation clash |
| S3 | Define exact mathematical aggregation for `Δ peak worker E` in Table 4 (per-period mean vs max over all 4 periods/workers) and state per-operator integer split rounding (`144/217 = 66.4%`), `<= 5`-frame gap threshold, and Table 1 cell counts `N`/rightmost-column split source. | SC-13 | minor | `table: Table 4` | 5 — verified `stage0` split & Table 1/4 columns | R1 | should_fix | section: §4, Table 1, Table 4 | resolves `R1 W10/W11` provenance clarity |
| S4 | Correct `[P024]` attribution of Otto & Scholl (2011) to OCRA/EAWS/NIOSH ergonomic ceilings (reserving energy-expenditure rest allowances for Battini et al. 2016) and qualify the worker-invariant claim to lack of markerless 3D-kinematic parameterization. | SC-17 | minor | `text: [P024] "Ergonomic considerations were incorporated into line balancing by Otto and Scholl (2011), who enforced limits on predetermined energy expenditure scores"` | 5 — checked §2 bibliography accuracy | R2 | should_fix | section: §2 [P024] citation nuance | resolves `R2 W8` literature accuracy |
| S5 | Add a compact conceptual discussion of dynamic/sensor acquisition overhead on real shop floors (`t[w,a]` / `E[w,a]` capture latency) and zone-decomposition heuristics when `|C| > 6`. | SC-03 | minor | `text: [P044] "the combined M1, M2, M3(0.10), and M3(∞) solve finishes in 62.1 ms (median) per crew."` | 4 — shop-floor scaling analysis | R3 | consider | section: §5.4 / §6 scalability note | enhances `R3 W5` industrial deployment guidance |

---

## Revision Roadmap

### Source-traceability checklist

- [ ] R1 — obligation `must_fix`: Calibrate Abstract, Objectives, Methods, Figure 1, and Conclusion to disclose post-hoc M4/cross-fit status, known-operator evaluation scope, identical `E_max = 4.888` vs `M3(0.10)`, 22% harmed rate, and tempered `M4(0.05)` `[-9.4%, +1.1%]` throughput uncertainty.
- [ ] R2 — obligation `must_fix`: Restore and report full camera pitch-calibration sensitivity results (`alpha=17°`, `theta0 +- 5°`, per-trial baseline) in §5.4 / Table / Figure 5, and explicitly state in Limitation 2 `[P090]` that BOTH within-camera cohorts (`16`-op `[-0.601, +0.001]` and `9`-op `[+0.089]`) cross zero.
- [ ] R3 — obligation `must_fix`: Complete digital twin replication specs in §3.3 / §5.3: Station 1 supply/arrival rule, `B=2` blocking-after-service discipline, algebraic recursion equations, CRN indexing key across policies, SimPy equivalence run count, rotation boundary WIP rule, and single-cell held-out variance caveat.
- [ ] R4 — obligation `must_fix`: Explain Owen 6-way ESS collapse (`23.5 < 30`), report empirical positive-crew & ESS/degeneracy diagnostics for Table 2 (`3,000` cross-fit crews, noting held-out trial reuse across splits), Table 4 (`300` crews), and `000099302712` (`84` crews), and qualify MC coverage limits for non-linear DP / cross-split correlation.
- [ ] R5 — obligation `must_fix`: Apply and report Holm-Bonferroni (or simultaneous FWER) multiplicity adjustment across simultaneous policy contrasts in Table 2, Table 4, and Figure 5, explicitly qualifying post-hoc inferences and `p = 2..4` loss of significance.
- [ ] R6 — obligation `must_fix`: Reconcile Eq. (6) single-pass DP recurrence vs `M3`'s lexicographic `(C_max, sum T^2)` tie-breaking mechanism and state `M2v` `tau`-grid `[tau_min, tau_max]` search bounds explicitly.
- [ ] R7 — obligation `must_fix`: Clarify hardware & Numba-JIT parity in Table 3 (Exact DP vs memetic GA compilation backend and machine) and clearly distinguish the 30-crew GA benchmark (`62.1 ms`) from the 35-crew workstation log (`315.7 ms` / `457.0 ms` / `5.99 s`), adding `2^|C|` scaling caveats.
- [ ] R8 — obligation `must_fix`: Specify exact partition scope behind `N = 2,243` in §1 `[P013]`, test/report trial-clustered & small-sample (`N_op = 25` KR/Satterthwaite) robustness, state variance components and two-tailed p convention (`AR1`), and correct within-operation vs between-operation grouping phrasing.
- [ ] R9 — obligation `must_fix`: Compute and report an attrition/selection-bias comparison between the `16` excluded HA4M operators (`39%`) and `25` eligible operators (camera cohort, missingness rate, task duration, posture), and clarify whether the 25-operator pool & DAG were fixed or recomputed per cross-fit split.
- [ ] R10 — obligation `must_fix`: Tabulate exact 3D-joint-to-RULA vector formulas and fixed defaults (wrist/twist/load/leg/muscle-use `+1`), explain structural `AL1 = 0%` in Fig 2b, report `M4(0.10)` `HAE` percentage-point reduction under `muscle-use = 0` (`7.6%` baseline), and replace informal Fig 2b legend labels (`AL2/AL3/AL4`) plus Table 1/Fig 2 caveats.
- [ ] R11 — obligation `must_fix`: Resolve pending validation phrasing in Limitation 1 (`"awaits human panel scoring"`) — either integrate completed expert panel IRR metrics if scored or frame cleanly as kinematics-proxy proof-of-concept with future panel validation; discuss Kinect distal-joint occlusion (`Plantard 2015`; `Scataglini 2025`), seated/standing posture, and REBA omission rationale.
- [ ] R12 — obligation `must_fix`: Contextualize ergonomic significance of `ΔE_max = -0.189` on an ordinal 1–7 scale alongside `p = 2..4` loss of statistical significance and provide biomechanical rationale for unilateral `max(left, right)` vs bilateral averaging (`Table 5`, `[-0.365, +0.048]`).
- [ ] R13 — obligation `must_fix`: Quantify Stakeholder Coverage (#1098): report harmed-crew upper tail (`50th/95th` percentiles of the `22%` harmed crews), within-crew per-worker exposure & utilization redistribution (`E_max - E_min`), and discuss static monotony, NIOSH hierarchy of controls, unmeasured force/torque, and worker-sorting privacy/equity (`GDPR`/consent).
- [ ] R14 — obligation `must_fix`: Address physical shop-floor constraints & rotation fairness: discuss tooling/fixture duplication, station-transfer times, `Op 9` divisibility vs workstation redesign, relaxed precedence beyond observed-order tightening (`99%/97%`), M4 coverage gaps in Tables 3–4/Fig 5, and clarify in Abstract/Conclusion that rotation tested fixed `M3` partitions without fatigue-recovery dynamics.
- [ ] S1 — obligation `should_fix`: Fix Fig 1 Panel 4 `ΔDose = −4.22 s/job (−6.43 pp)` conflation, restrict Fig 4(b) `>= 30` threshold line visually to positively weighted crews (`45.0`), remove `"Stage 8"` / `"primary"` cross-fit ambiguity in Fig 5, and archive stale PNGs (`fig2_pareto_cmax_emax.png`, `fig4_sensitivity_forest.png`) before Stage 4/5 LaTeX/DOCX/Poster rebuild.
- [ ] S2 — obligation `should_fix`: Disambiguate symbol `w` (task index vs operator index vs `o`) across Eqs (1)–(7) and reserve `B` strictly for buffer capacity (`B = 2`) and `R` for bootstrap replicates across §1.1, §3.3, Fig 1, and Fig 4–5 captions.
- [ ] S3 — obligation `should_fix`: Define exact mathematical aggregation for `Δ peak worker E` in Table 4 (per-period mean vs max over all 4 periods/workers) and state per-operator integer split rounding (`144/217 = 66.4%`), `<= 5`-frame gap threshold, and Table 1 cell counts `N`/rightmost-column split source.
- [ ] S4 — obligation `should_fix`: Correct `[P024]` attribution of Otto & Scholl (2011) to OCRA/EAWS/NIOSH ergonomic ceilings (reserving energy-expenditure rest allowances for Battini et al. 2016) and qualify the worker-invariant claim to lack of markerless 3D-kinematic parameterization.
- [ ] S5 — obligation `consider`: Add a compact conceptual discussion of dynamic/sensor acquisition overhead on real shop floors (`t[w,a]` / `E[w,a]` capture latency) and zone-decomposition heuristics when `|C| > 6`.

---

## Journal-Supplied Deadline (Optional Transport)

- **Exact deadline from source letter**: `NOT PROVIDED`

---

## Response Letter Instructions

Please use a point-by-point Response to Reviewers covering every Required (`R1..R14`) and Suggested (`S1..S5`) item above, referencing verified `results/` / `src/` / `tests/` outputs for every empirical or mathematical update, plus exact manuscript location mappings across the updated canonical DOCX and synchronized LaTeX / PDF / Poster outputs.

---

## Closing

### Major Revision Version
We encourage you to carefully address all reviewers' comments (`R1..R14` and `S1..S5`) and submit a substantially revised manuscript together with a point-by-point response letter. Please note that the revised manuscript will undergo contract re-verification review (`Stage 3'`) against these frozen criteria before final integrity sign-off.

---

## Appendix: Full Reviewer Reports

Saved verbatim in workspace paths (read-only audit copies):
1. Journal-Fit Reviewer (`EIC`): `paper/pipeline_audit/reviews/eic.phase2.md`
2. Methodology Reviewer (`R1`): `paper/pipeline_audit/reviews/methodology.phase2.md`
3. Domain Reviewer (`R2`): `paper/pipeline_audit/reviews/domain.phase2.md`
4. Perspective Reviewer (`R3`): `paper/pipeline_audit/reviews/perspective.phase2.md`
5. Devil's Advocate (`DA`): `paper/pipeline_audit/reviews/da.phase2.md`

---

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (partial).
Not read:
- R2: the report has no suggested-references block.
- R3: the report has no suggested-references block.
No suggested reference could be read.

---

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 44 of 44 findings from 5 reviewers: it marked 1 as contradicted, and 23 cannot be checked from the manuscript alone.

The judge marked these findings as contradicted by the manuscript. The script checked only the words of each quote: that they occur in the manuscript, or, for words the finding quotes, that they do not. The judge gave the locations, and the script did not check them. Read each quote to decide:
- Reviewer 2 · W7: Conflation of within-operation duration–RULA association with across-operation task grouping
  > “Sum-of-squares leveling (M2) slightly increases peak posture (ΔEmax = +0.026), while exact duration-variance minimization (M2v) leaves peak exposure unchanged” (Section 5.1 \[P060\])

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

---

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 16: WMSD (the initials before its parentheses do not spell it)
- Body, line 29: EAWS (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 3 | Not defined | FIXED | 1 |
| Body | 3 | Not defined | FULL | 1 |
| Body | 3 | Not defined | IEOM | 1 |
| Body | 3 | Not defined | PAPER | 1 |
| Body | 12 | Not defined | DP | 11 |
| Body | 12 | Not defined | HA4M | 9 |
| Body | 12 | Defined after first use | RULA | 30 |
| Body | 18 | Not defined | ICC | 1 |
| Body | 30 | Not defined | OWAS | 1 |
| Body | 30 | Not defined | RGB | 1 |
| Body | 30 | Defined again | RULA | 30 |
| Body | 36 | Not defined | DAG | 3 |
| Body | 48 | Not defined | GA | 2 |
| Body | 48 | Not defined | IQR | 1 |
| Body | 50 | Defined again | CRN | 3 |
| Body | 58 | Not defined | TABLE | 5 |
| Body | 103 | Not defined | ESS | 1 |
| Body | 103 | Not defined | MC | 1 |
| Body | 158 | Not defined | AI | 1 |
| Body | 175 | Defined again | REBA | 2 |
| Body | 188 | Defined again | KUET | 3 |
| Body | 189 | Defined again | KUET | 3 |
