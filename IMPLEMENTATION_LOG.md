# IMPLEMENTATION LOG (Stage 2) — frozen design: `PROPOSAL_AMENDED_v3.md` (unmodified, approved 2026-11-19)

All commands are run from `e:\ieom` with `python -I -X utf8`. Nothing in `PROPOSAL_LOCKED.md`, `PROPOSAL_AMENDED_v2.md`, `PROPOSAL_AMENDED_v3.md`, `stage0/` or `src/00_download_skeletons.py` (apart from the logged fix below) was changed. No v4 was created.

## Status at the end of this log: STOPPED AT GATE G8'  (scoring not run; DP/SimPy not started)

## 1. Approved decisions (user, 2026-11-19)
A1 = 1,000 crews x 10 SimPy replications. A2 = 40% held-out, seed 0. Ambiguous skeleton frames are treated as missing (NaN) with trial IDs and frame indices documented; missing frames count against coverage; no neutral substitution; no further downloads unless a specific trial is found corrupted.

## 2. Chronological log
| Step | Command / action | Result |
|---|---|---|
| 1 | Download finished; 2 trials (IDU035V004, IDU035V005) had failed 3 attempts: "unreadable files after retries" | Cause found by fetching frame 717 of IDU035V004: the file holds **64 rows = two different 32-joint skeletons under the same BodyID** (max coordinate difference 204 mm, 26/32 confidences differ). The parser required exactly 32 rows and rejected the frame. |
| 2 | Edited `src/00_download_skeletons.py`: `parse_file` returns `"AMBIGUOUS"` for a 2 x 32-row frame; `process` stores such frames as absent (NaN, `present=False`) and logs `ambiguous_frames` in the manifest; re-ran only the two failed trials | Both converted: IDU035V004 frame 717; IDU035V005 frames 1199, 1803 (3 frames in total). 217/217 trials done, 0 failed, raw files deleted only after verified conversion, no temp dirs left. |
| 3 | Count reconciliation (`stage2/count_reconciliation.txt`) | See section 4. The "~934,000" figure was my own error in an earlier status message (wrong denominator); the correct total is 642,268. |
| 4 | `python -I -X utf8 stage2/joint_map_check.py` -> `stage2/joint_map_check_report.txt` | Joint map verified (section 5). |
| 5 | Wrote `src/ergo/` (config, gravity, preprocess, angles, rula, labels) and `tests/` | — |
| 6 | `python -I -X utf8 -m pytest -v -p no:cacheprovider tests --rootdir=.` -> `stage2/unit_test_report.txt` | First run: 17 passed, 1 failed. The failure was a **bug in my test** (the synthetic head vector mixed flexion and lateral angle, giving 20.07 instead of 20 degrees); fixed by testing with neck flexion 0 (`neck=0, neck_lat=20`). Second run: **18 passed, 0 failed**. |
| 7 | A bash heredoc failed to parse (quote inside a heredoc) so `tests/test_rula.py`/`test_preprocess.py` were not written the first time | Re-created with the file-write tool; no code was lost. |
| 8 | `python -I -X utf8 src/01_gravity_gate.py` -> `stage2/g1_report.txt`, `stage2/gravity_gate_report.txt`, `stage2/gravity_by_trial.csv`, `stage2/missing_frames_per_trial.csv`, `data/gravity_gate.json` | **G1' PASS. G8' FAIL** (section 6). Scoring **not** run. |
| 9 | `python -I -X utf8 src/02_joint_availability.py` -> `stage2/joint_availability_report.txt`, `stage2/joint_coverage.csv`, `stage2/availability_by_trial.csv`, `stage2/availability_by_operator.csv` | Gravity-independent coverage only (section 7). **Not a posture score, not an eligibility determination.** |

## 3. Ambiguous-frame rule (recorded as approved)
A frame whose skeleton file contains two different 32-joint skeletons with the same body ID is **ambiguous**; no skeleton is selected; the frame is stored as absent (positions NaN, confidence 0, `present = False`), is never interpolated, never smoothed across, and counts against coverage like any absent frame. Documented instances (all 217 trials checked): **IDU035V004 frame 717; IDU035V005 frames 1199 and 1803** (3 frames; manifest field `ambiguous_frames`; also `stage2/missing_frames_per_trial.csv`).
Related rule implemented in `ergo/preprocess.py`: the gap rule (<= 5 frames, linear) is applied only to low-confidence joint-frames; a gap that contains an absent/ambiguous frame is **never** interpolated.

## 4. Count reconciliation (full text: `stage2/count_reconciliation.txt`)
| Quantity | Count |
|---|---|
| Labelled frames (rows of Labels.txt) | **642,268** (19,935 don't-care + 622,333 operation frames) |
| Skeleton files on the server | 639,571 |
| ... of which beyond the last label row (unused) | 1,190 |
| ... of which ambiguous (two skeletons) | 3 |
| ... of which stored as present frames | **638,378** |
| Absent label rows | 3,890 = 3,887 with no file + 3 ambiguous (0.61% of all label rows; 0.62% of operation frames) |
Identities verified: 639,571 = 638,378 + 1,190 + 3 and 642,268 = 638,378 + 3,890. The figure "~934,000" does not exist in the data: it came from a wrong denominator in my 23:05 status message (3,890 / 934k = 0.4%; the correct 3,890 / 642,268 = 0.61%). My earlier summary also wrongly called 642,268 "per-frame files"; it is the number of *labelled frames*; the server holds 639,571 skeleton files.

## 5. Joint-index mapping (U11 closed)
Verified two ways: (a) Microsoft's Azure Kinect body-joints table (Index, joint name, parent) fetched from learn.microsoft.com (SDK v1.1.x, same SDK version the dataset paper cites, v1.1.2): 0 PELVIS, 1 SPINE_NAVAL, 2 SPINE_CHEST, 3 NECK, 4-10 left clavicle..thumb (5 SHOULDER_LEFT, 6 ELBOW_LEFT, 7 WRIST_LEFT, 9 HANDTIP_LEFT), 11-17 right (12 SHOULDER_RIGHT, 13 ELBOW_RIGHT, 14 WRIST_RIGHT, 16 HANDTIP_RIGHT), 18-21 left leg (18 HIP_LEFT), 22-25 right leg (22 HIP_RIGHT), 26 HEAD, 27 NOSE, 28-31 eyes/ears (29 EAR_LEFT, 31 EAR_RIGHT). The dataset paper's text states only "32 joints, 0-31, hierarchy flowing from the centre to the extremities (Fig. 6)"; Fig. 6 is an image and could not be read as text. (b) Data check on 40 random trials (11,857 frames): all 31 parent-child bone lengths are anatomically plausible and stable (CV 0.07-0.10; e.g. upper arm 266/271 mm, forearm 224/226 mm, thigh 387 mm, PELVIS->SPINE_NAVAL 172 mm); in the camera frame the SDK's *left* joints have larger x than the *right* joints in 99.4-99.8% of frames (shoulders +303 mm, hips +162 mm, ears +153 mm), as required if the operator faces the camera and left = operator's left; vertical order PELVIS < SPINE < NECK < HEAD and hips at pelvis height are correct. Mapping confirmed. Note: only the upper body is needed (legs score fixed by assumption); knees/ankles/feet have low confidence (0.67 for only 4-67%) and are not used.

## 6. Gate results
| Gate | Result |
|---|---|
| G1' data integrity | **PASS**: 217 npz; shapes, present counts and manifest consistent; 642,268 = present + absent |
| G5' scoring unit tests (RULA tables, components, hand-computed grand scores, end-to-end from synthetic skeletons, missing joint -> unscorable, never a default) | **PASS** (8 RULA tests) |
| G8' part 1: gravity unit tests (7 tests of section 5b, incl. sign discrimination) | **PASS** (7/7) |
| G8' part 2: per-camera tilt check at alpha = 17 | **FAIL** |

G8' per camera (median over trials of the per-trial median leading-segment trunk flexion; 87 of 111 and 106 of 106 trials had >= 5 valid leading frames):
| camera | trials (operators) | alpha 11 | **alpha 17** | alpha 23 | working-lean median at alpha 17 |
|---|---|---|---|---|---|
| 000099302712 | 111 (19) | -1.5 | **-7.5** | -13.5 | +7.5 |
| 000124702712 | 106 (22) | +13.2 | **+7.2** | +1.2 | +20.4 |
Both cameras are individually within +-10 degrees, but they differ by **14.68 degrees (limit 6)**. The same ~13 degree offset is in the working-posture median, so it is a camera/mounting effect, not a posture difference between operators. **Every operator used exactly one camera (19 on 000099302712, 22 on 000124702712), so camera is fully confounded with operator.** Lateral medians are +1 degree on both (earlier +5 to +9 from the first 10 trials was not reproduced on all trials).
Per the instruction to stop on a failed gate, scoring was not run. The proposal's own consequence for a failed camera (trunk unscorable for it) does not say which camera "fails" when the *difference* is the failing criterion, and applying it to both cameras makes every frame unscorable. I did not choose a remedy.

## 7. Coverage diagnostics that do not depend on gravity (src/02_joint_availability.py)
Joints needed for RULA (upper body; legs fixed by assumption). Operation frames only (action != 0). Percent of operation frames, confidence 0.67 primary, after the gap rule: pelvis 99.1, neck 99.4, head 99.3, shoulders 99.3/99.4, elbows 98.9/99.2, wrists 97.7/98.8, **hand tips 91.6 (L) / 94.3 (R)** (the weakest), hips 98.7/98.9, ears 98.1/98.2; present frames 99.38% (absent 0.62%).
Side availability (frame-weighted): bilateral 85.63%, left-only 4.40%, right-only 6.89%, neither side 3.09%; **camera 000099302712: bilateral 79.25%, unilateral 17.53%; camera 000124702712: bilateral 89.84%, unilateral 7.16%**. Sensitivity at confidence >= 0.33: bilateral 93.79%, neither 0.71%.
Operation instances with < 50% bilateral frames: 513 of 3,689 (13.9%) at 0.67; 369 (10.0%) at 0.33.
Joint-availability-conditional operator counts (coverage threshold 50%): **33 of 41 at 0.67; 37 of 41 at 0.33** (30%: 37 / 38; 70%: 27 / 36). Operators lacking an operation at 50%: 3 (2c), 13 (2b,3a,3b), 16 (2c), 20 (3c), 25 (1,2b,4), 35 (2c,3a), 36 (ten operations), 37 (1,3b). **These counts ignore the trunk/gravity term and are not eligibility determinations.**

## 8. Assumptions fixed in the Stage 2 code (not tuned on data; `src/ergo/config.py`; to be listed with the results)
Unobservable terms (locked s4): muscle use +1, force 0, wrist twist 1, legs 1 (operators stand), shoulder raised 0, arm supported 0, wrist radial/ulnar deviation 0 (not separable from joint positions). Thresholds RULA leaves qualitative: abduction / forearm out-to-side flag >= 30 degrees; neck and trunk twist and side-bend flag >= 15 degrees; wrist bend <= 5 degrees counts as neutral (1), 5-15 -> 2, >15 -> 3; trunk 0-20 flexion (and extension to 20) -> 2, 20-60 -> 3, > 60 -> 4, extension > 20 -> 3 (standing operator; RULA's score 1 is for seated support); forearm across-midline = wrist beyond the shoulder midpoint. Neck angle uses the SDK HEAD-NECK vector relative to the trunk axis; at quiet standing this reads about +10 degrees (anatomical offset of the SDK joint, not corrected). Gap rule and Savitzky-Golay (9 frames, order 2) as specified; runs shorter than 9 frames are left unsmoothed. REBA is not implemented in Stage 2 (secondary; conditional per v3 s5).

## 9. Files added (nothing existing removed)
`src/ergo/*.py`, `src/01_gravity_gate.py`, `src/02_joint_availability.py`, `tests/*`, `stage2/*` (reports/CSVs), `IMPLEMENTATION_LOG.md`, `METHODOLOGY_NOTES.md`; edited `src/00_download_skeletons.py` (ambiguous-frame handling, step 2). Storage: `data/` 219 MB; project total far below 15 GB.

## 10. Camera-calibration feasibility analysis (2026-11-19, after the G8' failure; user-requested; diagnostic only)
| Step | Action | Result |
|---|---|---|
| 10.1 | `python -I -X utf8 src/03_calibration_feasibility.py` (reads npz/labels only; the original measurements are untouched; reads ~12 s) -> `stage2/calibration_feasibility_report.txt`, `stage2/calibration_by_trial.csv`, `stage2/calibration_feasibility.json` | Completed; see METHODOLOGY_NOTES section 7 for the proposed method. |
| 10.2 | Display bug in the first run (both camera serials print as "2712") | Fixed by using a 5-character camera label. |
| 10.3 | **Decision change (mine, logged):** first run used the pooled trial median (+3.84) as the anchor theta0; I judged it composition-dependent (66 vs 106 usable trials) and switched the primary anchor to the equal-weight mean of the two camera medians (-0.17). Done before any approval and before any scoring; both values are reported. | Needs your review. |
| 10.4 | Added after the first run: leg-axis bootstrap CI, standing-vs-working correlation, RULA comparisons against the camera-specific correction, camera gap in mean RULA | In the report. |
Not started: full scoring, eligibility, DP, SimPy. No proposal version created. Gate G8' remains FAILED (the corrected check would be circular). The 41-trial RULA sample is a score-change count only and was not saved as analysis data.
