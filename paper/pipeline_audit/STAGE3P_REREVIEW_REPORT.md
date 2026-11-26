# Verification Review Report

**Round ID**: `ieom2026-pipe-001-rr1` (Revision `1`, #576 Spec B Three-Gate Re-Review Contract `1.1`)  
**Manuscript**: *Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment: Integrating 3D Skeletal Kinematics, Exact Lattice Dynamic Programming, and Stochastic Digital Twins*  
**Traceability Sidecar**: `paper/pipeline_audit/replay/RE_REVIEW_PHASE2B_TRACEABILITY.json` (`verdict_record_hash`: `d35be3a253aa435e75e95de4eba78a977e09377b732ace876f80ec19e67c5ff5`)

---

## Judge Record (#539)

- **Verification judge**: Active session verification model (`role-separated 3-gate verifier; ARS_CROSS_MODEL not enabled`)
- **Round-1 panel provenance**: Closed invalid carrier (`status: invalid`, `reason: schema_invalid`, `fresh_context_scope: within_panel_attempt_only`, `axes: {role_separated: unknown, fresh_context: unknown, blind_to_peer_outputs: unknown, model_family_distinct: unknown, provider_distinct: unknown, human_distinct: unknown}` per `re_review_mode_protocol.md` § Judge identity recording). Replay validation via `review_panel_provenance.py` on `paper/pipeline_audit/reviews/panel_provenance.json` (raw `sha256: b7ccbe0763c29be0fd27517961328c7d6baa694f285dbfde9cd0c426e3381e01`) returned `schema_invalid` due to missing `contract_sha256`, `normalized_manifest_sha256`, `execution_topology_sha256`, `independence_claim`, and `correlated_error_disclosure.reason` plus unexpected `contract_sha256_lf_canonical`/`contract_sha256_windows_crlf` fields; `STAGE3_EDITORIAL_DECISION.md` is display-only.
- **Blind cross-model pass**: `not_configured` (`cross_model_active: false` in `RE_REVIEW_INPUT_MANIFEST.json`; every `must_fix` row carries `not_configured`, and the run-level single-family disclosure below applies).
- **Pre-committed criteria**: `7c815bad49e84ff1bdbea2e899ce87c60a32aec97121b592af507404b3bab497` (`RE_REVIEW_PHASE1_PRECOMMITMENT.json` JCS SHA-256, bound to `input_manifest_hash: 9e13a2042b8a396c84a13bec5e198d25cbfd4f95d475e83fe43639cc7c67f1ed`).
- **Prompt/rubric surfaces**: `academic-paper-reviewer/references/re_review_mode_protocol.md` (#576 Spec B Three-Gate Orchestration, Decision Derivation, New-Issue Attribution, Verifier Routing, Judge Provenance, Re-Review Output Format) and `shared/contracts/re_review/{input_manifest,precommitment,verdict_record,traceability}.schema.json` (`contract_version: "1.1"`).
- **Reviewer configuration**: `round1_cards_reused` (`paper/pipeline_audit/STAGE3_PHASE0_CARDS.md`, `sha256: c8fd25547af5676b3f840f74888ecaed5fd1e75f3e2067c109c36dc28bb3e8ef`).
- **Routing**: `card_mapped` (`EIC`: `REV-R1`, `REV-S1`, `REV-S2`; `R1`: `REV-R2`..`REV-R9`, `REV-S3`; `R2`: `REV-R10`..`REV-R13`, `REV-S4`; `R3`: `REV-R14`, `REV-S5`).
- **Apply-report chain**: `apply_chain_witness: pass` (`paper/pipeline_audit/replay/apply_report_r1.json` format `1.3`, `base_draft_hash: e3e5cf37035c` -> `output_draft_hash: 51ae3c791d62`, `patch_digest` bound to `revision_patch_r1.json`, `authorization_witness.status: pass`, `unregistered_claim_drift_review_required: true`, replayed through `REVISION_EVIDENCE_BUNDLE_S4.json`).
- **Evidence seen by the judge**: Original anchored manuscript (`v2_anchored.md`), revised anchored manuscript (`v3_anchored.md`), immutable roadmap (`replay_roadmap.json`), Editorial Decision (`STAGE3_EDITORIAL_DECISION.md`), Round-1 cards (`STAGE3_PHASE0_CARDS.md`), Round-1 Sprint Contract (`sprint_contract_full.json`), patch & apply report (`revision_patch_r1.json`, `apply_report_r1.json`), evidence bundle (`REVISION_EVIDENCE_BUNDLE_S4.json`), Response to Reviewers (`STAGE4_RESPONSE_TO_REVIEWERS.md`, withheld until Phase 2B), and verified `results/` / `src/` / `tests/` / `STAGE4_DIAGNOSTICS.json` artifacts (`replay_author_adjudication.json` copied strictly as checker-bound sidecar carriage).
- **Judging budget**: Three-gate sequential verification (`Phase 1` pre-commitment + `Phase 2A` persuasion-blind evidence audit + `Phase 2B` letter-revealed synthesis + `check_re_review_synthesis.py` full recomputation).

This verification round ran on the same model family that drove the revisions; over-optimization to this judge's latent biases is possible (Ren et al. 2026, arXiv:2607.13104 §8.1.2).

---

## Decision

**Major Revision** (`decision_state: Major Revision`, `reject_recommended: false`, `[MATRIX-COMMITTED]`)

- **Blocking triggers**: Base rule **B3** triggers immediately because Phase 2A identified **3 `major` `regression`-attributed new issues** (`NEW-1`, `NEW-2`, `NEW-4`, plus `minor` regression `NEW-3`). Independently, rule **B4** would also yield `Major Revision` because **4 `must_fix` items retain `must_fix` residual gaps** (`REV-R2`, `REV-R3`, `REV-R5`, `REV-R14`).
- **Additional residuals & progress**: 4 more `must_fix` items retain `should_fix` residual gaps (`REV-R1`, `REV-R4`, `REV-R9`, `REV-R10`); 6 `must_fix` items (`REV-R6`, `REV-R7`, `REV-R8`, `REV-R11`, `REV-R12`, `REV-R13`), all 4 `should_fix` items (`REV-S1`–`REV-S4`, `should_fix_addressed_rate = 4/4 = 100%`), and the 1 `consider` item (`REV-S5`) are `FULLY_ADDRESSED`.
- **Phase 2A -> Phase 2B adjustments**: `adjustments = []` (0 adjustments). Comparing `STAGE4_RESPONSE_TO_REVIEWERS.md` against the revised manuscript and source code/result artifacts confirmed that none of the remaining defects or regressions were resolved or rebutted by the pre-Phase-2A response letter.

---

## Revision Response Checklist

### must_fix — Required Revisions

| Transport ref | Original Review Comment | Author triage | Author's Claim | Response Status | Revision Location | Verified? | Cross-model (#539) | Quality Assessment |
|---|---|---|---|---|---|---|---|---|
| R1 (`REV-R1`) | Calibrate Abstract, Objectives, Methods, Figure 1, and Conclusion to disclose post-hoc M4/cross-fit status, known-operator evaluation scope, identical `E_max=4.888` vs `M3(0.10)`, 22% harmed rate, and tempered `M4(0.05)` throughput uncertainty `[-9.4%, +1.1%]`. | `will_address` | Letter (`Required 1`) claims verbatim updates across `[P007]`, Fig. 1 `[P030]`, `[P039]`–`[P040]`, `[P057]`–`[P061]`, and `[P099]` disclosing post-hoc `M4`/cross-fit, known-operator scope, `E_max = 4.888`, 22% harmed, and `M4(0.05)` `[-9.4%, +1.1%]`. | `PARTIALLY_ADDRESSED` | Abstract `[P007]`; §3 Fig. 1 `[P030]` (`fig0_framework.png`); §3.1 `[P038]`–`[P040]`; §5.1 `[P057]`, `[P061]`; §6 `[P099]` | `PARTIAL` | `not_configured` | Post-hoc `M4`/cross-fit, known-operator scope, 22% harmed, and `[-9.4%, +1.1%]` were added, and `[P057]`/`[P074]` tag seed-0 `M3` as confirmatory; however, `[P007]`, `[P030]`, `[P038]`–`[P040]`, and `[P099]` omit an explicit `pre-specified primary` label on single-split `M3(0.10)`, and `[P007]` omits `E_max = 4.888` (residual `should_fix`). |
| R2 (`REV-R2`) | Restore and report pitch-calibration sensitivity results (`alpha=17 deg`, `theta0 +- 5 deg`, per-trial baseline) in §5.4 and state in Limitation 2 that both within-camera cohorts (`16`-op `[-0.601, +0.001]` and `9`-op `[+0.089]`) cross zero. | `will_address` | Letter (`Required 2`, `Q2`) claims Table 6 `[P088]` and §5.4 `[P085]` report all 5 Gate G8' calibration baselines and Limitation 2 `[P092]` states both within-camera null CIs (`[-0.601, +0.001]` and `[-0.171, +0.743]`). | `PARTIALLY_ADDRESSED` | §4 `[P054]`; §5.4 `[P085]`, Table 6 `[P088]` (`paper/tables/table_pitch.tex`), Limitation 2 `[P092]` | `PARTIAL` | `not_configured` | Limitation 2 `[P092]` adds both null CIs, but §5.4 `[P085]` and Table 6 `[P088]` report only point estimates and omit 95% Owen CIs for all pitch sensitivities (`17°`, `theta0 ± 5°`, per-trial). Table 6 also embeds `NEW-4` (Mean RULA and hardcoded `M1 E_max` move in opposite directions under `theta0 ± 5°`) and `[P092]` splices `B=1,000`/`B=2,000` runs (`NEW-3`) (residual `must_fix`). |
| R3 (`REV-R3`) | Complete digital twin replication specs in §3.3 and §5.3 (Station 1 supply/arrivals, `B=2` blocking-after-service, recursion equations, CRN indexing key, SimPy verification run counts, rotation boundary WIP rule, 1–2 trial cell variance caveat). | `will_address` | Letter (`Required 7`, `Q6`) claims `[P046]`, `[P080]`, and `[P096]` document saturated Station 0 arrivals, `B=2` BAS recursion, `0.0` SimPy equivalence over `500 × 6` jobs, CRN (`777000+...`, `rho = 0.892`), replication counts, `4 × 500` WIP continuity, and 1–2 cell limits. | `PARTIALLY_ADDRESSED` | §3.3 `[P046]`; §5.3 `[P080]`; §5.4 Limitation 6 `[P096]` | `PARTIAL` | `not_configured` | BAS recursion, Station 0/5 rules, 500-job SimPy check, and `4 × 500` rotation WIP match code, but `[P046]` and the letter repeat the unverified `rho = 0.892` claim (`NEW-2`), omit documenting distinct CRN stream keys (`900000+...`, `880000+...`, non-CRN `primary_results_ci.json`), and omit that 1–2-trial resampling understates within-cell duration variance (residual `must_fix`). |
| R4 (`REV-R4`) | Explain Owen 6-way ESS collapse (`23.5 < 30`), report empirical positive-crew and ESS/degeneracy diagnostics for Table 2 (`3,000` crews), Table 4 (`300` crews), and cam `000099302712` (`84` crews), and qualify MC coverage for non-linear DP and cross-split 73-trial reuse. | `will_address` | Letter (`Required 8`) claims Fig. 4b restricts `>= 30` to the `45.0` bar, Fig. 4a plots real `R=2,000` KDEs, full ESS/degeneracy diagnostics appear for seed 0, Table 2, Table 4, and cam `000099302712`, and MC validation is bounded to additive/pairwise models. | `PARTIALLY_ADDRESSED` | §3.3 `[P047]`–`[P049]`; §5.1 Table 2 `[P058]`; §5.2 Fig. 4 `[P071]`; §5.3 Table 4 `[P081]`; §5.4 Limitation 2 `[P092]` | `PARTIAL` | `not_configured` | Table 2, Table 4, Fig. 4b, and `[P049]` satisfy core diagnostics and MC bounds, but Limitation 2 `[P092]` mixes `B=1,000` CIs/p-values (`[-0.601, +0.001]`, `p=0.070`; `p=0.953`) with `B=2,000` degeneracy/ESS metrics (`2.95%` / `ESS=9.6`; `35.45%` / `ESS=1.0`, whose `B=2,000` CIs/p-values are `[-0.645, 0.000]`, `p=0.052` and `[-0.171, +0.743]`, `p=0.916`; `NEW-3`), and `[P049]` cites `138` trials instead of the 29-op cross-fit superset across 217 trials (residual `should_fix`). |
| R5 (`REV-R5`) | Apply and report Holm-Bonferroni (or simultaneous FWER) multiplicity adjustment across simultaneous policy contrasts in Table 2, Table 4, and Figure 5, qualifying post-hoc multiplicity. | `will_address` | Letter (`Required 9`) claims confirmatory `M3` seed-0 vs exploratory Table 2 (20 tests) & Table 4 (15 tests) families are separated and exact `p_raw`, `p_Holm,5`, and `p_Holm,20`/`p_Holm,15` were added to Table 2, Table 4, and Fig. 5. | `PARTIALLY_ADDRESSED` | §5.1 `[P057]`, Table 2 `[P058]`, `[P061]`; §5.2 Fig. 5 `[P074]`; §5.3 Table 4 `[P081]`, `[P083]`; §5.4 `[P085]` | `PARTIAL` | `not_configured` | Confirmatory `v4_inference.json` `A_primary_family_holm` (`p_holm = 0.08` across `M3(0.00/0.05/0.10/0.20)` vs `M1`) is omitted from prose and tables; Table 2 omits Holm/raw p-values for 13/20 contrasts; Table 4 omits all non-throughput Holm values; and `[P085]` omits exact `p=2, 4` null CIs (`[-0.372, +0.016]`, `[-0.401, +0.011]`) (residual `must_fix`). |
| R6 (`REV-R6`) | Reconcile Eq. (6) single-pass DP recurrence vs `M3` lexicographic `(C_max, sum T^2)` tie-breaking and state `M2v` `tau`-grid `[tau_min, tau_max]` endpoints explicitly. | `will_address` | Letter (`Required 10`) claims `[P017]` and `[P044]` specify `M1` binary search, `M3(eps)` nested `(E_cap, T_cap)` searches achieving `(E_max*, C_max, sum T_k^2)` optimality, and `M2v` `0.05 s` `tau`-grid + 6 fixed-point steps. | `FULLY_ADDRESSED` | §1.1 `[P017]`; §3.2 `[P043]`–`[P044]` (Eq. (6)) | `YES` | `not_configured` | Fully addressed against committed Phase 1 operationalization and matches `src/ergo/dp_solver.py` and `v4tools.py` (minor note: code uses `2.0*C_max(M2) >= 2.0*C_max*(M1)` as upper `tau` grid bound). |
| R7 (`REV-R7`) | Clarify Table 3 hardware/Numba-JIT parity between Exact DP and memetic GA, reconcile 30-crew GA benchmark (`62.1 ms`) vs 35-crew workstation log (`315.7 ms` / `457.0 ms` / `5.99 s`), and add `2^|C|` scaling caveats. | `will_address` | Letter (`Required 11`, `Q5`) claims `[P007]`, `[P030]`, `[P044]`, Table 3 `[P076]`–`[P079]`, and `[P099]` disclose Windows 8-core Intel / Python 3.11.9 / Numba 0.61.2 `@njit` vs pure-Python GA parity, reconcile 30- vs 35-crew timings, and add `O(2^|C|)` limits. | `FULLY_ADDRESSED` | Abstract `[P007]`; Fig. 1 `[P030]`; §3.2 `[P044]`; §5.3 Table 3 `[P076]`–`[P079]`; §5.4 `[P093]`; §6 `[P099]` | `YES` | `not_configured` | Fully addressed; all reported timings match `dp_model_timings.json` and `ga_benchmark_v2_results.json`, JIT vs pure-Python parity is disclosed, and `2^|C|` scaling bounds are stated. |
| R8 (`REV-R8`) | Specify exact partition behind `N=2,243` in §1 `[P013]`, run/report trial-clustered & small-sample (`N_op=25` KR/Satterthwaite) robustness check, report variance components & two-tailed p convention (`AR1`), and fix within- vs between-operation phrasing. | `will_address` | Letter (`Required 12`) claims `[P013]` and `[P099]` document `N=2,243/2,346` (`1,456` train + `787` held-out), variance components (`sigma^2_op`, `sigma^2_resid`, `ICC = 0.437`), two-tailed `p`, `t24`, crossed `(1|Op)+(1|Trial)`, partition fits, and strictly within-operation scope. | `FULLY_ADDRESSED` | §1 `[P013]`; §6 Conclusion `[P099]` | `YES` | `not_configured` | Fully addressed; every mixed-model coefficient, variance component, two-tailed p-value, `t24` check, crossed-effects check, and split fit matches `STAGE4_DIAGNOSTICS.json` verbatim. |
| R9 (`REV-R9`) | Audit and compare 16 excluded (`39%`) vs 25 eligible HA4M operators across camera cohort, missingness rate, speed, and scorable posture; clarify whether 25-operator pool and DAG were recomputed per cross-fit split. | `will_address` | Letter (`Required 3`, `Q2`, `Q3`) claims `[P054]` and `[P096]` compare 25 retained vs 16 excluded operators and states cross-fit eligibility (`23–27`, 29 unique) and DAGs (`75–110` ideals) were re-derived strictly inside each training fold. | `PARTIALLY_ADDRESSED` | Abstract `[P007]`; §3.1 `[P032]`; §4 `[P054]`; §5.1 Table 2 `[P058]`; §5.4 Limitation 6 `[P096]` | `PARTIAL` | `not_configured` | Attrition comparison matches `STAGE4_DIAGNOSTICS.json`, but both `[P054]` and the letter inaccurately claim cross-fit operator eligibility was recomputed strictly per training fold: `src/ergo/v4tools.py:70-82` (`build(seed)`) evaluates eligibility across BOTH train and held-out partitions of each fold (only `dag_closure` uses train only); `[P032]` also contains `NEW-1` (residual `should_fix`). |
| R10 (`REV-R10`) | Tabulate exact 3D-joint-to-RULA vector rules and fixed defaults (wrist/twist/load/leg/muscle-use `+1`), explain `AL1=0%` structural floor in Fig 2b, report `M4(0.10)` pp HAE change under `mu0` (`7.6%` baseline), update Fig 2b canonical `AL2/AL3/AL4` labels, and add Table 1/Fig 2 caveats. | `will_address` | Letter (`Required 4`, `Q1`) claims `[P054]` tabulates exact 3D-to-RULA geometry from `angles.py`/`rula.py` + defaults, derives `AL1=0%`, reports `mu0` `-1.52 pp` (`7.60% -> 6.08%`, `[-3.12, -0.003]`), relabels Fig. 2b to `AL2/AL3/AL4`, and adds caveats. | `PARTIALLY_ADDRESSED` | §4 Table 1 `[P052]`, `[P054]`; §5.2 Fig. 2 `[P065]` (`fig1_skeleton_rula_timeseries.png`); §5.4 `[P085]`, Table 5 `[P086]` | `PARTIAL` | `not_configured` | `mu0` pp change, `AL1=0%` proof, Fig. 2b `AL2/AL3/AL4` labels, and Table 1/Fig. 2 caveats are verified; however, `[P054]` still omits the trigonometric keypoint-vector equations in `src/ergo/angles.py`, omits Lookup Table A/B/C matrices, and conflates separate twist (`+1`) and lateral bend (`+1`, up to `+2` in `rula.py:61,69`) penalties as `+1 twist/tilt >= 15 deg` (residual `should_fix`). |
| R11 (`REV-R11`) | Resolve interim validation phrasing in Limitation 1 (`"awaits human panel scoring"`) cleanly, address single-Kinect distal joint occlusion (`Plantard 2015`; `Scataglini 2025`), seated vs standing posture, and REBA omission rationale. | `will_address` | Letter (`Required 5`, `Q1`) claims Limitation 1 `[P091]` adopts kinematics-proxy framing (archiving the 100-frame packet as future work), `[P025]`/`[P091]` cite Plantard (2015) & Scataglini (2025), and `[P054]`/`[P091]` explain standing mode and REBA exclusion. | `FULLY_ADDRESSED` | §2 `[P025]`; §4 `[P054]`; §5.4 Limitation 1 `[P091]` | `YES` | `not_configured` | Fully addressed across §2 `[P025]`, §4 `[P054]`, and Limitation 1 `[P091]` (minor post-letter note: Abstract `[P007]` retains `"await physical expert validation"` in passing). |
| R12 (`REV-R12`) | Contextualize clinical/practical magnitude of `delta E_max=-0.189` on ordinal 1–7 RULA alongside `p=2..4` non-significance and justify asymmetric `max(left, right)` vs bilateral averaging (`[-0.365, +0.048]`, Table 5). | `will_address` | Letter (`Required 6`) claims `[P061]` and `[P085]`/`[P091]` frame `-0.189` as ordinal non-clinical shift (`-6.43 pp`), justify `max(L,R)` vs diluted `mean` (`[-0.365, +0.048]`, `-7.22 pp` under `M4`), and explain `p=2, 4` overlap vs `p=8..32`. | `FULLY_ADDRESSED` | §5.1 `[P061]`; §5.4 `[P085]`, Table 5 `[P086]`, Limitation 1 `[P091]` | `YES` | `not_configured` | Fully addressed; ordinal non-clinical framing, dominant-limb `max(L,R)` rationale, bilateral attenuation, and `p=2, 4` explanations match verified results. |
| R13 (`REV-R13`) | Quantify Stakeholder Coverage (#1098): report harmed-crew upper tail (`50th/95th` percentiles among `22%` harmed), within-crew worker exposure spread (`E_max - E_min`) & station utilization shifts, plus OSH hierarchy of controls, static fatigue/monotony, force/torque limits, and worker privacy governance. | `will_address` | Letter (`Required 13`, `Q4`) claims `[P061]` reports harmed-tail percentiles (`+0.113`, `+0.412`, `+0.519`, `+1.235`), within-crew spread (`1.619 -> 1.483`), and non-peak shifts, and Limitation 7 `[P097]` adds OSH hierarchy of controls, unmeasured loads, and privacy governance. | `FULLY_ADDRESSED` | §5.1 `[P061]`; §5.4 Limitation 7 `[P097]` | `YES` | `not_configured` | Fully addressed; every harmed-tail quantile, within-crew exposure metric, OSH engineering-control priority, and worker privacy safeguard matches `STAGE4_DIAGNOSTICS.json`. |
| R14 (`REV-R14`) | Address physical shop-floor deployment barriers & rotation scope: tooling/fixture duplication, station-transfer delays, `Op 9` divisibility, relaxed vs observed-order DAG bounds, `M4` coverage gap in Tables 3–4/Fig 5, and bound Abstract/Conclusion rotation takeaways strictly to tested stationary `M3`-partition schedules. | `will_address` | Letter (`Required 14`, `Q7`) claims `[P032]` qualifies observed-order precedence `(referencing 99% and 97% lattice relaxations)`, `[P083]`/`[P093]`/`[P074]` cover tooling/handoffs/`Op 9`/`M4`, and `[P007]`/`[P080]`/`[P083]`/`[P099]` bound rotation to stationary `M3` without fatigue recovery. | `PARTIALLY_ADDRESSED` | Abstract `[P007]`; §3.1 `[P032]`; §5.2 Fig. 5 `[P074]`; §5.3 `[P080]`, `[P083]`; §5.4 Limitation 3 `[P093]`; §6 `[P099]` | `PARTIAL` | `not_configured` | Stationary `M3` rotation qualifiers, tooling/`Op 9` caveats, and `M4` scope notes were added, but both `[P032]` and the letter reverse the `99%/97%` lattice monotonicity: `[P032]` falsely states `99%` and `97%` thresholds `"expand the lattice"` (and the letter calls them `"relaxations"`), whereas lowering agreement from 100% adds ordering edges and contracts `J(P)` from `75` ideals (`401,307` maps) to `27` (`22,425`) and `21` (`8,827`) (`NEW-1`, residual `must_fix`). |

Response Status vocabulary: `FULLY_ADDRESSED` / `PARTIALLY_ADDRESSED` / `NOT_ADDRESSED` / `MADE_WORSE` / `CANNOT_VERIFY`. Verified? maps `FULLY` -> `YES`, `PARTIALLY` -> `PARTIAL`, `NOT_ADDRESSED`/`MADE_WORSE` -> `NO`, `CANNOT_VERIFY` -> `CANNOT_VERIFY`. Zero post-2A adjustments were booked.

### should_fix — Suggested Revisions

| # | Original Review Comment | Response Status | Notes |
|---|---|---|---|
| S1 (`REV-S1`) | Fix Fig 1 Panel 4 `ΔDose = -4.22 s/job (-6.43 pp)` conflation, restrict Fig 4(b) `>=30` dashed line to positively weighted crews (`45.0`), standardize Fig 5 primary/Stage 8/split labels, and remove/archive obsolete PNGs (`fig2_pareto_cmax_emax.png`, `fig4_sensitivity_forest.png`). | `FULLY_ADDRESSED` | Rebuilt all 5 active figures cleanly; archived stale v1 PNGs in `results/archive_v1_figures/`; matches letter (`Suggested 15`). |
| S2 (`REV-S2`) | Disambiguate symbol `w` (task vs operator vs `o`) across Eqs. (1)–(7) and reserve `B` for buffer capacity (`B=2`) and `R` for bootstrap replicates across captions and §3.3. | `FULLY_ADDRESSED` | Standardized `j` (tasks), `w = pi(k)` (operators), `B = 2` (buffers), and `R = 2,000` (bootstrap replicates) across Eqs. (1)–(7), prose, and captions; matches letter (`Suggested 16`). |
| S3 (`REV-S3`) | Define `Δ peak worker E` mathematical aggregation in Table 4, document per-operator integer split rounding (`144/217=66.4%`), state the `<=5`-frame interpolation gap threshold, and state Table 1 cell `N` and rightmost-column partition. | `FULLY_ADDRESSED` | Added shift-level `Ēw` equation in `[P080]`, `<= 5`-frame gap & `144/73` split rounding in `[P054]`, and pooled column definition + cell count ranges (`N_tr = 82–90 [1,456]`, `N_he = 44–47 [787]`, `N = 126–137 [2,243]`) in `[P052]`; matches letter (`Suggested 17`). |
| S4 (`REV-S4`) | Correct `[P024]` citation of Otto & Scholl (2011) to OCRA/EAWS/NIOSH ergonomic ceilings (reserving energy expenditure for Battini et al. 2016) and qualify the worker-invariant statement for prior ergonomic ALWABP work. | `FULLY_ADDRESSED` | Corrected Otto & Scholl (2011) vs Battini et al. (2016) in `[P024]` and scoped ALWABP contrast to empirical per-operator 3D skeletal measurements; matches letter (`Suggested 18`). |

*`should_fix_addressed_rate`: **4 / 4 (100.0%)** (`numerator = 4`, `denominator = 4`).*

### consider — Nice to Fix

| # | Original Review Comment | Response Status |
|---|---|---|
| S5 (`REV-S5`) | Add a brief note on shop-floor data acquisition latency for worker-specific matrices and heuristic/zone decomposition when line size exceeds 6-station DP tractability (`O(m |J(P)|^2 |C| 2^|C|)`). | `FULLY_ADDRESSED` |

---

## New Issues (Discovered During Revision — Frozen at `[EVIDENCE-COMMITTED]`)

| # | Attribution | Severity | Nearest Item | Location | Description |
|---|---|---|---|---|---|
| NEW-1 | `regression` | `major` | `REV-R14` | `text: v3_anchored.md [P032] Section 3.1` | `[P032]` (plus `CAMERA_READY.tex:104` / `.md:75`) falsely asserts that `"99% and 97% agreement thresholds on seed 0 expand the lattice"` relative to the 100% primary DAG (75 ideals, 401,307 maps). Lowering the agreement threshold admits more edges and **contracts** `J(P)` to 27 ideals (22,425 maps) at 99% and 21 ideals (8,827 maps) at 97% (`g6_verification.json`, `src/10_run_sensitivities.py`). |
| NEW-2 | `regression` | `major` | `REV-R3` | `text: v3_anchored.md [P046] Section 3.3` | `[P046]` (plus `CAMERA_READY.tex:126` / `.md:89`) newly asserts `"achieving rho = 0.892 variance reduction"` for CRN—a statistic absent from all simulation scripts and `results/` outputs (appearing only as a legacy hardcoded label in `29_make_framework_figure.py` / `32_make_drawio_framework.py` and already dropped from rebuilt `fig0_framework.png`). |
| NEW-3 | `regression` | `minor` | `REV-R2` | `text: v3_anchored.md [P092] Section 5.4 Limitation 2` | `[P092]` (plus `CAMERA_READY.tex:221`) splices two different bootstrap runs for within-camera cohorts: CIs/p-values (`[-0.601, +0.001]`, `p = 0.070`; `p = 0.953`) come from `v4_inference.json` (`B = 1,000`), whereas degeneracy/ESS metrics (`2.95%`, `ESS = 9.6`; `35.45%`, `709/2,000`, `ESS = 1.0`) come from `STAGE4_DIAGNOSTICS.json` (`B = 2,000`, whose actual CIs/p-values are `[-0.645, 0.000]`, `p = 0.052` and `[-0.171, +0.743]`, `p = 0.916`). |
| NEW-4 | `regression` | `major` | `REV-R2` | `table: v3_anchored.md [P088] Table 6 & paper/tables/table_pitch.tex` | Table 6 (`[P088]`) displays an unresolved directional contradiction between instance Mean RULA (`N = 3,545`) and `M1`/`M3(0.10)` `E_max`: shifting `theta0 + 5°` lowers Mean RULA (`4.397 -> 4.221`, matching `operation_instances.csv`) yet increases hardcoded `M1 E_max` (`5.136 -> 5.187`), whereas `theta0 - 5°` raises Mean RULA (`4.642`) yet lowers `M1 E_max` (`5.090`) because `src/10_run_sensitivities.py:165-207` hardcoded `M1/M3` constants for camera rows. |

### Post-Letter Observations (Decision-Inert, Phase 2B)

1. `STAGE4_RESPONSE_TO_REVIEWERS.md` misaligns its `Letter Ref` numbering relative to `STAGE3_EDITORIAL_DECISION.md` (`R1..R14`, `S1..S5`), labeling e.g. `REV-R3` as `Required 7`, `REV-R9` as `Required 3`, and `REV-S1..S5` as `Suggested 15..19`.
2. `STAGE4_RESPONSE_TO_REVIEWERS.md` repeats the ungrounded `rho = 0.892` claim (`REV-R3` / `NEW-2`), inaccurately asserts per-training-fold cross-fit operator eligibility (`REV-R9`, contradicted by `src/ergo/v4tools.py:70-82`), and describes `99%/97%` thresholds as `"lattice relaxations"` (`REV-R14` / `NEW-1`).
3. Minor cross-block text polish remaining: Abstract `[P007]` retains `"posture scores await physical expert validation"` while `[P091]` reframes validation as future work (`REV-R11`), `[P063]` prints `23.2 s` for Op 9 versus `23.21 s` in `[P083]`/`[P093]` and `CAMERA_READY.tex`, and `[P012]` uses station index `T_s` where Eqs. (1)–(5) use `T_k`.
4. The letter lists synchronized DOCX/LaTeX/PDF/Poster exports (`IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx` `sha256: fc7afa69...`); replay verification covered the hash-bound canonical anchored draft `v3_anchored.md`, so all export formats must be regenerated cleanly after Stage 4' repairs.

---

## Decision Rationale

1. **Step 1 — Gates (`G0`, `G1`, `G2`)**:
   - `G0` (`PASS`): All 11 manifest keys (`contract_version: "1.1"`, `cross_model_active: false`), hash chain (`manifest` -> `precommitment` -> `verdict_record`), `REVISION_EVIDENCE_BUNDLE_S4.json` replay, and `apply_chain_witness = "pass"` verified cleanly.
   - `G1` (`PASS`): `adjustments = []`; zero rows differ between `phase2a_verdict` and `final_verdict`.
   - `G2` (`PASS`): Zero dissents (`bound_tripped = false`), zero cross-model divergences (`not_configured`), and zero escalation exceptions.
2. **Step 2 — Base Decision Derivation (First Match Wins)**:
   - `B1` (`False`): Zero `must_fix` `MADE_WORSE` with `critical` severity; zero `critical` regressions.
   - `B2` (`False`): `0 / 14` (`0% < 50%`) `must_fix` items in `{NOT_ADDRESSED, MADE_WORSE}`.
   - **`B3` (`True` -> `Major Revision`, `reject_recommended: false`)**: Fires on **3 `major` `regression`-attributed new issues** (`NEW-1`, `NEW-2`, `NEW-4`).
   - *(Note: `B4` would also trigger independently via 4 `must_fix` items with `residual_obligation_class: must_fix` — `REV-R2`, `REV-R3`, `REV-R5`, `REV-R14`; `should_fix_addressed_rate = 4/4 = 100%`.)*
3. **Step 3 — Floors**: `escalations = []` -> final `decision_state = "Major Revision"`.

---

## Residual Issues & Stage 4' Repair Action List

To clear Stage 3' cleanly in Round 2, Stage 4' should execute the following targeted repairs (re-running source scripts where needed, updating `v3_anchored.md` via patch chain, and syncing downstream DOCX/LaTeX/PDF/Poster artifacts):

1. **Fix Major & Minor Regressions (`NEW-1`..`NEW-4`)**:
   - **`NEW-1` / `REV-R14` (`[P032]`)**: Replace `"expand the lattice"` with the verified contraction counts (`27` ideals / `22,425` maps at `99%` and `21` ideals / `8,827` maps at `97%` vs. `75` ideals / `401,307` maps at `100%`, matching `g6_verification.json`).
   - **`NEW-2` / `REV-R3` (`[P046]`, `[P096]`)**: Delete the unverified `"achieving rho = 0.892 variance reduction"` clause (or compute and persist a verified CRN correlation diagnostic across actual simulation scripts/outputs), explicitly document the distinct CRN seed schemes (`777000+...` Table 2, `900000+...` Table 6/Fig. 5, `880000+...` Table 4, non-CRN `primary_results_ci.json`), and explicitly state that resampling from 1–2 held-out instances per cell understates within-cell duration variance.
   - **`NEW-4` / `REV-R2` (`[P085]`, `[P088]` Table 6)**: Replace hardcoded `src/10_run_sensitivities.py` constants with a clean, script-computed sensitivity table from actual `stage2_scoring` pitch columns (`rula_g17`, `rula_offset_p5`, `rula_offset_m5`, `rula_per_trial`) including **95% Owen pigeonhole CIs** across `alpha = 17°`, `theta0 ± 5°`, and per-trial standing baselines, resolving the inverse-sign contradiction against Mean RULA (`4.221` / `4.642`).
   - **`NEW-3` / `REV-R4` (`[P092]`, `[P049]`)**: Align `[P092]` consistently to the `B = 2,000` run (`[-0.645, 0.000], p = 0.052` and `[-0.171, +0.743], p = 0.916`) alongside its `B = 2,000` degeneracy/ESS metrics, and correct `[P049]` from `"138 trials"` to `"217 trials across 29 unique operators"`.
2. **Close Remaining `must_fix` Residual (`REV-R5`)**:
   - **`REV-R5` (`[P057]`, `[P058]`, `[P081]`, `[P085]`)**: Report `v4_inference.json` `A_primary_family_holm` (`p_holm = 0.08` across `M3(0.00/0.05/0.10/0.20)` vs `M1`), add raw & Holm-adjusted p-values for all remaining Table 2 (`20` contrasts) and Table 4 (`15` contrasts) cells (in table/caption/appendix), and print exact `p = 2, 4` null CIs (`[-0.372, +0.016]` and `[-0.401, +0.011]`) in `[P085]`.
3. **Close Remaining `should_fix` Residuals (`REV-R1`, `REV-R9`, `REV-R10`) & Post-Letter Polish**:
   - **`REV-R1` (`[P007]`, `[P030]`, `[P038]`–`[P040]`, `[P099]`)**: Label seed-0 single-split `M3(0.10)` explicitly as `pre-specified primary` across Abstract, Fig. 1, §3.1, and Conclusion, and include `E_max = 4.888` in `[P007]`.
   - **`REV-R9` (`[P054]`, `[P058]`)**: Correct `[P054]` and the response letter to state accurately that `src/ergo/v4tools.py:70-82` checks operator eligibility across both train and held-out partitions per fold while re-learning precedence DAGs strictly on training trials (or rerun cross-fit with train-only eligibility if desired).
   - **`REV-R10` (`[P054]`)**: Document the exact 3D keypoint-vector trigonometric formulas from `src/ergo/angles.py`, summarize/tabulate Lookup Tables A/B/C, and clarify that neck and trunk scores add separate `+1` penalties for twist and lateral bend (up to `+2` in `rula.py:61,69`).
   - **Polish**: Align `[P007]` validation phrasing (`REV-R11`), `[P063]` `23.21 s`, `[P012]` `T_k`, and `STAGE4_RESPONSE_TO_REVIEWERS.md` `R1..R14` / `S1..S5` numbering.

---

## Checker CLI Verification Output & Artifact Hashes

**Command Executed (from workspace root)**:
```powershell
python "C:\Users\USER\.gemini\config\plugins\academic-research-skills\scripts\check_re_review_synthesis.py" ^
  --manifest paper/pipeline_audit/replay/RE_REVIEW_INPUT_MANIFEST.json ^
  --precommitment paper/pipeline_audit/replay/RE_REVIEW_PHASE1_PRECOMMITMENT.json ^
  --verdict-record paper/pipeline_audit/replay/RE_REVIEW_PHASE2A_VERDICTS.json ^
  --traceability paper/pipeline_audit/replay/RE_REVIEW_PHASE2B_TRACEABILITY.json ^
  --roadmap paper/pipeline_audit/replay/replay_roadmap.json ^
  --author-adjudication paper/pipeline_audit/replay/replay_author_adjudication.json ^
  --revision-evidence-bundle paper/pipeline_audit/replay/REVISION_EVIDENCE_BUNDLE_S4.json ^
  --revision-evidence-root paper/pipeline_audit/replay ^
  --letter paper/pipeline_audit/STAGE3_EDITORIAL_DECISION.md ^
  --apply-report paper/pipeline_audit/replay/apply_report_r1.json
```

**Exit Code**: `0`

**Standard Error (`stderr`)**:
```text
ADVISORY: regression NEW-1 names nearest_roadmap_item REV-R14 — review for roadmap-item overlap (§8)
ADVISORY: regression NEW-2 names nearest_roadmap_item REV-R3 — review for roadmap-item overlap (§8)
ADVISORY: regression NEW-3 names nearest_roadmap_item REV-R2 — review for roadmap-item overlap (§8)
ADVISORY: regression NEW-4 names nearest_roadmap_item REV-R2 — review for roadmap-item overlap (§8)
```

**Standard Output (`stdout`)**:
```text
re-review synthesis ok: round 'ieom2026-pipe-001-rr1', revision 1, decision_state 'Major Revision', apply_chain_witness 'pass'
```

**SHA-256 Digest Ledger**:
- `RE_REVIEW_INPUT_MANIFEST.json`: raw `cc2f59c8e667acffe61ba3a049bfd1c00fb5c563e70e5ac588a1cf3852a1200a` / JCS `9e13a2042b8a396c84a13bec5e198d25cbfd4f95d475e83fe43639cc7c67f1ed`
- `RE_REVIEW_PHASE1_PRECOMMITMENT.json`: raw `7e07713776e6b8ae0e7b7072976f4c3de58e4d53c201f6d3615247447861f90d` / JCS `7c815bad49e84ff1bdbea2e899ce87c60a32aec97121b592af507404b3bab497`
- `RE_REVIEW_PHASE2A_VERDICTS.json`: raw `0f5c00549ef5242aacb81774cacfed98fe8ef08439bb302701bf4488940c0ab7` / JCS `d35be3a253aa435e75e95de4eba78a977e09377b732ace876f80ec19e67c5ff5`
- `RE_REVIEW_PHASE2B_TRACEABILITY.json`: raw `e6a63c320b2474d7d6e15055905dc14a7d5c1cdf58ef764e17c7b2aacf5644b3` / JCS `4a5b08d0c46978c4b6549c579bb7a3e130dd8ae2c546226d31f5a64f38bd8ad6`
- `replay_roadmap.json`: raw `7be9383e987804770b179922e3569e2684a2f4496293136439990ccb7614f4ea`
- `replay_author_adjudication.json`: raw `51d348065b090bc5c3395e8bca53e0290ec22987c2cfa0b0006073e6ece7e305`
- `REVISION_EVIDENCE_BUNDLE_S4.json`: raw `896ba3cc5d82672ccb1aef81697ab082592d8773a9eadf4c6208dc386da80d5b`
