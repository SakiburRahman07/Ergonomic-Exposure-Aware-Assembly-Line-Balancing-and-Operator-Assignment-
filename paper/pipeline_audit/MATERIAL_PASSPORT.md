# Material Passport — Academic Pipeline v3.24.4

- **run_id**: `ieom2026-pipe-001`
- **Entry Point**: Stage 2.5 (Mid-Entry — pre-existing empirical research + complete manuscript drafts)
- **Baseline Timestamp**: 2026-11-25T19:45:00+06:00

## Canonical Version Progression (Cryptographically Hash-Bound)
- **Baseline Drafts (`paper_draft_v1`)**:
  - `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx`: `sha256: 93295a84f3b53008cad44f641e2f4d87ec3dae113827685d5ad431ff9fc2b455`
  - `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_BLIND_final.docx`: `sha256: 11fd3f4e40575ce2938b5b94235fada76dfb760cc3360409bafdf2b1baee6a56`
- **Stage 2.5 Round-1 Fixed Drafts (`paper_draft_v2`, 2026-11-26T13:10:00+06:00)**:
  - `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx`: `sha256: 84616c650afb92a2aab21d78976b403c9c2ee46ef9dce59c7392fa1f1bbac640`
  - `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_BLIND_final.docx`: `sha256: e54775535572dcd174b0d4df6237c09ab33c4722d42762510099cbd2bfb85604`
- **Stage 3 -> Stage 4 -> Stage 4' -> Stage 4.5 Final Verified Deliverables (`paper_draft_v4_s45_pass`, 2026-11-26T19:47:00+06:00)**:
  - `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx`: `sha256: d5a2e93666b687dbce7d61ea2441d136e1938c100bf4516172cf3576e8b037f3` (`1,859,682` bytes)
  - `paper/IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx`: `sha256: d5a2e93666b687dbce7d61ea2441d136e1938c100bf4516172cf3576e8b037f3` (byte-identical)
  - `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_BLIND_final.docx`: `sha256: e0f7c5547e5c3effc7265a72d2286d030cb7134c853120b6ca06bf4c197183e4` (`1,865,744` bytes; `0` PII leaks)
  - `paper/IEOM_BANGLADESH_2026_CAMERA_READY.tex`: `sha256: f30c93a71d4b7f858d526eea2afbaed8f17d9fd9b197154dbde11d8ce062578d` (`62,901` bytes)
  - `paper/IEOM_BANGLADESH_2026_CAMERA_READY.pdf`: `sha256: b76e6f055fb9dc3512aa75b8e9ff45f0b0c2e036d7355492712f0d54185a3792` (`595,673` bytes; `16` pages; `0` errors)
  - `paper/IEOM_BANGLADESH_2026_CAMERA_READY.md`: `sha256: e4173b4fa4b318ccc3121d1947348c250440bca080b399c9f16954ceab834fbb` (`67,488` bytes)
  - `paper/IEOM_BANGLADESH_2026_FULL_PAPER.docx`: `sha256: e0a0b6b61d8ec063e12be3ee250c1be5b08b5a6962345397a79dadbfb9022794` (`1,850,484` bytes)
  - `paper/IEOM_BANGLADESH_2026_ABSTRACT_ONLY.docx`: `sha256: 66f81dc4a21ab8667ef7a9699a581b54aa0cf3dd13250eaffefcbcf0f114d82a` (`24,587` bytes)
  - `paper/IEOM_BANGLADESH_2026_POSTER.pptx`: `sha256: 7e86da5f6021b93fd7c8132a783c2146ac3b0cf76d79d94d99d6b33981872b47` (`1,992,829` bytes; `55` shapes, `6` media, `0` dead rels, `0` overlaps)
  - `paper/pipeline_audit/replay/v4_anchored.md`: `sha256: 4cb4b3c6272529ca9319d5d26048323754ec648acaef6d593308d038491a8749` (`58,149` bytes; `revision_round 1 + integrity_correction 2`)
  - `paper/pipeline_audit/STAGE4_RESPONSE_TO_REVIEWERS.md`: `sha256: 4be1233a30181e45f1287d805aaaf9addb52c7b09e933f5ea85d6710827a3bd5` (`21,034` bytes)

## Synchronized Publication Figures & Tables (`paper/figures/` & `paper/tables/`)
- `fig0_framework.png`: `45d968248d3d...` | `.pdf`: `234214acef88...`
- `fig1_skeleton_rula_timeseries.png`: `770e0d0312ec...` | `.pdf`: `fbcc07bfb989...`
- `fig5_frontier.png`: `0423aca5c749...` | `.pdf`: `92fead66e08a...`
- `fig3_paired_differences_ci.png`: `3dfd74d6d97d...` | `.pdf`: `e17fa97f6a4b...`
- `fig6_forest.png`: `eda54d73c65f...` (`R=2,000` `within_camera_b2000`) | `.pdf`: `b0c8f4b17ad7...`
- `numbers.tex`: `a16ba664a182...` | `table_robust.tex`: `18515b1531dd...` | `table_pitch.tex`: `fa7abeef21a3...` | `table_crossfit.tex`: `c41cbf6fbe06...` | `table_tasks.tex`: `7ac8a4cb0601...` | `table_ga.tex`: `275d11a83e7f...` | `table_rotation.tex`: `5f98cde4dad9...` | `table_scoring.tex`: `5b7284d05717...`

## Declared Experiment & Verification Provenance
- Stages `S0`–`S7` verified in `state/RESEARCH_STATE.json` (`overall_status: COMPLETED`, Gates `G1'`–`G8'` logged).
- Stage 4' exact recomputations stored in `results/stage6_bootstrap/pitch_calibration_sensitivity_1000crews.json` and `paper/pipeline_audit/STAGE4P_DIAGNOSTICS.json`.
- `pytest -v tests/`: `32/32 PASSED`; `tests/verify_simpy_recursion.py`: `0.0` max timestamp diff (`2739x` speedup).
- `#576` Spec B Re-Review Round 1 (`ieom2026-pipe-001-rr1`): `Major Revision` -> Stage 4' Repairs -> Round 2 (`ieom2026-pipe-001-rr2`): **`Accept`** (`19/19 FULLY_ADDRESSED`, `0` regressions, `apply_chain_witness: pass`, `check_re_review_synthesis.py exit=0`).
- **Stage 4.5 Final Integrity Gate (`Mode 2`, Round 2)**: **`PASS`** (`0` open blocking items; `24/24` live DOIs HTTP 200; `STAGE4_5_INTEGRITY_REPORT.md`).
- **Pre-Stage-5 Advisories**:
  - `#660`: `paper/pipeline_audit/TORTURED_PHRASE_ADVISORY_660.json` (`not_checked`, bound to `ieom2026-v4-anchored`).
  - `#672`: `paper/pipeline_audit/CROSS_DOC_CONSISTENCY_ADVISORY_672.json` (`LLM-ADVISORY` / `UNMEASURED`, `4/4 NO_LISTED_INCONSISTENCY_LOCATED`, `validate exit=0`, bound to `ieom2026-v4-anchored` & `PROPOSAL_AMENDED_v3.md`).

## Stage 5 Final Verification & Stage 6 Process Record (`2026-11-26T20:38+06:00`)
- **Stage 5 Finalization Suite (`FINALIZE` — `COMPLETED`)**: All 11 SHA-256 digests above verified unchanged against Stage 4.5 `PASS`; `python -m pytest -v tests/` (`32 passed`, `19.51s`); `verify_simpy_recursion.py` (`0.0` max timestamp diff, `1197x` speedup); `audit_manuscript_numbers.py` (`42/42 PASS`); `audit_v4_numbers.py` (`FAILED (v4): []`, `FAILED (v5/v6): []`); `check_paper_tex.py` (`OK: 20 references`); `check_re_review_synthesis.py` (`exit 0`, `Accept`); `validate-bundle` (`exit 0`); `#660 validate-draft` (`exit 0`); `#672 validate` (`exit 0`); workspace temp check `TEMP_FILES: []`.
- **Stage 6 Process Summary (`awaiting_terminal_acknowledgement`)**:
  - `paper/pipeline_audit/PROCESS_SUMMARY_RECORD.md` (with `Collaboration Depth Trajectory` from `collaboration_depth_agent` `b6b9842a-30b1-4a91-940b-1f4283e63ce1`, AI Self-Reflection & 7-Mode Audit Log, and 6-dimension Collaboration Quality Evaluation).

## Post-Stage-5 Writing-Guide & Template Polish (`paper_draft_v5_polished`, `2026-11-26T21:43+06:00`)
- Guided by `writing_your_first_journal_paper.md` and `paper/paper-bangladesh2026.docx` (`Abstract = 244` words <= 250; mega-paragraphs split into crisp 1-idea units; `0` all-bold >15w body/caption paragraphs; `24/24` italicized references; DOCX subscript/superscript runs; `0` unqualified `"significant"`; `9/9` table cell contents byte-identical to pre-polish baseline; `0` blind PII leaks).
- **Updated SHA-256 Checksums**:
  - `paper/IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx`: `sha256: df2fd0fc8b28b77b32caee791405014117c153334b8e7a913142578105ccf29c` (`1,862,387` bytes)
  - `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx`: `sha256: df2fd0fc8b28b77b32caee791405014117c153334b8e7a913142578105ccf29c` (byte-identical)
  - `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_BLIND_final.docx`: `sha256: b7d6f103f13412ffdfbc4fe797fde26c1631c8c502df24a5d108414ce5465003` (`1,861,774` bytes)
  - `paper/IEOM_BANGLADESH_2026_FULL_PAPER.docx`: `sha256: 108ab87839db46290063dc79c218898b7408db19589d922506405353590b4ff4` (`1,851,212` bytes)
  - `paper/IEOM_BANGLADESH_2026_ABSTRACT_ONLY.docx`: `sha256: 3418fe8e066c170171e1537f875a4c328b5cc37ec22b692b5eab92f827e94683` (`24,459` bytes)
  - `paper/IEOM_BANGLADESH_2026_CAMERA_READY.tex`: `sha256: 3e557bf2bfb4bb50e5a5098d14d66e069b9f7278a208b361a55cfe5f461e94f7` (`60,858` bytes)
  - `paper/IEOM_BANGLADESH_2026_CAMERA_READY.pdf`: `sha256: 911ce5c3b89124584561250d1a443afbbd79aa08133bdb1e7d4726fe4a6e6d42` (`593,978` bytes; `16` pages; `pdflatex` exit `0`)
  - `paper/IEOM_BANGLADESH_2026_CAMERA_READY.md`: `sha256: ea28ef85ff6d05bd4c96792eb4dd2a376fa4eeff69b09a73cbedab61f812769f` (`64,435` bytes)
  - `paper/pipeline_audit/REVIEW_MANUSCRIPT_SNAPSHOT_v5.md`: `sha256: 57f6cf206f6c507d38a271ed18d5f386a87a75e2a71a167ed2838d02ada108f2` (`59,005` bytes)
  - `paper/pipeline_audit/replay/v5_anchored.md`: `sha256: 23ddb737dee0d338faa244c37ce732440a120bcdfe843636f9253e9fa5fb3830` (`62,368` bytes; `177` anchored blocks)
  - `paper/pipeline_audit/TORTURED_PHRASE_ADVISORY_660.json`: `sha256: 2e41ddc4d0a7258d7f773605b597ac3b415260a3ca0539e878f0f0e15cf25234` (`scan-draft` + `validate-draft` exit `0`, bound to `ieom2026-v5-anchored`)
  - `paper/pipeline_audit/CROSS_DOC_CONSISTENCY_ADVISORY_672.json`: `sha256: 8288749061052ee3ff9fefaa958605f87a699145034e8b4f200619defe57162f` (`4/4 NO_LISTED_INCONSISTENCY_LOCATED`, `finalize` + `validate` exit `0`, bound to `ieom2026-v5-anchored` & `PROPOSAL_AMENDED_v3.md`)
- **Post-Polish Test & Audit Re-Verification**: `pytest -v tests/` (`32 passed` in `58.27s`); `verify_simpy_recursion.py` (`0.0` max diff, `1794x` speedup); `audit_manuscript_numbers.py` (`42/42 PASS`); `audit_v4_numbers.py` (`FAILED (v4): []`, `FAILED (v5/v6): []`); `check_paper_tex.py` (`OK: 20 references`).
