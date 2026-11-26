# Academic Integrity Verification Report — Stage 2.5

**Run ID**: `ieom2026-pipe-001`  
**Verification Mode**: Mode 1 — Initial Verification + Round-1 Re-Verification (Pre-Review Integrity Gate)  
**Baseline Draft (`paper_draft_v1`)**: `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx` (`sha256: 93295a84f3b53008cad44f641e2f4d87ec3dae113827685d5ad431ff9fc2b455`)  
**Re-Verified Canonical Draft (`paper_draft_v2`)**: `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx` (`sha256: 84616c650afb92a2aab21d78976b403c9c2ee46ef9dce59c7392fa1f1bbac640`) + `_BLIND_final.docx` (`sha256: e54775535572dcd174b0d4df6237c09ab33c4722d42762510099cbd2bfb85604`)  
**Audit Timestamp**: 2026-11-26T13:10:00+06:00 (Initial FAIL 2026-11-25T21:45:00+06:00 -> Round-1 **PASS**)

## Verdict
**PASS (Round-1 Re-Verified; Cleared for Stage 3)** — Canonical review drafts (`IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx` and `_BLIND_final.docx`) and `paper/figures/*.png` pass all Stage 2.5 Mode 1 checks (`12/12 VERIFIED` claims; `23/23` live-verified refs; `0` orphan/dangling refs; `0 SERIOUS`, `0 open MEDIUM` in canonical `.docx`; Modes 1–7 `CLEAR`).  
*(Initial Round Verdict was `FAIL` on 2026-11-25 due to `IL-MEDIUM-1..4` and Modes 3/6 `INSUFFICIENT EVIDENCE`; resolved in Round-1 Fix per user approval of Option (a), while `IL-MEDIUM-4(b)` LaTeX/DOCX/Poster rebuild synchronization is tracked for Stage 4/5 and gated at Stage 4.5.)*

---

## Verification Summary

| Category | Total | Passed | Issues |
|----------|-------|--------|--------|
| Reference Existence (Phase A1) | 23 | 23 | 0 |
| Bibliographic Accuracy (Phase A2) | 23 | 23 | 0 (1 minor initial spelling variant: Olga/Olha Battaïa) |
| Ghost Citations (Phase A3, `FIXED_final.docx`) | 23 | 23 | 0 orphan / 0 dangling in `FIXED_final.docx` (**Note**: `CAMERA_READY.tex` has 5 orphans!) |
| Citation Context Accuracy (Phase B) | 12 (52% spot-check) | 11 | 1 (`IL-MEDIUM-2`: Diego-Mas 2014 automated OWAS, not RULA/REBA) |
| Statistical Data Surfaces (Phase C1–C4) | 12 High-Impact groups | 9 | 3 (`IL-MEDIUM-1`, `IL-MEDIUM-3`, `IL-MEDIUM-4`) |
| Originality Check (Phase D1) | 8 fragments (>30% paras) | 8 | 0 (`ORIGINAL` / standard domain phrasing) |
| Self-Plagiarism (Phase D2) | 2 author queries | 2 | 0 (prior HA4M work by Rahman is CNN action recognition) |
| Claim Verification (Phase E) | 12 of 12 (`HIGH-IMPACT`: 12) | 9 | 1 `MAJOR_DISTORTION` (`CLM-011`), 1 `UNVERIFIABLE` (`CLM-005`), 2 `MINOR_DISTORTION` (`CLM-003`, `CLM-009`) |

---

## Phase D: Originality Verification Results

| Grade | Fragment Count | Proportion |
|-------|----------------|------------|
| `ORIGINAL` | 8 | 100% |
| `COMMON_KNOWLEDGE` | 0 | 0% |
| `PARAPHRASE` | 0 | 0% |
| `CLOSE_MATCH` | 0 | 0% |
| `VERBATIM` | 0 | 0% |

---

## Phase E: Claim Verification Results

- **Claim Registry Artifact**: [CLAIM_REGISTRY_S25.json](file:///d:/Research/ieom2026_antigravity_workspace/paper/pipeline_audit/CLAIM_REGISTRY_S25.json)
- **Draft Binding SHA-256**: `93295a84f3b53008cad44f641e2f4d87ec3dae113827685d5ad431ff9fc2b455`
- **Semantic extraction coverage**: `not_machine_detectable`

| Verdict | Claim Count | Proportion |
|---------|-------------|------------|
| `VERIFIED` | 8 | 66.7% |
| `MINOR_DISTORTION` | 2 | 16.7% |
| `MAJOR_DISTORTION` | 1 | 8.3% |
| `UNVERIFIABLE` | 1 | 8.3% |
| `UNVERIFIABLE_ACCESS` | 0 | 0% |

### Experiment Alignment Boundary (Phase C4 #260)
> This check verifies disclosure and claim-to-provenance fidelity. It does not judge whether the experiment was correctly designed, run, statistically adequate, or reproducible by ARS.

- **Experiment Intake Declaration**: `status = experiments_declared` (`PROPOSAL_AMENDED_v3.md`, `state/RESEARCH_STATE.json`, `results/`).
- **Advisories**:
  - `ADV-E4-1` (`SCOPE-BROADENED`): Known-operator split (same 25 operators across train/held-out) and camera-laboratory confounding — **appropriately disclosed** in Abstract & Limitations 2, 5, 6.
  - `ADV-E5-1` (`NOVELTY-UNBOUNDED`): §2 statement *"Existing literature lacks an integrated pipeline..."* should remain bounded to the reviewed assembly-line-balancing and markerless-ergonomics corpus.

---

## Issue List (Sorted by Severity)

### SERIOUS (Must Fix)
*None detected.* (All 23 references exist and match their published venues, volumes, issues, and page/article numbers.)

### MEDIUM (Must Fix Before Stage 3)

| ID | # | Category | Location | Issue Description | Correct Information / Source |
|---|---|---|---|---|---|
| `IL-MEDIUM-1` | 1 | Data / Stats (Phase C2 & E3) | `FIXED_final.docx` §5.4 (para 86) | States varying M4 barrier exponent `p=2..32` changed relative HAE reduction *"between −17.0% and −17.7%"*. | `results/stage9_measurement/m4_exponent_sensitivity.csv` row `p=32` is **`-16.8%`**, so the range for `p=2..32` is **`−16.8% to −17.7%`** (`−17.0% to −17.7%` holds only for `p=2..16`). |
| `IL-MEDIUM-2` | 2 | Citation Context (Phase B1) | `FIXED_final.docx` §2 (para 26); `CAMERA_READY.tex` L90 | Attributes RULA/REBA Kinect automation to `(Diego-Mas and Alcaide-Marzal 2014, Manghisi et al. 2017)`. | Diego-Mas & Alcaide-Marzal (2014, *Appl. Ergon.* 45:976–985) automated **OWAS** (not RULA/REBA); Manghisi et al. (2017) automated **RULA** with Kinect v2. |
| `IL-MEDIUM-3` | 3 | Experiment Provenance (Phase C4 / Mode 3 & 6) | `FIXED_final.docx` §3.2 (para 45) | Claims `M4(0.10)` takes *"~85 ms (single pass ~47 ms)"* and `M2v` takes *"~1 s (medians over 35 crews on one workstation)"*. | `results/experiments/ga_benchmark_v2_results.json` logs `62.125 ms` (30 crews) for `M1–M3`, while **no saved log or script in `results/` records 35 crews, 85 ms, 47 ms, or 1 s** (and Windows re-benchmark gave `715 ms / 239 ms / 5.5 s`). Either save a reproducible benchmark log or omit/re-benchmark these unlogged figures. |
| `IL-MEDIUM-4` | 4 | Cross-Artifact & Figure Fidelity (Phase C2 & C3) | `FIXED_final.docx` Fig 5 Row 1 (`img_1.png`), `CAMERA_READY.tex` L136, `table_crossfit.tex`, `paper/figures/` | (a) Fig 5 Row 1 inside `FIXED_final.docx` prints `(analytic) -0.207 [-0.435, -0.043]`, whereas `v4_inference.json` analytic CI is `[-0.432, -0.039]` and `primary_results_ci.json` simulated CI is `[-0.434, -0.041]`.<br>(b) Local `CAMERA_READY.tex` still contains `\sum_{i=1}^{12}` (should be `25`), 5 orphan template refs, missing `M4(0.00)`, "18 variants", and `paper/figures/` (`69cddd3`) PNGs have visual overlaps/clipping compared to the clean `img_0..4.png` inside `FIXED_final.docx`. | Re-check Fig 5 Row 1 script/seed or align label to `primary_results_ci.json`/`v4_inference.json`; synchronize LaTeX/DOCX/Poster assets with clean visual suite (`img_0..4.png` quality + `.drawio` editables). |

### MINOR (Recommended Fix at Stage 2.5; Must Fix at Stage 4.5)

| ID | # | Category | Location | Issue Description | Suggestion |
|---|---|---|---|---|---|
| `IL-MINOR-1` | 1 | Precision (Phase C2) | `FIXED_final.docx` §5.1 (para 61) | States `M2v` gives `ΔEmax = +0.001` right after Table 2 (10-split 3,000-crew cross-fit), without clarifying here that `M2v` was evaluated on the seed-0 single-split 1,000 crews. | Add "(seed-0 single split, 1,000 crews)" inline in §5.1. |
| `IL-MINOR-2` | 2 | Figure Caption (Phase C3) | `FIXED_final.docx` Fig 4 (`img_2.png`) | Panel (b) plots empirical `primary_results_ci.json` medians (`ESS = 23.5`) alongside Monte Carlo `g7_validation.json` text (`94.4% coverage`, where MC ESS is `23.9`) without clarifying both sources in caption. | Note in Fig 4 caption that bars reflect empirical primary bootstrap ESS (`23.5`) and inset reflects Monte Carlo validation (`94.4%` vs `10.7%`). |
| `IL-MINOR-3` | 3 | Notation Polish | `FIXED_final.docx` §1 (para 14) | Uses `log(durations)` in text while `mixed_model_summary.json` names `log(duration_s)`. | Match `log(duration_s)` cleanly. |

---

## AI Research Failure Mode Checklist (v3.2 — Lu et al. 2026)

| Mode | Description | Outcome | Evidence | Blocks? |
|---|---|---|---|---|
| **Mode 1** | Implementation bug passing AI self-review | `CLEAR` | `pytest tests/` (32/32 pass), `verify_m4_fullscale.py` exhaustive check (`ALL EXACT MATCH` vs 401,307x720 brute-force), `verify_simpy_recursion.py` (`0.0` diff). | No |
| **Mode 2** | Hallucinated citation | `CLEAR` | 23/23 refs in `FIXED_final.docx` externally verified via live web search; 0 orphan/dangling refs in `FIXED_final.docx` (note: `CAMERA_READY.tex` still has legacy template orphans flagged in `IL-MEDIUM-4`). | No |
| **Mode 3** | Hallucinated experimental result | `INSUFFICIENT EVIDENCE` | Primary & v4/v5/v6/exp metrics verified against `results/*.json`, `*.csv`, `*.parquet` — **except** `§3.2` workstation timings (`85 ms`, `47 ms`, `1 s`, `35 crews`) have no saved benchmark log (`ga_benchmark_v2_results.json` verifies only `62.125 ms`), AND `m4_exponent_sensitivity.csv` upper bound is `-16.8%`, not `-17.0%`. | **Yes** |
| **Mode 4** | Shortcut reliance | `CLEAR` | Ablations (`taskonly_poolE`, `opmatch_only`, `shuffledE placebo`, camera neutralization, `M4s` scale-free, 6 raw-skeleton variants) directly rule out shortcuts; flag-only at 2.5 anyway. | No |
| **Mode 5** | Bug reframed as novel insight | `CLEAR` | `G8'` camera failure (`14.68 deg` difference) explicitly reported as an unresolved laboratory confound (`Limitation 2`), never framed as an insight; duration-exposure coupling (`beta=-0.0577`) explicitly labeled strictly associative, non-causal. | No |
| **Mode 6** | Methodology fabrication | `INSUFFICIENT EVIDENCE` | Optimization & SimPy/recursion/split methods faithfully match `src/` — except `§3.2` (`35 crews` benchmark) & Fig 5 Row 1 `(analytic) [-0.435, -0.043]` provenance need exact log/script alignment. | **Yes** |
| **Mode 7** | Frame-lock at early stage | `CLEAR` | Post-hoc `M4` and 10-split cross-fit transparently tagged post-hoc alongside pre-specified `M3(0.10)`. | No |

---

## Tool Limitation Disclaimer

> This verification report's originality check (Phase D) uses WebSearch for heuristic comparison and is not professional plagiarism detection software (such as Turnitin / iThenticate). Coverage is limited to publicly searchable literature, with a sampling rate of >30% (8 characteristic fragments across all major sections), and there is a risk of missed detection. These results serve as preliminary screening.

---

## Verification Audit Trail (Phase A — 100% of Registered References + Legacy)

1. **Abdous et al. (2025)** — Query: `"Abdous" "Delorme" "Scenario-based optimization and simulation framework for human-centered Assembly Line Balancing" 2025 109513` -> **VERIFIED**: M.-A. Abdous, X. Delorme, D. Battini, F. Sgarbossa, *IJPE* 282, art. 109513 (doi:`10.1016/j.ijpe.2024.109513`).
2. **Abdous et al. (2023)** — Query: `"Abdous" "Delorme" "Assembly line balancing problem with ergonomics" "fatigue and recovery" 2023 693 706` -> **VERIFIED**: M.-A. Abdous, X. Delorme, D. Battini, F. Sgarbossa, S. Berger-Douce, *IJPR* 61(3):693–706 (doi:`10.1080/00207543.2021.2015081`).
3. **Alfaro-Pozo & Bautista-Valhondo (2024)** — Query: `"Alfaro-Pozo" "Bautista-Valhondo" "Impact of limiting the ergonomic risk on the economic and productive efficiency" 2024` -> **VERIFIED**: *IJPR* 62(1–2):122–140, Jan 2024.
4. **Asensio-Cuesta et al. (2012)** — Query: `"Asensio-Cuesta" "Diego-Mas" "job rotation schedules" 2012 7467` -> **VERIFIED**: *IJPR* 50(24):7467–7478 (doi:`10.1080/00207543.2011.653452`).
5. **Battaïa & Dolgui (2013)** — Query: `"Battaia" "Dolgui" "taxonomy of line balancing problems" 2013 259 277` -> **VERIFIED**: O. Battaïa & A. Dolgui, *IJPE* 142(2):259–277 (doi:`10.1016/j.ijpe.2012.10.020`).
6. **Battini et al. (2016)** — Query: `"Battini" "Delorme" "Dolgui" "Persona" "Sgarbossa" 2016 824 845` -> **VERIFIED**: *IJPR* 54(3):824–845 (doi:`10.1080/00207543.2015.1074299`).
7. **Becker & Scholl (2006)** — Query: `"Becker" "Scholl" "survey on problems and methods in generalized assembly line balancing" 2006 694 715` -> **VERIFIED**: *EJOR* 168(3):694–715.
8. **Boysen, Fliedner & Scholl (2007)** — Query: `"Boysen" "Fliedner" "Scholl" "classification of assembly line balancing problems" 2007 674 693` -> **VERIFIED**: *EJOR* 183(2):674–693.
9. **Cameron, Gelbach & Miller (2011)** — Query: `"Cameron" "Gelbach" "Miller" "Robust inference with multiway clustering" 2011 238 249` -> **VERIFIED**: *JBES* 29(2):238–249 (doi:`10.1198/jbes.2010.07136`).
10. **Cicirelli et al. (2022)** — Query: `"Cicirelli" "HA4M dataset" "Scientific Data" 2022 745` -> **VERIFIED**: *Scientific Data* 9:745 (doi:`10.1038/s41597-022-01843-z`).
11. **Diego-Mas & Alcaide-Marzal (2014)** — Query: `"Diego-Mas" "Alcaide-Marzal" "Using Kinect sensor in observational methods" 2014 976 985` -> **VERIFIED**: *Applied Ergonomics* 45(4):976–985 (evaluates computerized **OWAS**).
12. **Efron (1979)** — Query: `"Efron" "Bootstrap methods: Another look at the jackknife" 1979 1 26` -> **VERIFIED**: *Annals of Statistics* 7(1):1–26 (doi:`10.1214/aos/1176344552`).
13. **Hignett & McAtamney (2000)** — Query: `"Hignett" "McAtamney" "Rapid entire body assessment (REBA)" 2000 201 205` -> **VERIFIED**: *Applied Ergonomics* 31(2):201–205.
14. **Manghisi et al. (2017)** — Query: `"Manghisi" "Uva" "Fiorentino" "Real time RULA assessment using Kinect v2" 2017 481 491` -> **VERIFIED**: *Applied Ergonomics* 65:481–491 (doi:`10.1016/j.apergo.2017.02.015`).
15. **McAtamney & Corlett (1993)** — Query: `"McAtamney" "Corlett" "RULA: a survey method" 1993 91 99` -> **VERIFIED**: *Applied Ergonomics* 24(2):91–99 (doi:`10.1016/0003-6870(93)90080-S`).
16. **Miralles et al. (2008)** — Query: `"Miralles" "Garcia-Sabater" "Andres" "Cardos" 2008 352 367` -> **VERIFIED**: *Discrete Applied Mathematics* 156(3):352–367.
17. **Mossa et al. (2016)** — Query: `"Mossa" "Boenzi" "Digiesi" "Mummolo" 2016 471 477` -> **VERIFIED**: *IJPE* 171:471–477 (doi:`10.1016/j.ijpe.2015.06.017`).
18. **Otto & Battaïa (2017)** — Query: `"Otto" "Battaia" "Reducing physical ergonomic risks at assembly lines" 2017 467 480` -> **VERIFIED**: *Computers & Industrial Engineering* 111:467–480 (doi:`10.1016/j.cie.2017.04.011`).
19. **Otto & Scholl (2011)** — Query: `"Otto" "Scholl" "Incorporating ergonomic risks into assembly line balancing" 2011 277 286` -> **VERIFIED**: *EJOR* 212(2):277–286 (doi:`10.1016/j.ejor.2011.01.056`).
20. **Owen (2007)** — Query: `"Owen" "The pigeonhole bootstrap" "Annals of Applied Statistics" 2007 386 411` -> **VERIFIED**: *Annals of Applied Statistics* 1(2):386–411 (doi:`10.1214/07-AOAS122`).
21. **Plantard et al. (2015)** — Query: `"Plantard" "Auvinet" "Le Pierres" "Multon" 2015 1785 1803` -> **VERIFIED**: *Sensors* 15(1):1785–1803 (doi:`10.3390/s150101785`).
22. **Scataglini et al. (2025)** — Query: `"Scataglini" "Fontinovo" "accuracy, validity, and reliability of markerless" Sensors 2025 5513` -> **VERIFIED**: *Sensors* 25(17):5513 (doi:`10.3390/s25175513`).
23. **Scholl (1999)** — Query: `"Scholl" "Balancing and Sequencing of Assembly Lines" 1999 Physica-Verlag` -> **VERIFIED**: Armin Scholl, Physica-Verlag, 1999 (2nd Edition monograph).
24. **Savitzky & Golay (1964)** *(legacy / preprocessing ref)* — Query: `"Savitzky" "Golay" 1964 1627 1639` -> **VERIFIED**: *Analytical Chemistry* 36(8):1627–1639 (doi:`10.1021/ac60214a047`).

---

## Round-1 Re-Verification Addendum (2026-11-26T13:10:00+06:00 — Option (a) Executed)

Per user approval of Option (a) at the Stage 2.5 Mandatory Checkpoint, all fixes below were applied identically to `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_final.docx` and `IEOM_BANGLADESH_2026_FULL_PAPER_FIXED_BLIND_final.docx` (blind leak check PASS) and re-verified:

| Issue ID | Resolution Executed | Verification Artifact / Status |
|---|---|---|
| `IL-MEDIUM-1` | §5.4 (`P85`/`P81`) updated from `"between −17.0% and −17.7%"` to `"between −16.8% and −17.7%"`. | `results/stage9_measurement/m4_exponent_sensitivity.csv` (`p=32`: `-16.8%`) — **VERIFIED** |
| `IL-MEDIUM-2` | §2 (`P25`/`P21`) revised so `Diego-Mas and Alcaide-Marzal (2014)` is attributed to depth-camera **OWAS** automation and `Manghisi et al. (2017)` to real-time **RULA**. | Published *Appl. Ergon.* 45(4):976–985 & 65:481–491 — **VERIFIED** |
| `IL-MEDIUM-3` | Created and executed `src/experiments/benchmark_dp_models.py` over 35 crews (`crew_ids 0..34`, Numba JIT warmup excluded). Replaced unlogged workstation claims in §3.2 (`P44`/`P40`) with `62.1 ms` (30-crew GA benchmark) plus logged Windows 8-core/Numba 0.61.2 35-crew medians (`315.7 ms`, `457.0 ms`, `229.5 ms`, `8.1 ms`, `5.99 s`). | `results/experiments/ga_benchmark_v2_results.json`; `results/experiments/dp_model_timings.json` — **CLEAR (Modes 3 & 6 resolved)** |
| `IL-MEDIUM-4` | (a) Reconciled Fig 5 caption (`P74`/`P70`) by noting Row 1 (`-0.207 [-0.435, -0.043]`) comes from Stage 8 `B_heldout_by_split_or_dag` `seed0_100` (`B=1,000`), within `0.003` MC tolerance of Fig 4 (`B=2,000`, `[-0.434, -0.041]`) and Table 5 (`[-0.432, -0.039]`); (b) Extracted clean DOCX figures into `paper/figures/{fig0_framework,fig1_skeleton_rula_timeseries,fig5_frontier,fig3_paired_differences_ci,fig6_forest}.png`. Full TeX/PDF/DOCX/Poster rebuild deferred to Stage 4/5 per Option (a). | `paper/figures/*.png` SHA-verified; `v4_inference.json` matched — **VERIFIED (canonical `.docx` + PNGs)** |
| `IL-MINOR-1` | §5.1 (`P60`/`P56`) clarified `M2v` (`+0.001`) was evaluated on seed-0 single-split 1,000 crews. | `partA_per_crew.parquet` / `v4_inference.json` — **VERIFIED** |
| `IL-MINOR-2` | Fig 4 caption (`P71`/`P67`) separated empirical primary bars (`median 45.0`, `ESS = 23.5`) from Monte Carlo validation inset (`94.4%` vs `10.7%`, `0.024%` degen, MC ESS `23.9`). | `primary_results_ci.json`; `g7_validation.json` — **VERIFIED** |
| `IL-MINOR-3` | §1 (`P13`/`P9`) clarified `log-duration (duration_s, in seconds)` alongside subscripted `log(duration_s)`. | `results/stage3_segments/mixed_model_summary.json` — **VERIFIED** |

- **Automated Unit Suite (`tests/`)**: `python -m pytest tests/ -q` -> **32 passed in 16.84s** (0 failed, 0 skipped).
- **Updated Claim Registry (`CLAIM_REGISTRY_S25.json`)**: `12 / 12` HIGH-IMPACT claims **VERIFIED** under `paper_draft_v2` (`sha256: 84616c650afb92a2aab21d78976b403c9c2ee46ef9dce59c7392fa1f1bbac640`).
- **Updated Stage 2.5 Verdict**: **`PASS`** — Ready for Stage 3 Phase 0 Reviewer Configuration.
