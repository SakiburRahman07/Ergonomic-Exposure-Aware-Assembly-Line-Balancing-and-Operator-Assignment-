"""All Stage-2 parameters in one place. Values marked ASSUMPTION are documented in IMPLEMENTATION_LOG.md and are
NOT tuned on the data; they are parameters so that sensitivities can be run later without code changes."""
ALPHA_DEG = 17.0            # camera pitch (dataset paper Fig. 2b); sensitivities {11, 23}
CONF_PRIMARY = 2            # confidence code 2 = 0.67 (primary); 1 = 0.33 (sensitivity)
MAX_GAP = 5                 # frames, gap rule (locked proposal s4)
SG_WINDOW = 9               # ~0.3 s at 30 fps (odd), polyorder 2
SG_POLY = 2
FPS = 30
# ---- assumptions for terms RULA needs but a skeleton cannot observe (never used for missing joints) ----
MUSCLE_USE = 1             # posture repetitive (>=4/min)  (locked s4)
FORCE_LOAD = 0             # light parts                   (locked s4)
WRIST_TWIST = 1            # not observable                (locked s4)
LEGS = 1                   # operators stand, feet supported (HA4M paper: 'perform the assembly task standing')
SHOULDER_RAISED = 0        # ASSUMPTION: not observable
ARM_SUPPORTED = 0          # ASSUMPTION: not observable (no leaning/support credit)
WRIST_DEVIATION = 0        # ASSUMPTION: radial/ulnar deviation not separable without hand orientation
# ---- geometric thresholds RULA leaves qualitative (ASSUMPTIONS, logged; sensitivity later) ----
ABD_DEG = 30.0             # upper-arm abduction and forearm 'out to side' flag
ADJ_DEG = 15.0             # neck/trunk twist and side-bend flag
WRIST_NEUTRAL_DEG = 5.0    # wrist bend <= this counts as neutral (score 1); 5-15 -> 2; >15 -> 3
# ---- joints (Azure Kinect body-tracking SDK order; verified in stage2/joint_map_check_report.txt) ----
PELVIS, SPINE_NAVAL, SPINE_CHEST, NECK = 0, 1, 2, 3
SHOULDER = {"L": 5, "R": 12}; ELBOW = {"L": 6, "R": 13}; WRIST = {"L": 7, "R": 14}; HANDTIP = {"L": 9, "R": 16}
HIP = {"L": 18, "R": 22}; HEAD = 26; EAR = {"L": 29, "R": 31}
NEEDED_JOINTS = sorted({PELVIS, NECK, HEAD, *SHOULDER.values(), *ELBOW.values(), *WRIST.values(), *HANDTIP.values(),
                        *HIP.values(), *EAR.values()})
