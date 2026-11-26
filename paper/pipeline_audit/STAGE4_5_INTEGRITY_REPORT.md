# Stage 4.5 Final Integrity Re-Verification Report (`Mode 2: final-check`, Round 2)

**Pipeline Version**: `academic-pipeline` v3.24.4 (`run_id: ieom2026-pipe-001`)  
**Verification Scope**: Fresh independent from-scratch audit across all deliverables on disk (`FIXED_final.docx` root & `paper/`, `FIXED_BLIND_final.docx`, `CAMERA_READY.{tex,pdf,md}`, `FULL_PAPER.docx`, `ABSTRACT_ONLY.docx`, `POSTER.pptx`, `paper/tables/*.tex`, `paper/figures/*.{png,pdf}`, `STAGE4_RESPONSE_TO_REVIEWERS.md`, and `replay/v4_anchored.md`).  
**Verification Verdict**: **`PASS`** (**`0` open blocking issues** — `S45-BLOCK-1`, `S45-BLOCK-2` / `S45-BLOCK-2b`, and `S45-BLOCK-3` all verified **`CLOSED`**; all manuscripts, tables, figures, `24/24` live Crossref references, double-blind PII checks, Appendix A tables, and `32/32` pytest + SimPy recursion tests **PASS 100%**).

---

## Executive Summary & Remediation Status (Round 1 -> Round 2 Final)

| Issue ID | Round 1 Status | Round 2 Final Status | Verified Findings on Disk |
| :--- | :--- | :--- | :--- |
| **`S45-BLOCK-1`** | **SERIOUS** (Omitted Ref [22] in DOCX) | **`CLOSED`** | **24 / 24** in-text citations AND **24 / 24** References (including `Savitzky, A. and Golay, M. J. E. (1964)`) verified across `FIXED_final.docx` (root & `paper/`), `FIXED_BLIND_final.docx`, `CAMERA_READY.tex`, `CAMERA_READY.md`, `FULL_PAPER.docx`, and `replay/v4_anchored.md`. `0` dangling or uncited entries; `24/24` DOIs resolved HTTP 200 live via Crossref REST API (incl. `10.1021/ac60214a047`). |
| **`S45-BLOCK-2`** (`+ S45-BLOCK-2b`) | **SERIOUS** (Poster template text/tables/images) | **`CLOSED`** | Re-verified regenerated `paper/IEOM_BANGLADESH_2026_POSTER.pptx` (`1,992,829` bytes): **`55` shapes**, **`0` tables**, **`0` DMAIC/Six-Sigma text strings**, **`6` pictures** on Slide 1 and **`6` OPC media files** in `ppt/media/` (`image10.PNG` IEOM logo + the `5` verified `paper/figures/*.png` matching SHA-256), **`0` dead media relationships** in `ppt/slides/_rels/slide1.xml.rels`, **`0` orphaned zip media files**, **`0` off-canvas shapes** (`AutoShape 172` removed), and **`0` non-background bounding-box overlaps** (`References` ends cleanly at `y = 34.70 in` above the `34.86 in` footer). |
| **`S45-BLOCK-3`** | **MEDIUM / MINOR** (Stale CI, AI-use drift, `|*C*|`) | **`CLOSED`** | (a) `paper/tables/numbers.tex` (`\NCamLargeCI`) and `paper/tables/table_robust.tex` both specify `[-0.645, 0.000]`; `0` occurrences of `0.601` anywhere. (b) `AI-use statement` is unified verbatim across `FIXED_final.docx`, `BLIND_final.docx`, `CAMERA_READY.tex`, `CAMERA_READY.pdf`, `CAMERA_READY.md`, `FULL_PAPER.docx`, and `replay/v4_anchored.md`, naming both `"Anthropic’s/Anthropic's Claude Code and Google Antigravity LLM assistants"`. (c) `0` literal `|*C*|` markdown asterisks or stray `*...*` italics in any DOCX, MD, TEX, or PDF deliverable. |

**Non-Blocking Advisories**:
- **`ADV-1` (Abstract Word Count)**: `FIXED_final.docx` (`288` words), `CAMERA_READY.md` (`292` words incl. formatting tokens), and `ABSTRACT_ONLY.docx` (`284` words) exceed a strict 200-word cap if IEOM enforces one.
- **`ADV-2` (Unused LaTeX Labels)**: `CAMERA_READY.tex` + `paper/tables/*.tex` define `15` labels and reference `11` (`0` missing labels; `4` unused labels: `tab:appA`, `tab:appB`, `tab:appC`, `tab:robust`). `CAMERA_READY.log` shows `0` errors, `0` undefined refs, `1` `Overfull \hbox` (`6.40488pt`), and `1` `Underfull \hbox` (`badness 1077`).

---

## Deliverable Inventory & SHA-256 Checksums (Fresh Round 2 Final)

| Artifact (Relative to Workspace Root) | Size (Bytes) | SHA-256 Digest | Verification Status |
| :--- | ---: | :--- | :--- |
| `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx` | 1,859,682 | `d5a2e93666b687dbce7d61ea2441d136e1938c100bf4516172cf3576e8b037f3` | **PASS**; exact byte match w/ `paper/` copy; 24/24 refs |
| `paper/IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx` | 1,859,682 | `d5a2e93666b687dbce7d61ea2441d136e1938c100bf4516172cf3576e8b037f3` | **PASS**; byte-identical to root canonical DOCX |
| `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_BLIND_final.docx` | 1,865,744 | `e0f7c5547e5c3effc7265a72d2286d030cb7134c853120b6ca06bf4c197183e4` | **PASS**; 0 PII leaks; 24/24 refs; clean `2^|C|` & AI-use |
| `paper/IEOM_BANGLADESH_2026_CAMERA_READY.tex` | 62,901 | `f30c93a71d4b7f858d526eea2afbaed8f17d9fd9b197154dbde11d8ce062578d` | **PASS**; 24/24 refs; 0 missing labels; 0 errors |
| `paper/IEOM_BANGLADESH_2026_CAMERA_READY.pdf` | 595,673 | `b76e6f055fb9dc3512aa75b8e9ff45f0b0c2e036d7355492712f0d54185a3792` | **PASS**; 16 pages; 0 compilation errors / undefined refs |
| `paper/IEOM_BANGLADESH_2026_CAMERA_READY.md` | 67,488 | `e4173b4fa4b318ccc3121d1947348c250440bca080b399c9f16954ceab834fbb` | **PASS**; 24/24 refs; unified AI-use statement |
| `paper/IEOM_BANGLADESH_2026_FULL_PAPER.docx` | 1,850,484 | `e0a0b6b61d8ec063e12be3ee250c1be5b08b5a6962345397a79dadbfb9022794` | **PASS**; 24/24 refs; unified AI-use; clean tables/figs |
| `paper/IEOM_BANGLADESH_2026_ABSTRACT_ONLY.docx` | 24,587 | `66f81dc4a21ab8667ef7a9699a581b54aa0cf3dd13250eaffefcbcf0f114d82a` | **PASS**; 0 media; grounded abstract numbers (`ADV-1`) |
| `paper/IEOM_BANGLADESH_2026_POSTER.pptx` | 1,992,829 | `7e86da5f6021b93fd7c8132a783c2146ac3b0cf76d79d94d99d6b33981872b47` | **PASS**; 55 shapes; 6 media; 0 dead rels; 0 overlaps |
| `paper/pipeline_audit/STAGE4_RESPONSE_TO_REVIEWERS.md` | 21,034 | `4be1233a30181e45f1287d805aaaf9addb52c7b09e933f5ea85d6710827a3bd5` | **PASS**; grounded against `STAGE4P_DIAGNOSTICS.json` |
| `paper/pipeline_audit/replay/v4_anchored.md` | 58,149 | `4cb4b3c6272529ca9319d5d26048323754ec648acaef6d593308d038491a8749` | **PASS**; 24/24 refs; unified AI-use; 0 `|*C*|` |
| `src/33_make_publication_figures.py` | 40,383 | `02fbceb387270aa7a1bf23fd0e0a35039a7f6b70255789ded8b6e4821fcf966d` | **PASS**; matches generated figures |
| `paper/tables/numbers.tex` | 8,502 | `a16ba664a18226254f58e40894ec5ac983d72c62834c23b37fd6505eb2a7d4db` | **PASS**; `\NCamLargeCI` updated to `$[-0.645, 0.000]$` |
| `paper/tables/table_crossfit.tex` | 2,295 | `c41cbf6fbe064db7c0016866af615b77393f3e375f4d4643d9cc0df1ee53bb63` | **PASS**; verified vs `final_method_table.csv` & `STAGE4P` |
| `paper/tables/table_ga.tex` | 733 | `275d11a83e7f41843ea1e954f8eb0071698ec07769eb2a34dadb6e7e46c5337b` | **PASS**; verified vs `ga_benchmark_v2_results.json` |
| `paper/tables/table_pitch.tex` | 1,617 | `fa7abeef21a3a4e5716ce54bc8e19b8ba20e21557495269fa090903933e3c011` | **PASS**; verified vs `pitch_calibration_sensitivity_1000crews.json` |
| `paper/tables/table_robust.tex` | 2,440 | `18515b1531dddc096b0669648117dd9958d3310deeddd62271d4389585715c26` | **PASS**; camera `124702712` updated to `[-0.645, 0.000]` |
| `paper/tables/table_rotation.tex` | 1,487 | `5f98cde4dad9aa05fb82bba1105cae18062e723d64a58df1bbb41af90c89b28e` | **PASS**; verified vs `rotation_v2_summary.json` & `STAGE4P` |
| `paper/tables/table_scoring.tex` | 1,167 | `5b7284d057179391c21a56d48791247e05d495a1da649553f1369480b5256194` | **PASS**; verified vs `v6_summary.csv` & `STAGE4` |
| `paper/tables/table_tasks.tex` | 2,188 | `7ac8a4cb06016ad9ff22d4577f4497460fced9f58b10732f07d87ae2b6e5815e` | **PASS**; verified vs `per_operation_summary.csv` |
| `paper/figures/fig0_framework.png` | 528,632 | `45d968248d3d17b8ba05e6a3e49829dea71fe4eb46299fb0cea1579aebf7a2f8` | **PASS**; embedded in all 3 DOCXs & POSTER (`image13.png`) |
| `paper/figures/fig0_framework.pdf` | 118,346 | `234214acef888d57ca605fbfea677650540930f9ebf9683bd099c6d1177d7a3b` | **PASS**; compiled in `CAMERA_READY.pdf` |
| `paper/figures/fig1_skeleton_rula_timeseries.png` | 337,148 | `770e0d0312ec8681e456afe007e5fa98db150fd0002ec9cca490439796c0dd1d` | **PASS**; embedded in all 3 DOCXs & POSTER (`image14.png`) |
| `paper/figures/fig1_skeleton_rula_timeseries.pdf` | 61,097 | `fbcc07bfb9896e29767f4b800d96c4501b62db7d5551aa4b97facf2bb787548a` | **PASS**; compiled in `CAMERA_READY.pdf` |
| `paper/figures/fig5_frontier.png` | 194,692 | `0423aca5c7498e37fc1a49e63593a591a883f09bea0860e761f439a836ab56eb` | **PASS**; embedded in all 3 DOCXs & POSTER (`image15.png`) |
| `paper/figures/fig5_frontier.pdf` | 48,839 | `92fead66e08a546c45ab36e68502ff4bccaebba1642827f66dec4dba7a37c33f` | **PASS**; compiled in `CAMERA_READY.pdf` |
| `paper/figures/fig3_paired_differences_ci.png` | 314,190 | `3dfd74d6d97d4cc9df0859c2be8ac3b21322f97972a2d779eae95a7a8981b697` | **PASS**; embedded in all 3 DOCXs & POSTER (`image12.png`) |
| `paper/figures/fig3_paired_differences_ci.pdf` | 56,635 | `e17fa97f6a4bcb6e55a0ccd0969c2e135467486bd6a23e30625e6eb9f746d859` | **PASS**; compiled in `CAMERA_READY.pdf` |
| `paper/figures/fig6_forest.png` | 536,872 | `eda54d73c65f479352502ae1ea637f7e7fce4a0a0c2e9f46e3d6b19cbfcf8cbb` | **PASS**; embedded in all 3 DOCXs & POSTER (`image16.png`) |
| `paper/figures/fig6_forest.pdf` | 66,271 | `b0c8f4b17ad723c4e68eed5d785abea89bed4fd3f3c84f1b9744c31e2547f55d` | **PASS**; verified text `[-0.645, 0.000]` & `+0.089` |

---

## Phase A — Live Crossref Verification & Bibliography Parity (`24/24`)

All **24 / 24** bibliographic DOIs resolved live with **HTTP 200** from `https://api.crossref.org/works/<doi>` during Round 2 (including `Savitzky & Golay (1964)`, `10.1021/ac60214a047`), with **`24/24` body-to-reference parity** across `FIXED_final.docx` (both copies), `FIXED_BLIND_final.docx`, `CAMERA_READY.tex`, `CAMERA_READY.md`, `FULL_PAPER.docx`, and `replay/v4_anchored.md`.

---

## Phase B, C & D — Context, Ground-Truth Numerics, Build & Anonymization

1. **Citation Context (Phase B)**: `24/24` citations properly attributed to their respective methods/claims (`McAtamney & Corlett 1993`, `Hignett & McAtamney 2000`, `Owen 2007`, `Scholl 1999`, `Otto & Scholl 2011`, `Battini et al. 2016`, `Abdous et al. 2023/2025`, `Alfaro-Pozo & Bautista-Valhondo 2024`, `Plantard et al. 2015`, `Scataglini et al. 2025`, `Cicirelli et al. 2022`, `Savitzky & Golay 1964`, etc.).
2. **Numerical & Table Cross-Check (Phase C)**:
   - **Table 1 (17 Ops)**: `17/17` rows, `0` mismatches vs `results/stage3_segments/per_operation_summary.csv` across all 3 DOCXs, LaTeX, and MD.
   - **Appendix A (Tables A1–A3)**: Verified `18/18`, `6/6`, `8/8` cells (`0` errors) against `src/ergo/rula.py` (`TABLE_A`, `TABLE_B`, `TABLE_C`) across `FIXED_final.docx`, `BLIND_final.docx`, `FULL_PAPER.docx`, `CAMERA_READY.tex`, and `CAMERA_READY.md`.
   - **Diagnostics & Sensitivity Parity**: Cross-checked `STAGE4_DIAGNOSTICS.json`, `STAGE4P_DIAGNOSTICS.json`, `pitch_calibration_sensitivity_1000crews.json`, `mixed_model_summary.json`, `v4_inference.json`, `primary_results_ci.json`, `g7_validation.json`, `g7_extended.json`, `final_method_table.csv`, `ga_benchmark_v2_results.json`, `dp_model_timings.json`, `rotation_v2_summary.json`, `v6_summary.csv`, and `m4_exponent_sensitivity.csv` across all full-paper deliverables (`100% MATCH`; `0` occurrences of stale `0.601`, `0.892`, `5.187`, `0.953`, `4.642`, `0.489`, `awaits human panel`, `fig2_pareto`, `fig4_sensitivity`).
3. **Cross-File, PDF Build, Poster & Double-Blind Check (Phase D)**:
   - **Canonical DOCX Byte Parity**: Root and `paper/` copies of `FIXED_final.docx` are byte-identical (`1,859,682` bytes).
   - **Double-Blind Check (`FIXED_BLIND_final.docx`)**: **PASS** — `0` leaks of `Sakibur`, `Rahman`, `Ahsanul`, `Haque`, `Hasib`, `Hashem`, `Khulna`, `KUET`, `9203`, emails, `ORCID`, or `Biographies` across all document paragraphs, tables, headers, footers, `core.xml`, and `app.xml`. Only benign `@` is `Numba @njit`, and `Acknowledgements` is strictly anonymous.
   - **LaTeX PDF**: `CAMERA_READY.pdf` is `16` pages with `0` errors, `0` undefined citations/refs, `0` missing labels.
   - **Embedded Figures**: `5/5` PNGs inside `FIXED_final.docx`, `BLIND_final.docx`, `FULL_PAPER.docx`, and `POSTER.pptx` match `paper/figures/*.png` SHA-256 identically.
   - **Poster Cleanliness (`POSTER.pptx`)**: `55` shapes, `0` tables, `0` DMAIC/Six-Sigma text strings, `6` media files in `ppt/media/` (`image10.PNG` + `5` paper PNGs), `0` dead rels, `0` orphaned media files, `0` off-canvas shapes, `0` non-background bounding-box overlaps.
   - **Test Suite & SimPy Equivalence**: `python -m pytest -v tests/` passed **`32/32`** tests in `12.15s`; `python tests/verify_simpy_recursion.py` verified **`0.0` max timestamp difference** (`20.05 ms` SimPy vs `0.0073 ms` fast recursion, `2739x` speedup).

---

## Phase E — 7-Mode AI Research Failure Mode Checklist & Provenance Boundary

*C4 Provenance Boundary (verbatim)*: "This check verifies disclosure and claim-to-provenance fidelity. It does not judge whether the experiment was correctly designed, run, statistically adequate, or reproducible by ARS."

| Mode | Failure Mode | Verdict | Direct Round 2 Verification Evidence |
| :---: | :--- | :---: | :--- |
| **Mode 1** | Implementation bug passing AI self-review | **`CLEAR`** | `python -m pytest -v tests/` passed **`32/32`** tests (`12.15s`); `python tests/verify_simpy_recursion.py` confirmed **`0.0`** max timestamp diff across Start/Completion/Departure (`2739x` speedup); `g6_verification.json` verified exact DP. |
| **Mode 2** | Hallucinated citation | **`CLEAR`** | **`24/24`** DOIs verified live HTTP 200 via Crossref REST API; **`24/24`** in-text and Reference parity achieved across all 6 full-paper documents (`S45-BLOCK-1` closed). |
| **Mode 3** | Hallucinated experimental result | **`CLEAR`** | Every Table 1–6 entry, Appendix A cell (`18/18`, `6/6`, `8/8`), mixed-model slope (`β = -0.0577`, `p = 4.66e-6`), Holm array, CRN check (`47.7%`, `r = 0.770`), and `within_camera_b2000` (`[-0.645, 0.000]`) traces verbatim to `results/` and `STAGE4*` JSONs. |
| **Mode 4** | Shortcut reliance | **`CLEAR`** | Ablations, camera-confound controls (`124702712`, `99302712`), 6 RULA scoring variants (`v6_summary.csv`), and all 5 Gate G8' pitch variants (`pitch_calibration_sensitivity_1000crews.json`) transparently reported, including null / zero-crossing intervals. |
| **Mode 5** | Implementation bug reframed as novel insight | **`CLEAR`** | Negative within-task slope, `AL1 = 0%` floor (`Table C[2,3] = 3`), and rotation throughput loss (`-31.2%`) are mechanically explained from source code and explicitly framed as non-causal / stationary-partition effects. |
| **Mode 6** | Methodology fabrication | **`CLEAR`** | Preprocessing, `src/ergo/rula.py` matrices, DP solver, CRN seeds, `M2v` `0.05 s` grid, and `dp_model_timings.json` hardware parameters match source code; `numbers.tex` and `table_robust.tex` synchronized (`S45-BLOCK-3` closed). |
| **Mode 7** | Frame-lock at early pipeline stage | **`CLEAR`** | Pre-specified `M3(ε)` (seed 0, `p_Holm,4 = 0.080`) is explicitly separated from post-hoc `M4(ε)` and 10-split cross-fit evaluations, with camera confounding and markerless proxy limitations retained prominently. |

---

## Final Stage 4.5 Determination (Round 2 Final)

- **Verdict**: **`PASS`** — **zero open issues** across all deliverables (`S45-BLOCK-1`, `S45-BLOCK-2` / `S45-BLOCK-2b`, and `S45-BLOCK-3` verified closed); cleared for Stage 5 finalization.
