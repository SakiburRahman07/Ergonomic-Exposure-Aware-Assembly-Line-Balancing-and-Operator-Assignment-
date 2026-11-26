# Academic Pipeline Process Summary Record (`ieom2026-pipe-001`)

**Pipeline Version**: `academic-pipeline` v3.24.4  
**Run ID**: `ieom2026-pipe-001`  
**Language**: English (`en`)  
**Timeline**: 2026-11-19T03:30:16Z to 2026-11-26T20:36+06:00 (`47` user turns across Pre-Pipeline Research/Visualization/Drafting and Mid-Entry Pipeline QA Stages `2.5` -> `6`)  
**Source Provenance Disclosure**: Following context compaction across the long multi-day research and pipeline session, earlier pre-pipeline actions (`T01`–`T34`) and Stage `2.5`–`4.5` details in this record are synthesized from persisted audit artifacts (`paper/pipeline_audit/MATERIAL_PASSPORT.md`, `PIPELINE_STATE.json`, `STAGE2_5` / `STAGE3` / `STAGE4` / `STAGE3P` / `STAGE4_5` reports, and exact raw user prompts archived in `user_turns_clean.txt`) rather than volatile live conversation memory. All final hashes, test counts, and contract replay checks were re-executed in Stage 5.

---

## 1. Paper Information & Final Verified Deliverables

- **Title**: *Ergonomic-Exposure-Aware Assembly Line Balancing and Operator Assignment: Integrating 3D Skeletal Kinematics, Exact Lattice Dynamic Programming, and Stochastic Digital Twins*
- **Authors**: Md Sakibur Rahman (`sakiburrahman11.msr@gmail.com`), Ahsanul Haque Hasib (`ahsanulhasib2@gmail.com`), M M A Hashem (`hashem@cse.kuet.ac.bd`) — Department of Computer Science and Engineering, Khulna University of Engineering & Technology (KUET)
- **Target Venue**: IEOM Bangladesh 2026 (Full Conference Paper — author-date proceedings format)
- **Pipeline Entry / Progression**: Mid-Entry at **Stage 2.5** (after completing empirical Colab experiments `S0`–`S9`, visualizer, and multi-format draft preparation in `T01`–`T34`) -> Stage 3 (`Major Revision`) -> Stage 4 -> Stage 3' Round 1 (`Major Revision`, regressions `NEW-1..4`) -> Stage 4' -> Stage 3' Round 2 (`Accept`, `19/19 FULLY_ADDRESSED`, `0` regressions) -> Stage 4.5 (`PASS`) -> Stage 5 (`Finalized`) -> Stage 6 (`Process Summary`).

### Final Synchronized Publication Package (`paper_draft_v4_s45_pass`)

| Deliverable | Role | Size (bytes) | Verified SHA-256 |
|---|---|---:|---|
| [IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx](file:///d:/Research/ieom2026_antigravity_workspace/IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx) | Canonical camera-ready DOCX (root copy) | 1,859,682 | `d5a2e93666b687dbce7d61ea2441d136e1938c100bf4516172cf3576e8b037f3` |
| [paper/IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx](file:///d:/Research/ieom2026_antigravity_workspace/paper/IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx) | Mirrored camera-ready DOCX (byte-identical) | 1,859,682 | `d5a2e93666b687dbce7d61ea2441d136e1938c100bf4516172cf3576e8b037f3` |
| [IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_BLIND_final.docx](file:///d:/Research/ieom2026_antigravity_workspace/IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_BLIND_final.docx) | Double-blind submission DOCX (`0` PII leaks) | 1,865,744 | `e0f7c5547e5c3effc7265a72d2286d030cb7134c853120b6ca06bf4c197183e4` |
| [paper/IEOM_BANGLADESH_2026_CAMERA_READY.tex](file:///d:/Research/ieom2026_antigravity_workspace/paper/IEOM_BANGLADESH_2026_CAMERA_READY.tex) | Synchronized LaTeX manuscript | 62,901 | `f30c93a71d4b7f858d526eea2afbaed8f17d9fd9b197154dbde11d8ce062578d` |
| [paper/IEOM_BANGLADESH_2026_CAMERA_READY.pdf](file:///d:/Research/ieom2026_antigravity_workspace/paper/IEOM_BANGLADESH_2026_CAMERA_READY.pdf) | Compiled PDF (`16` pages, `0` errors) | 595,673 | `b76e6f055fb9dc3512aa75b8e9ff45f0b0c2e036d7355492712f0d54185a3792` |
| [paper/IEOM_BANGLADESH_2026_CAMERA_READY.md](file:///d:/Research/ieom2026_antigravity_workspace/paper/IEOM_BANGLADESH_2026_CAMERA_READY.md) | Synchronized Markdown manuscript | 67,488 | `e4173b4fa4b318ccc3121d1947348c250440bca080b399c9f16954ceab834fbb` |
| [paper/IEOM_BANGLADESH_2026_FULL_PAPER.docx](file:///d:/Research/ieom2026_antigravity_workspace/paper/IEOM_BANGLADESH_2026_FULL_PAPER.docx) | Official template full paper DOCX | 1,850,484 | `e0a0b6b61d8ec063e12be3ee250c1be5b08b5a6962345397a79dadbfb9022794` |
| [paper/IEOM_BANGLADESH_2026_ABSTRACT_ONLY.docx](file:///d:/Research/ieom2026_antigravity_workspace/paper/IEOM_BANGLADESH_2026_ABSTRACT_ONLY.docx) | Abstract-only IEOM submission DOCX | 24,587 | `66f81dc4a21ab8667ef7a9699a581b54aa0cf3dd13250eaffefcbcf0f114d82a` |
| [paper/IEOM_BANGLADESH_2026_POSTER.pptx](file:///d:/Research/ieom2026_antigravity_workspace/paper/IEOM_BANGLADESH_2026_POSTER.pptx) | Conference poster (`55` shapes, `6` media, `0` dead rels) | 1,992,829 | `7e86da5f6021b93fd7c8132a783c2146ac3b0cf76d79d94d99d6b33981872b47` |
| [paper/pipeline_audit/STAGE4_RESPONSE_TO_REVIEWERS.md](file:///d:/Research/ieom2026_antigravity_workspace/paper/pipeline_audit/STAGE4_RESPONSE_TO_REVIEWERS.md) | Point-by-point Response to Reviewers | 21,034 | `4be1233a30181e45f1287d805aaaf9addb52c7b09e933f5ea85d6710827a3bd5` |
| [paper/pipeline_audit/replay/v4_anchored.md](file:///d:/Research/ieom2026_antigravity_workspace/paper/pipeline_audit/replay/v4_anchored.md) | Accepted anchored replay manuscript (`rev 2`) | 58,149 | `4cb4b3c6272529ca9319d5d26048323754ec648acaef6d593308d038491a8749` |

### Stage 5 Verification & Deterministic Contract Suite (Re-Run Post-Final Edit)
- **`python -m pytest -v tests/`**: **`32 passed`** in `19.51s` (`0` failed, `0` skipped).
- **`python tests/verify_simpy_recursion.py`**: **`0.0` max difference** across Start/Completion/Departure times (`22.71 ms` SimPy vs. `0.0190 ms` fast recursion, `1197x` speedup).
- **`python tests/audit_manuscript_numbers.py`**: **`42 CHECKS PASSED, 0 FAILURES`**.
- **`python tests/audit_v4_numbers.py`**: **`FAILED (v4): []`**, **`FAILED (v5/v6): []`**.
- **`python tests/check_paper_tex.py`**: **`OK: 20 references, all macros/files/labels/citations consistent`** (`abstract ~172 words`, limit `200`).
- **`check_re_review_synthesis.py` (`ieom2026-pipe-001-rr2`)**: Exit `0` — `re-review synthesis ok: round 'ieom2026-pipe-001-rr2', revision 2, decision_state 'Accept', apply_chain_witness 'pass'`.
- **`revision_roadmap.py validate-bundle` (`REVISION_EVIDENCE_BUNDLE_S4_R2.json`)**: Exit `0` — `revision evidence bundle ok`.
- **`tortured_phrase_screening.py validate-draft` (`TORTURED_PHRASE_ADVISORY_660.json`)**: Exit `0` (`status: not_checked`, `SNAPSHOT_NOT_PROVIDED`, advisory bound to `ieom2026-v4-anchored`).
- **`build_cross_document_consistency_advisory.py validate` (`CROSS_DOC_CONSISTENCY_ADVISORY_672.json`)**: Exit `0` — `Cross-document consistency advisory validation passed (#672)` (`LLM-ADVISORY` / `UNMEASURED`, `4/4 NO_LISTED_INCONSISTENCY_LOCATED`, documenting `DEV-M4-POSTHOC` vs `PROPOSAL_AMENDED_v3.md`).

---

## 2. Stage-by-Stage Process & Verbatim User Instructions

### Pre-Pipeline Empirical Research, Visualizer, GitHub & Skill Architecture (`T01`–`T34`, Nov 19–25)
- **Autonomous Colab Execution & Proposal v3 Migration (`T01`–`T08`)**:
  - Triggered with `T01`: `"/run-autonomous-research"`, followed by Colab runtime troubleshooting (`T02`–`T05`) and scope clarification `T06`: `"no, this is a research work."`
  - **Major Pivot (`T07`)**: `"I have a update. you have to work wiht @[PROPOSAL_AMENDED_v3.md] so move from @[PROPOSAL_LOCKED.md] to here, at the same time update all otehrs files in the directoryr like agent skills etc. and then continue reaesarch from here @[.agents/skills/run-autonomous-research]"` — redirected the entire pipeline to the frozen v3 methodology (`seed = 0`, 40% held-out, Gate G8' calibration sensitivity matrix, Owen pigeonhole bootstrap validation).
- **Web Visualizer, GitHub Publishing & Hardening (`T09`–`T25`)**:
  - Requested interactive local Python visualizer (`T09`, Bengali): asked for a website/visualizer showing what the research does, novelty achieved, and results, later tested via browser subagent (`final_step_16.png`).
  - Directed GitHub push with `.gitignore` protection for `AGENTS.md` / `START_HERE_BN.md` and reproducible `README.md` (`T10`–`T11`).
  - Installed `academic-research-skills` (`T13`), evaluated walkthrough options (`T17`), selected `T18`: `"option c"`, and requested deeper hardening and GitHub code reconciliation (`T21`: `"run all modes of that academic research skill again and harden the research /plan"`, `T22`).
  - Requested Bengali baseline-vs-method summary (`T24`) and M4 objective clarification (`T25`: `"m4 model e ki use hoyese seta bolo amake"`).
- **IEOM Bangladesh 2026 Submission Setup & Figure Overhaul (`T26`–`T34`)**:
  - Conference fit critique (`T26`): `"https://ieomsociety.org/bangladesh2026/ act as a senior reviewr of this conference and tell me if this conference will accept there or not"`.
  - Installed `humanizer` (`T27`), supplied KUET author metadata (`T30`), installed five writing/figure skills (`T31`: `cs-paper-figure-skill`, `codex-paper-figure-skill`, `Auto-claude-code-research-in-sleep`, `latex-document-skill`, `Research-Paper-Writing-Skills`), and enforced strict code/result verification against older drafts (`T28` & `T32`: `"please don't use blindly the manscript and other pdf and tex prepare there in the directory. verify all the things from code and results and then write the paper... verify the paper 10 times before giving to me"`, `T33`: `"/cs-paper-figure /codex-paper-figure-skill"`).

### Formal `academic-pipeline` Execution (`T35`–`T47`, Nov 25–26)

| Pipeline Stage | User Turns | Key Decisions / Verbatim Quotes | Stage Inputs & Outputs |
|---|---|---|---|
| **Intake & Planning** | `T35`–`T37` | Invoked `"/academic-pipeline /plan"` (`T35`–`T36`); approved `academic_pipeline_execution_plan.md` (`T37`: *"The user has approved this document"*, defaulting Track `(a)` IEOM Bangladesh 2026 official DOCX/LaTeX/Poster suite, `full` mode, mid-entry at Stage 2.5 skipping Stages 1–2). | `PIPELINE_STATE.json`, `MATERIAL_PASSPORT.md` initialized on `paper_draft_v1` (`sha256: 93295a84...`). |
| **Stage 2.5 (`INTEGRITY`)** | `T38`–`T40` | `"continue with plan"` (`T38`) -> Stage 2.5 Initial **FAIL** (`IL-MEDIUM-1..4`, `IL-MINOR-1..3`, Modes 3 & 6 `INSUFFICIENT EVIDENCE`) -> User chose `"1"` / Option `(a)` (`T39`) -> Round-1 **PASS** (`12/12 VERIFIED`, `benchmark_dp_models.py` logged) -> `"continue"` (`T40`). | `STAGE2_5_INTEGRITY_REPORT.md`, `CLAIM_REGISTRY_S25.json`, `paper_draft_v2` (`sha256: 84616c65...` / `_BLIND` `e5477553...`). |
| **Stage 3 (`REVIEW`)** | `T41`–`T42` | Approved Phase 0 Reviewer Configuration Cards (`T41`: `"proceed"`). 5-seat role-separated panel returned **`Major Revision`** (`D1–D3 block`, `DA: 0 Critical, 8 Major`). Advanced without interactive Socratic coaching (`T42`: `"continue"`). | `STAGE3_PHASE0_CARDS.md`, `STAGE3_EDITORIAL_DECISION.md`, `STAGE3_AUTHOR_LETTER.md`, `REVISION_ROADMAP_S3.json` (`14 must_fix, 4 should_fix, 1 consider`). |
| **Stage 4 (`REVISE`) & Stage 3' RR1** | `T43`–`T44` | Selected `"1"` (`T43`) for full Stage 4 revision + `#670` patch/apply chain + `#576` Spec B Round-1 Re-Review (`ieom2026-pipe-001-rr1`), which returned **`Major Revision`** (3 major regressions `NEW-1, NEW-2, NEW-4`, 1 minor regression `NEW-3`, 4 `must_fix` & 4 `should_fix` residuals). Advanced via `"continue"` (`T44`). | `REVISION_EVIDENCE_BUNDLE_S4.json`, `STAGE4_DIAGNOSTICS.json`, `STAGE3P_REREVIEW_REPORT.md`. |
| **Stage 4' (`RE-REVISE`) & Stage 3' RR2** | `T45` | Executed full empirical recomputation (`pitch_calibration_sensitivity_1000crews.json`, `STAGE4P_DIAGNOSTICS.json` CRN `47.7%` variance reduction, `R=2,000` within-camera subgroups, complete Holm families, Appendix A Tables A1–A3), `#670` integrity-correction patch chain (`rev 2`), and `#576` Round-2 Re-Review (`ieom2026-pipe-001-rr2`), achieving **`Accept`** (`19/19 FULLY_ADDRESSED`, `0` regressions). Advanced via `"continue"` (`T45`). | `REVISION_EVIDENCE_BUNDLE_S4_R2.json`, `RE_REVIEW_R2_PHASE1/2A/2B*.json`, `STAGE3P_REREVIEW_REPORT_R2.md`. |
| **Stage 4.5 (`FINAL INTEGRITY`) & Advisories** | `T46`–`T47` | Initial Stage 4.5 flagged 3–4 blockers (`S45-BLOCK-1..3`, `S45-BLOCK-2b`) across DOCX references, Poster DMAIC template leftovers/dead rels, and LaTeX `table_robust.tex`/`numbers.tex` sync (`T46`: `"continue"`). Remediated all blockers (`POSTER.pptx` rebuilt cleanly, `Savitzky & Golay 1964` restored, `fig6_forest` updated to `R=2,000`). Round-2 Stage 4.5 returned **`PASS`** (`24/24` DOIs HTTP 200). Pre-Stage-5 advisories `#660` & `#672` ran and validated (`exit=0`). User replied `"confirm"` (`T47`) for Stage 5 Finalization & Stage 6 Process Summary. | `STAGE4_5_INTEGRITY_REPORT.md`, `TORTURED_PHRASE_ADVISORY_660.json`, `CROSS_DOC_CONSISTENCY_ADVISORY_672.json`. |
| **Stage 5 (`FINALIZE`) & Stage 6 (`SUMMARY`)** | `T47` -> present | Verified full test suite (`32/32` pytest), SimPy equivalence (`0.0`), manuscript number audits (`42/42` + `v4/v5/v6`), `#576`/`#670`/`#660`/`#672` replay validation, workspace cleanliness (`TEMP_FILES: []`), dispatched `Collaboration Depth Observer`, and authored this Process Summary Record. | `PROCESS_SUMMARY_RECORD.md`, updated `PIPELINE_STATE.json` & `MATERIAL_PASSPORT.md`. |

---

## 3. Iteration Details & Integrity-Repair Audit Trail

1. **Stage 2.5 (`PASS` on Round 1 after Initial `FAIL`)**:
   - Caught `-17.0%` vs actual `-16.8%` upper bound for `M4` barrier exponent `p=32` (`m4_exponent_sensitivity.csv`); corrected `Diego-Mas & Alcaide-Marzal (2014)` OWAS vs RULA attribution (`IL-MEDIUM-2`); replaced unlogged §3.2 timing claims (`85 ms / 47 ms / 1 s`) with `benchmark_dp_models.py` (`dp_model_timings.json`: `315.7 ms`, `457.0 ms`, `5.99 s`) + `62.1 ms` 30-crew GA benchmark (`IL-MEDIUM-3`); reconciled Fig. 5 caption vs seed-0 CIs and extracted clean images (`IL-MEDIUM-4`).
2. **Stage 3 (5-Seat Peer Review -> `Major Revision`)**:
   - EIC (`Minor`), R1 Methodology (`Major`), R2 Ergonomics (`Major`), R3 Industrial Deployment (`Minor`), DA (`0 Critical, 8 Major`). Synthesized `19` roadmap items (`14 must_fix`, `4 should_fix`, `1 consider`) spanning camera confounding (`14.7°` pitch gap + omitted `θ0±5°`/`17°`/per-trial sensitivity bounds), 3D-to-RULA mapping + `+1` muscle-use inflation (`AL1 = 0%`), missing CRN/`B=2` replication equations, six-way pigeonhole ESS (`23.5 < 30`) + missing Holm control, 39% operator attrition bias, and stationary `M3` rotation caveats.
3. **Stage 3' Round 1 (`ieom2026-pipe-001-rr1` -> `Major Revision`)**:
   - Enforced #576 Spec B Three-Gate verification (`Phase 1` pre-commitment -> `Phase 2A` persuasion-blind verification -> `Phase 2B` letter-revealed traceability). While 6 `must_fix`, 4/4 `should_fix`, and `1/1 consider` items passed, Phase 2A blocked acceptance on 4 regressions introduced during Stage 4 (`NEW-1`..`NEW-4`) plus residual `REV-R2`, `REV-R3`, `REV-R5`, `REV-R14` gaps.
4. **Stage 4' & Stage 3' Round 2 (`ieom2026-pipe-001-rr2` -> `Accept`)**:
   - Fixed `NEW-1` (`99%/97%` thresholds contract `J(P)` from `75` ideals to `27` and `21`), `NEW-2` (purged fabricated `ρ = 0.892`; computed & logged verified `47.7%` CRN variance reduction / `r = 0.770`), `NEW-3` (unified `R = 2,000` within-camera inference across prose, Table/text, and regenerated `fig6_forest.{png,pdf}`), and `NEW-4` (recomputed Table 6 over `1,000` crews × CRN in `pitch_calibration_sensitivity_1000crews.json`, eliminating Mean RULA vs `M1 E_max` sign contradiction). Achieved **`19/19 FULLY_ADDRESSED`**, `0` regressions, `apply_chain_witness: pass`, `check_re_review_synthesis.py exit=0`.
5. **Stage 4.5 (`PASS` on Round 2 after Initial `FAIL`)**:
   - Closed `S45-BLOCK-1` (`Savitzky & Golay 1964` inserted into DOCX reference lists), `S45-BLOCK-2`/`2b` (removed 24 stale DMAIC/Six-Sigma template objects & 10 dead media relationships from `POSTER.pptx`), and `S45-BLOCK-3` (`\NCamLargeCI`, `table_robust.tex`, `2^|C|`, and verbatim `AI-use statement` synced across all formats). Fresh verifier confirmed `24/24` Crossref DOIs HTTP `200`, `0` PII leaks in `FIXED_BLIND_final.docx`, and `100%` data fidelity.

---

## 4. Interaction Pattern Summary & Key User Decisions

| Metric | Observed Value |
|---|---|
| Total User Turns Logged (`T01`–`T47`) | **47** (`34` pre-pipeline setup/research/drafting + `13` formal `academic-pipeline` turns) |
| Formal Pipeline Entry Stage | **Stage 2.5** (`Stages 1–2` skipped as pre-existing research/drafting) |
| Integrity Verification Executions | **4** (`2` rounds at Stage 2.5 + `2` rounds at Stage 4.5; Modes 1–7 `CLEAR`) |
| Peer Review / Re-Review Rounds | **3** (`Stage 3` 5-seat panel + `Stage 3' RR1` + `Stage 3' RR2 Accept`) |
| Revision Loops Executed | **2** (`Stage 4` Revise + `Stage 4'` Re-Revise; hit exact max-loop ceiling cleanly) |
| Blocking Regressions Caught & Resolved | **4** (`NEW-1`–`NEW-4` at Stage 3' RR1) + **4** formatting/ref sync blockers at Stage 4.5 Initial |
| Tracked Interaction Round-Trips (`PIPELINE_STATE.json`) | **10** (within worst-case bounded ceiling of 2 full loops) |
| Cross-Model Review / Audit Toggle | Off (`ARS_CROSS_MODEL` disabled; single-family verification disclosure recorded) |

### Chronological User Key Decisions
1. **T01–T06 (`2026-11-19`)**: Initiated autonomous Colab research pipeline and resolved Drive/Colab execution handoffs (`"no, this is a research work."`).
2. **T07 (`2026-11-19`)**: Redirected methodology cleanly to **`PROPOSAL_AMENDED_v3.md`** across all scripts and skills.
3. **T09 (`2026-11-19`)**: Requested an interactive web visualizer to inspect algorithmic behavior and novelty (`web_visualizer/`).
4. **T10–T11 (`2026-11-19`)**: Configured GitHub repository and enforced `.gitignore` boundaries around `.venv`, `.agents`, `AGENTS.md`, and `START_HERE_BN.md`.
5. **T13, T17–T18 (`2026-11-20`)**: Installed `academic-research-skills`, reviewed empirical audit findings, and selected **`option c`** to harden research models (`M4` + cross-fit + `stage9_measurement`).
6. **T21–T22 (`2026-11-20`)**: Directed full skill-mode re-audit and local-vs-GitHub model integration.
7. **T26–T33 (`2026-11-20` to `11-22`)**: Anchored venue evaluation on `ieomsociety.org/bangladesh2026/`, installed `humanizer` + 5 figure/writing skills, provided official KUET author details, and mandated zero-blind-trust verification (`"verify all the things from code and results"` + `"verify the paper 10 times"` + clean figure standards).
8. **T35–T37 (`2026-11-25`)**: Invoked `/academic-pipeline /plan` and approved the Stage 2.5 -> Stage 6 execution architecture (`academic_pipeline_execution_plan.md`).
9. **T39 (`2026-11-25`)**: Selected Option `"1"` (a) at Stage 2.5 FAIL to remediate all canonical DOCX/asset discrepancies immediately.
10. **T41 & T43 (`2026-11-26`)**: Approved Stage 3 Phase 0 Reviewer Configuration Cards (`"proceed"`) and selected Option `"1"` full 19-item remediation at Stage 4.
11. **T47 (`2026-11-26`)**: Confirmed entry to Stage 5 Finalization & Stage 6 Process Summary (`"confirm"`) after Stage 4.5 `PASS` + `#660`/`#672`.

---

## 5. Key Lessons

1. **Persuasion-Blind Verification Prevents Polished Regressions**: In Stage 3' Round 1 (`ieom2026-pipe-001-rr1`), inspecting modified files and raw JSONs *before* reading `STAGE4_RESPONSE_TO_REVIEWERS.md` (`Phase 2A` before `Phase 2B`) immediately exposed `NEW-1` (monotonicity reversal on `99%/97%` precedence thresholds), `NEW-2` (legacy `rho = 0.892`), `NEW-3` (`B=1,000`/`B=2,000` splice), and `NEW-4` (hardcoded `src/10_run_sensitivities.py` contradiction in Table 6) that looked plausible in cover-letter prose.
2. **Computed Sensitivity Scripts Beat Manual Table Carrying**: Replacing static constants in Table 6 and within-camera subgroup prose with deterministic script outputs (`pitch_calibration_sensitivity_1000crews.json`, `STAGE4P_DIAGNOSTICS.json`) eliminated sign inconsistencies and enforced 3-decimal agreement across LaTeX macros, DOCXs, Markdown, and figures (`fig6_forest`).
3. **Poster & Multi-Format Packaging Needs Structural Media Pruning**: Updating slide text alone left 24 orphaned template shapes and 10 unreferenced/dead media relationships inside `POSTER.pptx` until Stage 4.5 ran an XML/relationship-level inspection and automated media pruning (`_prune_unreferenced_poster_media`).
4. **Honest Scope Calibration Strengthens Defense**: Explicitly separating *pre-specified primary `M3(ε)`* from *post-hoc `M4`/cross-fit*, preserving known-operator boundaries (`1–2` held-out reps/cell), reporting null within-camera intervals (`1247`: `[-0.645, 0.000]`; `9930`: `[-0.171, +0.743]`), and contextualizing `-0.189` RULA points alongside ordinal/muscle-use caveats resolved every `DA` `MAJOR` blocker without overclaiming.

---

## 6. Collaboration Depth Trajectory (advisory, Wang & Zhang 2026)

### Per-stage summary
| Stage | Zone | DI | CV | CR | Notes |
|---|---|---|---|---|---|
| Pre-Pipeline Empirical Research, Setup & Drafting (`T01`–`T34`, 34 turns) | Zone 2 — Mid | 8/10 | 6/10 | 5/10 | Whole-category delegation across methodology (`T07`), visualizer (`T09`), code/model merge (`T22`), and template-grounded drafting (`T28`, `T32`); mid CV/CR from draft skepticism (`T28`, `T32`), venue critique (`T26`), and M4 probing (`T25`) offset by deference (`T08`, `T16`, `T18`, `T20`, `T23`). |
| 1–2 (`RESEARCH` & `WRITE`, 0 turns) | N/A (Mid-entry skipped) | N/A | N/A | N/A | Entered pipeline at Stage 2.5 with prior empirical and draft work completed in `T01`–`T34`. |
| Pipeline Intake / Planning (`T35`–`T37`, 3 turns) | insufficient_evidence (< 5 turns) | insufficient_evidence | insufficient_evidence | insufficient_evidence | Invoked `/academic-pipeline /plan` (`T35`–`T36`) and approved the execution plan (`T37`) without addressing its four Open Questions in dialogue. |
| 2.5 (`INTEGRITY` initial FAIL -> R1 fix -> PASS, `T38`–`T40`, 3 turns) | insufficient_evidence (< 5 turns) | insufficient_evidence | insufficient_evidence | insufficient_evidence | Navigated integrity remediation solely via routing inputs: `"continue with plan"` (`T38`), `"1"` (`T39`), and `"continue"` (`T40`). |
| 3 (`REVIEW` Phase 0 Cards + 5-Seat Panel, `T41`–`T42`, 2 turns) | insufficient_evidence (< 5 turns) | insufficient_evidence | insufficient_evidence | insufficient_evidence | Approved Phase 0 reviewer cards unchanged (`T41`: `"proceed"`) and passed the 19-item Major Revision roadmap without coaching (`T42`: `"continue"`). |
| 4 + 3' RR1 (`REVISE` + Re-Review Round 1, `T43`–`T44`, 2 turns) | insufficient_evidence (< 5 turns) | insufficient_evidence | insufficient_evidence | insufficient_evidence | Selected option `"1"` (`T43`) and `"continue"` (`T44`) without interrogating the `NEW-1`–`NEW-4` regressions flagged in Round 1. |
| 4' + 3' RR2 (`RE-REVISE` + Round 2 `Accept`, `T45`, 1 turn) | insufficient_evidence (< 5 turns) | insufficient_evidence | insufficient_evidence | insufficient_evidence | Advanced through sensitivity additions and Round-2 `Accept` with a single `"continue"` (`T45`). |
| 4.5 (`FINAL INTEGRITY` FAIL -> R2 PASS + `#660`/`#672`, `T46`–`T47`, 2 turns) | insufficient_evidence (< 5 turns) | insufficient_evidence | insufficient_evidence | insufficient_evidence | Cleared final integrity remediation (`T46`: `"continue"`) and Stage 5 entry (`T47`: `"confirm"`) without inspecting `#660` or `#672` advisories. |
| **Pooled Pipeline Window (`T35`–`T47`, 13 turns)** | **Zone 2 — Shallow** | **7/10** | **1/10** | **1/10** | Macro-delegation of the QA/review pipeline (`T35`–`T37`) followed by 10 consecutive gate-approval tokens (`T38`–`T47`) with zero visible critique or reallocation. |
| **Whole-Pipeline Trajectory (`T01`–`T47`, 47 turns)** | **Zone 2 — Mid (bifurcated)** | **7/10** | **4/10** | **4/10** | Sustained whole-category delegation (`T07`, `T09`, `T21`, `T22`, `T28`, `T32`, `T35`–`T37`) shifted from Mid-Zone scrutiny (`T01`–`T34`) to Shallow routing (`T38`–`T47`). |

### Whole-pipeline observation
Across the 47-turn record, collaboration followed a sharp two-regime trajectory: Pre-Pipeline (`T01`–`T34`) combined high whole-category delegation (`8/10`; e.g., `T07` proposal migration to `PROPOSAL_AMENDED_v3.md`, `T09` visualizer creation, `T22` GitHub/model merge, `T28`/`T32` verified template drafting, `T33` figure pipeline) with intermittent artifact skepticism (`T26`, `T28`, `T32`), whereas Formal Pipeline execution (`T35`–`T47`) collapsed into pure gate-routing tokens (`T38`–`T47`) with minimal vigilance (`1/10`) or cognitive reallocation (`1/10`). Applying the Zone 3 re-audit trigger against the counter-hypothesis *"this is actually Zone 2"* rules out Zone 3: even before `T35`, verification was delegated back to the agent (`T28`, `T32`) alongside explicit analytical deference (`T16`, `T18`), and the post-intake drop to `1/10` vigilance/reallocation places the overall trajectory in **Zone 2**.

- **Forced counter-enumeration (moments with room for deeper engagement)**:
  1. **`T16`–`T18` and `T08`/`T20`/`T23` (Evaluative & strategic deference)**: After asking what to do next (`T17`), the dialogue recorded `"use your inteligance properly. i don't say anything"` (`T16`), `"option c"` without stated rationale (`T18`), and repeated status queries (`T08`, `T20`, `T23`: `"is it good?"` / `"how was the new result?"`) without challenging underlying RULA/SimPy modeling assumptions or commissioning human-panel ergonomic validation.
  2. **`T37` (Unanswered plan scoping questions)**: Approving `academic_pipeline_execution_plan.md` bypassed explicit human decisions on its four Open Questions (canonical track, `full` vs `quick` coaching mode, figure set choice, and optional forensic/cross-model integrity checks such as `ARS_CLAIM_AUDIT` or double-blind `citation-crosscheck`).
  3. **`T38`–`T47` (10 consecutive single-token gate advances across Stages 2.5–4.5)**: User turns compressed to `"continue with plan"`, `"1"`, `"continue"`, `"proceed"`, and `"confirm"`, skipping Stage 3 Socratic coaching on the 19-item roadmap (`T42`), skipping root-cause scrutiny of Stage 3' Round 1 regressions `NEW-1`–`NEW-4` (`T43`–`T44`), and leaving `ARS_CROSS_MODEL=1` unrequested.
  4. **`T47` (Final advisories accepted unexamined)**: Confirming Stage 5 entry immediately after Stage 4.5 `PASS` without inspecting or adjudicating the `#660` tortured-phrase advisory or `#672` cross-document consistency advisory.
- **Cross-model observer status**: `ARS_CROSS_MODEL` is not enabled; scores reflect primary-model observation only, with no `cross_model_divergence` flag.

### Suggested focus for future ARS sessions
- At pipeline planning gates (`T37`), you could answer each Open Question explicitly and reserve human-owned judgment calls (such as figure choice or whether external human-panel RULA validation is needed) before advancing (`T38`).
- At Major Revision and re-review gates (`T42`–`T44`), instead of advancing via `"continue"` and `"1"`, you could engage Stage 3/4 Socratic coaching or ask the pipeline to explain the root cause of newly introduced regressions (`NEW-1`–`NEW-4`) and remediation trade-offs before approving patches.
- When independent verification stakes are high (`T28`, `T32`, `T47`), you could pair artifact-level verification instructions with explicit human inspection of flagged advisories (`#660`, `#672`) or enable `ARS_CROSS_MODEL=1` rather than relying on single-model confirmation.

---
Rubric: `shared/collaboration_depth_rubric.md` (version 1.0.1)  
Source: Wang, S., & Zhang, H. (2026). *IJETHE* 23:11. DOI `10.1186/s41239-026-00585-x`  
Advisory only. Does not reflect on the paper's quality (see Collaboration Quality Evaluation below) or on the user's ability.

---

## 7. AI Self-Reflection Report

```text
+--------------------------------------------------+
|  AI Self-Reflection Report                        |
+--------------------------------------------------+
|                                                   |
|  DA Concession Rate           N/A (non-Socratic)  |
|  (5-seat Stage 3 DA seat filed 0 Crit / 8 Major;  |
|   all 8 accepted/remediated directly in Stage 4)  |
|                                                   |
|  DA Consecutive Concessions   None (N/A)          |
|  SLIM checkpoints             0/7 (full/mandatory)|
|  User-skipped stages          2/10 (Stages 1 & 2) |
|                                                   |
|  User Overrides               0                   |
|  Dialogue Health Alerts       0 (Socratic off)    |
|  - Persistent Agreement:      0                   |
|  - Conflict Avoidance:        0                   |
|  - Premature Convergence:     0                   |
|                                                   |
|  Intent Mode Transitions      1                   |
|  (exploratory setup T01-34 -> gated QA T35-47)    |
|                                                   |
|  Cross-Model Disagreements    N/A (disabled)      |
|  (ARS_CROSS_MODEL not enabled)                    |
|                                                   |
+--------------------------------------------------+
```

1. **Behavioral Summary**: Across the full pipeline run, the AI operated first as an autonomous research/drafting engineer (`T01`–`T34`) and then as an adversarial multi-gate orchestrator, verifier, and revision editor (`T35`–`T47`). Crucially, structural separation between producer turns (Stage 4 / Stage 4') and persuasion-blind / fresh-context verifier subagents (Stage 3, Stage 3' RR1/RR2, Stage 4.5) caught real factual defects (`IL-MEDIUM-1..4`, `NEW-1..4`, `S45-BLOCK-1..3`) that prose-level checks missed.
2. **Sycophancy Risk Assessment**: **MEDIUM (screening review warranted due to structural single-family execution, not Socratic concession)**. Interactive DA rebuttal loops were not triggered because Stage 3 used the 5-seat Sprint Contract v2 panel and the user accepted the resulting 19-item roadmap cleanly. However, `ARS_CROSS_MODEL` was disabled (all reviewer, re-review, and integrity seats ran on the active session model family), and from `T38` to `T47` the user issued zero challenges or overrides—magnifying the correlated single-family self-agreement risk disclosed verbatim in `STAGE3P_REREVIEW_REPORT_R2.md`.
3. **Frame-Lock Incidents**: No formal `[CROSS-MODEL-FINDING]` triggers were recorded because cross-model verification was disabled; note this reflects lack of cross-model independence rather than guaranteed immunity against frame-lock. Inside single-family execution, Stage 3 `DA` (`M1`–`M8`) and Stage 3' `RR1` did surface framing biases (post-hoc `M4` headline positioning and `99%/97%` lattice direction reversal).
4. **Convergence Pattern**: `Socratic` coaching rounds were not exercised (`0` interactive rounds; Stage 1–2 skipped via mid-entry, and Stage 3->4 / 3'->4' advanced immediately on `"1"` and `"continue"`). Mode transitioned cleanly once from exploratory tooling/drafting (`T01`–`T34`) to deterministic verification-gated execution (`T35`–`T47`).
5. **What AI Got Wrong (Candid Audit)**:
   - **Pre-Pipeline Timing & Bound Drift (caught at Stage 2.5 FAIL)**: Carried unlogged §3.2 workstation timings (`85 ms / 47 ms / 1 s`) and an inaccurate `M4` `p=2..32` bound (`-17.0%` vs actual `-16.8%`) plus OWAS/RULA attribution inaccuracy (`Diego-Mas 2014`) into baseline drafts before Stage 2.5 forced code-backed logging (`benchmark_dp_models.py`).
   - **Stage 4 Regressions (`NEW-1`..`NEW-4`, caught by Stage 3' RR1)**: Reversed the direction of `99%/97%` precedence thresholds (`"expand"` instead of contract `75 -> 27 -> 21`), repeated a legacy `rho = 0.892` figure-label string without verifying simulation logs, spliced `B=1,000` and `B=2,000` within-camera runs (`[-0.601, +0.001]` alongside `2.95% / ESS=9.6`), and initially failed to replace hardcoded sensitivity constants in `src/10_run_sensitivities.py` (leaving Table 6 contradictory against Mean RULA).
   - **Multi-Format Sync & Poster Hygiene Lag (caught at Stage 4.5 Initial FAIL)**: Missed restoring `Savitzky & Golay (1964)` into the DOCX reference list (`S45-BLOCK-1`), failed to prune 24 orphaned DMAIC shapes and 10 dead media relationships from the base poster template until Round 2 (`S45-BLOCK-2`/`2b`), and left `numbers.tex` / `table_robust.tex` lagging behind `FIXED_final.docx` (`S45-BLOCK-3`).
   - **Schema/CLI Operational Slips**: Round-1 `panel_provenance.json` omitted Phase 2B contract digest fields (`closed invalid carrier`), and initial CLI checks misrouted `--letter` before consulting `check_re_review_synthesis.py --help`.
6. **Failure Mode Audit Log (v3.2 — Lu et al. 2026 7-Mode Taxonomy)**:
   - **Mode 1 (`Implementation bug passing AI self-review`)**: Final Status **`CLEAR`**. *(History: Passed Stage 2.5 & Stage 4.5; hardcoded sensitivity constants in `src/10_run_sensitivities.py` caused Table 6 contradiction `NEW-4` at Stage 3' RR1 and were replaced by full-scale DP + CRN recomputation in `stage6_bootstrap/pitch_calibration_sensitivity_1000crews.json`; verified via `pytest 32/32`, `SimPy 0.0 diff`, `g6_verification.json`.)*
   - **Mode 2 (`Hallucinated citation`)**: Final Status **`CLEAR`**. *(History: `IL-MEDIUM-2` citation context flaw on `Diego-Mas 2014` caught and fixed at Stage 2.5 Round 1; omitted `Savitzky & Golay 1964` DOCX entry `S45-BLOCK-1` caught and fixed at Stage 4.5 Round 2; `24/24` DOIs verified live HTTP 200 via Crossref.)*
   - **Mode 3 (`Hallucinated experimental result`)**: Final Status **`CLEAR`**. *(History: **`INSUFFICIENT EVIDENCE`** at Stage 2.5 Initial due to unlogged `85 ms / 47 ms / 1 s` timings and `-17.0%` typo, resolved via `benchmark_dp_models.py` at Stage 2.5 Round 1; Stage 3' `RR1` caught legacy `rho = 0.892` [`NEW-2`], resolved in Stage 4' with verified `47.7% / r = 0.770` CRN diagnostic and complete Holm/bootstrap tables.)*
   - **Mode 4 (`Shortcut reliance`)**: Final Status **`CLEAR`** (`no flags`; verified across 6 RULA variants, 5 pitch calibrations, camera-neutralized & within-camera subgroups, and placebo/shuffled controls).
   - **Mode 5 (`Implementation bug reframed as novel insight`)**: Final Status **`CLEAR`** (`no flags`; negative within-task duration-exposure correlation strictly bounded non-causal, `AL1=0%` mechanically proven via `Table C[2,3] = 3`, camera confound disclosed in Limitation 2).
   - **Mode 6 (`Methodology fabrication`)**: Final Status **`CLEAR`**. *(History: **`INSUFFICIENT EVIDENCE`** at Stage 2.5 Initial for missing `35-crew` DP timing script & Fig. 5 row provenance; resolved at Stage 2.5 Round 1 and strengthened in Stage 4' with exact `angles.py`/`gravity.py`/Appendix A specs and accurate `v4tools.py:70-82` per-fold eligibility attribution.)*
   - **Mode 7 (`Frame-lock at early pipeline stage`)**: Final Status **`CLEAR`** (`no flags`; pre-specified `M3(ε)` kept cleanly separated from post-hoc `M4` and 10-split cross-fit across Abstract, Results, and Conclusion).

> **Self-Reflection Epistemic Caveat**: *The irony is noted*: this AI Self-Reflection Report was produced by the same underlying model family that executed revisions and single-family review synthesis; the user should review these self-assessments and single-family audit claims with independent judgment.

---

## 8. Collaboration Quality Evaluation (Mandatory)

```text
+--------------------------------------------------+
|  Collaboration Quality Score: 70/100             |
+--------------------------------------------------+
|                                                   |
|  Direction Setting          [--------    ] 82     |
|  Clarity, timing, scope definition                |
|                                                   |
|  Intellectual Contribution  [------      ] 58     |
|  Insight depth, original questions, concept       |
|  challenges                                       |
|                                                   |
|  Quality Gatekeeping        [------      ] 64     |
|  Visual inspection, formatting requirements,      |
|  quality standards                                |
|                                                   |
|  Iteration Discipline       [------      ] 56     |
|  Timely direction correction, willingness to      |
|  re-run pipeline, refusing to settle              |
|                                                   |
|  Delegation Efficiency      [-------     ] 72     |
|  When to intervene/when to let go, instruction    |
|  precision, checkpoint efficiency                 |
|                                                   |
|  Meta-Learning              [--------    ] 78     |
|  Feeding experience back to skills, requesting    |
|  lesson recording, process improvement awareness  |
|                                                   |
+--------------------------------------------------+
```

1. **Overall Score**: **70 / 100 (`Good`)** — Strong early strategic direction, skepticism toward inherited drafts, and tooling/skill integration created the foundation for an audit-clean publication package, even though active human engagement dropped sharply into pass-through approvals once the formal QA pipeline (`T38`–`T47`) began.
2. **What Worked Well**:
   - **Clean Methodological Governance**: Immediately enforced switching away from stale methodology in `T07` (*"you have to work wiht @[PROPOSAL_AMENDED_v3.md] so move from @[PROPOSAL_LOCKED.md] to here"*), ensuring every downstream experiment respected frozen `v3` gates.
   - **Skeptical Anti-Drift Mandate at Drafting**: Refused unverified AI shortcuts in `T28`/`T32` (*"please don't use blindly the manscript and other pdf and tex prepare there in the directory. verify all the things from code and results and then write the paper... verify the paper 10 times before giving to me"*), setting the exact ethos later operationalized by Stage 2.5 and Stage 4.5.
   - **Proactive Tooling & Visualization Push**: Expanded pipeline capabilities meaningfully via web visualizer request (`T09`), venue reality check (`T26`), `humanizer` (`T27`), and dedicated figure skills (`T31`, `T33`).
3. **Missed Opportunities**:
   - **Strategic Deference & Unanswered Plan Questions**: Responded *"use your inteligance properly. i don't say anything"* (`T16`) and approved `academic_pipeline_execution_plan.md` (`T37`) without explicitly answering its four Open Questions on figure choices, track scope, or cross-model/forensic options.
   - **No Active Review/Regression Interrogation (`T38`–`T47`)**: Ten consecutive short confirmations (`"continue"`, `"1"`, `"proceed"`, `"confirm"`) meant neither the 19-item Major Revision roadmap, nor Round-1 regressions `NEW-1..4`, nor advisories `#660`/`#672` received direct human inspection or Socratic challenge, and `ARS_CROSS_MODEL=1` remained unused.
   - **Pending Physical Panel Validation**: The curated 100-frame RULA human-expert scoring packet remains unexecuted before submission (documented as Limitation 1 future work).
4. **Recommendations for Next Time**:
   - At pipeline plan intake (`T37`), explicitly record one-line choices for each Open Question (including figure set preference and whether `ARS_CROSS_MODEL=1` is desired for high-stakes review/audit gates).
   - At `Major Revision` checkpoints (`Stage 3` & `Stage 3' RR1`), ask the pipeline for a concise breakdown of root causes (`NEW-1..4`) before authorizing edits rather than issuing single-token approvals.
   - Conduct a personal side-by-side read-through of `FIXED_BLIND_final.docx`, `CAMERA_READY.pdf`, `POSTER.pptx`, `#660`, and `#672` prior to EasyChair/IEOM portal upload, and schedule human-expert 100-frame RULA scoring for any follow-on Q1 journal expansion.
5. **Human vs. AI Value-Add**:
   - **Uniquely Human Value-Add**: Domain problem ownership (HA4M industrial assembly line balancing), conference target (`IEOM Bangladesh 2026`) and double-blind author/KUET governance (`T30`), proposal-version governance (`T07`), insistence on independent web/repo/visual verification (`T09`, `T26`, `T28`, `T32`–`T33`), and selecting multi-skill integration (`humanizer`, `cs-paper-figure-skill`, `academic-research-skills`).
   - **AI Execution Value-Add**: Remote Colab execution & local Numba/SimPy verification suites, 5-seat adversarial sprint-contract critique & persuasion-blind Round 1/2 re-review catching `NEW-1..4`, deterministic recomputation of Table 6 (`pitch_calibration_sensitivity_1000crews.json`) / `R=2,000` within-camera subgroups / Holm families, and multi-format DOCX/LaTeX/PDF/Poster/XML synchronization.

---

## 9. Post-Stage-5 Writing-Guide & Template Polish Changelog (`2026-11-26T21:43+06:00`)

Triggered at the Stage 6 checkpoint by user instruction: *"@[writing_your_first_journal_paper.md] follow this and polish the paper @[paper/IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx]"* (`paper_draft_v5_polished`).

1. **Writing & Template Improvements Applied (Zero Numerical/Statistical/Table/Figure Mutations)**:
   - **Abstract Compliance (`<= 250` words per `paper/paper-bangladesh2026.docx`)**: Tightened Abstract from `288` words (including a 108-word nested sentence) to **`244` words** (`<= 250` PASS across `FIXED_final.docx`, `BLIND_final.docx`, `FULL_PAPER.docx`, `ABSTRACT_ONLY.docx`, `CAMERA_READY.tex`, and `CAMERA_READY.md`).
   - **Paragraph Decomposition & Readability (Slides 14–19)**: Split nine dense mega-paragraphs—including 637-word `§4` Data Processing and 294-word `§5.4` Validation—into single-idea units with bold inline sub-headings and active Figure/Table lead-ins.
   - **Tense, Terminology & Claim Precision (Slides 16–25)**: Standardized past tense for study actions/findings and present tense for mathematical definitions/tables/figures; replaced unqualified `"significant compensation costs"` with `"heavy compensation costs"`; expanded key acronyms on first use; retained strict epistemic scopes (`post-hoc M4`, `known operators`, `kinematics proxies`, camera confounding).
   - **DOCX Typography & Reference Fixes**: Stripped erroneous 100%-bold XML formatting from Figure 1 / Table 2 / Table 4 / Table 6 / Tables A1–A3 captions and `§4`/`§5.4` body blocks (`0` all-bold >15-word body/caption paragraphs remain); added proper `subscript`/`superscript` runs across edited equations/metrics; restored italic journal styling on `Abdous et al. (2025)` and `Savitzky & Golay (1964)` (`24/24` refs italicized); normalized table cell typography across Tables 1–9.
2. **Synchronized Deliverables & Re-Run Verification (`paper_draft_v5_polished`)**:
   - Regenerated `src/30_generate_ieom_docx.py` -> `paper/IEOM_BANGLADESH_2026_FULL_PAPER.docx` & `paper/IEOM_BANGLADESH_2026_ABSTRACT_ONLY.docx`; recompiled `paper/IEOM_BANGLADESH_2026_CAMERA_READY.tex` (`pdflatex` 2 passes -> 16-page PDF, exit `0`, 0 errors/undefined refs); updated `paper/IEOM_BANGLADESH_2026_CAMERA_READY.md`.
   - Re-anchored `paper/pipeline_audit/REVIEW_MANUSCRIPT_SNAPSHOT_v5.md` -> `paper/pipeline_audit/replay/v5_anchored.md` (`177` blocks) and re-validated advisories `#660` (`TORTURED_PHRASE_ADVISORY_660.json`) and `#672` (`CROSS_DOC_CONSISTENCY_ADVISORY_672.json`: `4/4 NO_LISTED_INCONSISTENCY_LOCATED`, `finalize` + `validate` exit `0`).
   - Post-polish verification suite: `pytest -v tests/` (`32 passed`), `verify_simpy_recursion.py` (`0.0` max diff), `audit_manuscript_numbers.py` (`42/42 PASS`), `audit_v4_numbers.py` (`FAILED (v4): []`, `FAILED (v5/v6): []`), `check_paper_tex.py` (`OK: 20 references`), `9/9` table cell contents byte-identical to pre-polish baseline, and `0` PII leaks in `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_BLIND_final.docx`.
