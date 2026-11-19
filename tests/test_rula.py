import numpy as np, sys, os, itertools
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src")); sys.path.insert(0, os.path.dirname(__file__))
from ergo import rula, angles, gravity, config as C
from synth import skeleton, sensor_frame


def run(Pw, trunk_abs_ok=True, alpha=17.0):
    """world skeleton -> sensor frame -> world (full chain as in the pipeline) -> angles -> scores"""
    Pc = sensor_frame(Pw, alpha)[None]
    ang = angles.compute(gravity.to_world(Pc, alpha))
    return ang, rula.score_frames(ang, trunk_abs_ok)


# ---------- tables ----------
def test_table_spot_values():
    A, B, Cc = rula.TABLE_A, rula.TABLE_B, rula.TABLE_C
    assert A[1, 1, 1, 1] == 1 and A[1, 1, 1, 2] == 2 and A[3, 2, 3, 1] == 4 and A[4, 3, 4, 2] == 6 and A[5, 3, 4, 2] == 8
    assert A[6, 1, 4, 2] == 9 and A[6, 3, 1, 1] == 9 and A[2, 1, 3, 2] == 4
    assert B[1, 1, 1] == 1 and B[1, 1, 2] == 3 and B[3, 3, 1] == 4 and B[4, 6, 2] == 8 and B[6, 6, 2] == 9 and B[2, 5, 2] == 7
    assert Cc[1, 1] == 1 and Cc[1, 7] == 5 and Cc[5, 6] == 7 and Cc[8, 7] == 7 and Cc[3, 7] == 6 and Cc[4, 5] == 5 and Cc[2, 1] == 2


def test_table_complete_and_monotone():
    A, B, Cc = rula.TABLE_A, rula.TABLE_B, rula.TABLE_C
    assert (A[1:7, 1:4, 1:5, 1:3] >= 1).all() and (B[1:7, 1:7, 1:3] >= 1).all() and (Cc[1:9, 1:8] >= 1).all()
    for arr in (A[1:7, 1:4, 1:5, 1:3], B[1:7, 1:7, 1:3], Cc[1:9, 1:8]):
        for ax in range(arr.ndim):
            assert (np.diff(arr, axis=ax) >= 0).all(), "table not monotone along axis %d (transcription error?)" % ax


# ---------- component scoring (hand-derived from the published sheets) ----------
def test_components():
    f = np.array([-30.0, 0, 20, 21, 45, 46, 90, 91])
    assert list(rula.upper_arm(f, np.zeros(8))) == [2, 1, 1, 2, 2, 3, 3, 4]
    assert list(rula.upper_arm(np.array([10.0]), np.array([30.0]))) == [2]           # +1 abducted
    assert list(rula.lower_arm(np.array([59.0, 60, 100, 101]), np.zeros(4))) == [2, 1, 1, 2]
    assert list(rula.lower_arm(np.array([90.0]), np.array([1.0]))) == [2]            # +1 across midline / out to side
    assert list(rula.wrist(np.array([0.0, 5, 6, 15, 16]))) == [1, 1, 2, 2, 3]
    assert list(rula.neck(np.array([-1.0, 0, 10, 11, 20, 21]), np.zeros(6), np.zeros(6))) == [4, 1, 1, 2, 2, 3]
    assert list(rula.neck(np.array([5.0]), np.array([15.0]), np.array([0.0]))) == [2]
    assert list(rula.neck(np.array([5.0]), np.array([15.0]), np.array([-20.0]))) == [3]
    assert list(rula.trunk(np.array([0.0, 20, 21, 60, 61, -25]), np.zeros(6), np.zeros(6), True)) == [2, 2, 3, 3, 4, 3]
    assert list(rula.trunk(np.array([10.0]), np.array([0.0]), np.array([20.0]), True)) == [3]
    assert list(rula.trunk(np.array([10.0]), np.array([0.0]), np.array([0.0]), False)) == [0]   # gate G8 failure -> unscorable
    n = np.array([np.nan])
    assert rula.upper_arm(n, n)[0] == 0 and rula.wrist(n)[0] == 0 and rula.neck(n, n, n)[0] == 0


def test_grand_hand_computed():
    one = lambda *x: [np.array([v]) for v in x]
    # A=TableA[1][1][2][1]=2 (+1 muscle)=3 ; B=TableB[1][2][1]=2 (+1)=3 ; C[3][3]=3
    assert rula.grand(*one(1, 1, 2, 1, 2))[0] == 3
    # A=TableA[3][2][3][1]=4 (+1)=5 ; B=TableB[3][3][1]=4 (+1)=5 ; C[5][5]=6
    assert rula.grand(*one(3, 2, 3, 3, 3))[0] == 6
    # A=TableA[4][2][3][1]=4 (+1)=5 ; B=TableB[3][4][1]=5 (+1)=6 ; C[5][6]=7
    assert rula.grand(*one(4, 2, 3, 3, 4))[0] == 7
    # A=TableA[6][3][4][1]=9 (+1)=10 -> capped 8 ; B=TableB[6][6][1]=8 (+1)=9 -> capped 7 ; C[8][7]=7
    assert rula.grand(*one(6, 3, 4, 6, 6))[0] == 7
    # any unscorable component -> 0, never a default
    assert rula.grand(*one(1, 0, 2, 1, 2))[0] == 0 and rula.grand(*one(1, 1, 2, 0, 2))[0] == 0


# ---------- end to end from synthetic skeletons (sensor frame -> gravity correction -> angles -> RULA) ----------
def test_angles_recovered():
    for phi, neck, psi, eps, delta in itertools.product((0, 20, 45), (5, 25), (0, 30, 100, -30), (45, 90, 120), (0, 20)):
        Pw = skeleton(phi=phi, neck=neck, arms={"L": dict(ua=psi, eps=eps, delta=delta), "R": dict(ua=psi, eps=eps, delta=delta)})
        ang, _ = run(Pw)
        assert abs(ang["trunk_flex"][0] - phi) < 1e-6 and abs(ang["trunk_lat"][0]) < 1e-6
        assert abs(ang["neck_flex"][0] - neck) < 1e-6 and abs(ang["neck_lat"][0]) < 1e-6
        for s in "LR":
            assert abs(ang["ua_flex_" + s][0] - psi) < 1e-6 and abs(ang["la_flex_" + s][0] - eps) < 1e-6
            assert abs(ang["wrist_bend_" + s][0] - delta) < 1e-6 and abs(ang["ua_abd_" + s][0]) < 1e-6
        assert abs(ang["trunk_twist"][0]) < 1e-6 and abs(ang["neck_twist"][0]) < 1e-6


def test_left_right_and_twist_lateral_abduction():
    Pw = skeleton(arms={"L": dict(ua=90), "R": dict(ua=0, eps=0)})     # left arm raised forward, right hanging
    ang, _ = run(Pw)
    assert abs(ang["ua_flex_L"][0] - 90) < 1e-6 and abs(ang["ua_flex_R"][0]) < 1e-6
    Pw = skeleton(arms={"L": dict(ua=0, abd=40, eps=0), "R": dict(ua=0, abd=40, eps=0)})
    ang, _ = run(Pw)
    assert abs(ang["ua_abd_L"][0] - 40) < 1e-6 and abs(ang["ua_abd_R"][0] - 40) < 1e-6      # outward positive on both sides
    ang, _ = run(skeleton(neck_yaw=25, trunk_yaw=-30)); assert abs(ang["neck_twist"][0] - 25) < 1e-6 and abs(ang["trunk_twist"][0] + 30) < 1e-6
    ang, _ = run(skeleton(neck=0, neck_lat=20)); assert abs(ang["neck_lat"][0] - 20) < 1e-6
    ang, _ = run(skeleton(arms={"L": dict(ua=0, eps=90), "R": dict(ua=0, eps=90)}))
    assert ang["fa_flag_L"][0] == 0 and ang["fa_flag_R"][0] == 0          # forearms straight ahead: no midline / side flag


def test_pipeline_scores_match_hand_computation():
    # case 1: upright, neck 5, ua 0, elbow 90, wrist 10  -> 3  (see test_grand_hand_computed)
    _, s = run(skeleton(phi=0, neck=5, arms={k: dict(ua=0, eps=90, delta=10) for k in "LR"}))
    assert s["L"][0] == 3 and s["R"][0] == 3 and s["trunk"][0] == 2 and s["neck"][0] == 1 and s["wr_L"][0] == 2
    # case 2: trunk 30, neck 25, ua 60, elbow 45, wrist 20 -> 6
    _, s = run(skeleton(phi=30, neck=25, arms={k: dict(ua=60, eps=45, delta=20) for k in "LR"}))
    assert (s["ua_L"][0], s["la_L"][0], s["wr_L"][0], s["neck"][0], s["trunk"][0]) == (3, 2, 3, 3, 3) and s["L"][0] == 6
    # case 3: trunk 70, neck 25, ua 100, elbow 120, wrist 20 -> 7
    _, s = run(skeleton(phi=70, neck=25, arms={k: dict(ua=100, eps=120, delta=20) for k in "LR"}))
    assert (s["ua_L"][0], s["la_L"][0], s["trunk"][0]) == (4, 2, 4) and s["L"][0] == 7


def test_sides_independent_and_missing_never_defaulted():
    Pw = skeleton(arms={"L": dict(ua=60, eps=45, delta=20), "R": dict(ua=0, eps=90, delta=10)})
    _, s = run(Pw)
    assert s["L"][0] != s["R"][0] and s["L"][0] > 0 and s["R"][0] > 0
    P2 = Pw.copy(); P2[C.WRIST["L"]] = np.nan                       # left wrist missing
    _, s2 = run(P2)
    assert s2["L"][0] == 0 and s2["R"][0] == s["R"][0]              # left unscorable (0), right unchanged
    P3 = Pw.copy(); P3[C.HEAD] = np.nan                             # head missing -> shared group B unscorable -> both sides
    _, s3 = run(P3)
    assert s3["L"][0] == 0 and s3["R"][0] == 0
    _, s4 = run(Pw, trunk_abs_ok=False)                             # camera failed G8 -> trunk unscorable -> both sides 0
    assert s4["L"][0] == 0 and s4["R"][0] == 0 and s4["neck"][0] > 0
