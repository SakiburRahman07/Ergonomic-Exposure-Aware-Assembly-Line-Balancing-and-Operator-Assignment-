"""Camera-calibration FEASIBILITY analysis (diagnostic only; not Stage 2 scoring, no eligibility, no optimization).
Run: python -I -X utf8 src/03_calibration_feasibility.py
Inputs : data/skeleton_npz (never modified), stage0/labels, data/skeleton_manifest.jsonl
Outputs: stage2/calibration_feasibility_report.txt, stage2/calibration_by_trial.csv, stage2/calibration_feasibility.json

Definitions (exact):
  flex17(f)      trunk flexion of frame f, world frame, alpha = 17 (atan2(v_z, v_y), v = neck - pelvis), after the standard confidence
                 mask + gap rule + Savitzky-Golay of PELVIS and NECK.
  Rotation about x by (alpha' - 17) shifts flexion EXACTLY:  flexion(alpha') = flex17 - (alpha' - 17).
  standing frames: frames BEFORE the first operation label (leading "don't care" segment); working frames are NEVER used to calibrate.
  b_t            = median of flex17 over valid standing frames of trial t, defined iff >= N_MIN valid standing frames (N_MIN = 15 = 0.5 s).
  m_c            = median over trials t of camera c of b_t        (robust location; the trial is the unit)
  theta0         = common reference value of standing flexion (anchor).  Not identifiable from data (a common offset to both cameras
                   is invisible); primary anchor = pooled median of all trial baselines at the documented alpha = 17.
  camera-specific correction:  flex_corr = flex17 - (m_c - theta0)   <=>   alpha_c = 17 + (m_c - theta0)
  per-trial baseline correction: flex_corr = flex17 - (b_t - theta0) (trials without a baseline fall back to the camera correction)
"""
import csv, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ergo import config as C, gravity, labels as L, preprocess as pp, angles, rula

ROOT = "E:/ieom"
N_MIN = 15
B = 10000
rng = np.random.default_rng(0)
rep = []
P = lambda *a: rep.append(" ".join(str(x) for x in a))
man = {}
for l in open(ROOT + "/data/skeleton_manifest.jsonl"):
    d = json.loads(l)
    if d.get("status") == "ok":
        man[d["trial"]] = d
trials = L.trial_ids()
cams = sorted({man[t]["cam"] for t in trials})
SC = lambda c: c[4:9]          # 99302 / 12470  (the serials end in the same 2712)
TRUNK = [C.PELVIS, C.NECK]
LEG = [C.HIP["L"], C.HIP["R"], 19, 23]       # hips + knees (SDK-predicted when occluded)

# ------------------------------------------------------------------ per-trial extraction
T = {}
work_flex = {}
for t in trials:
    z = np.load("%s/data/skeleton_npz/%s.npz" % (ROOT, t))
    a, _ = L.read_labels(t)
    first_op = int(np.argmax(a > 0))
    raw = pp.valid_mask(z["conf"], z["present"], z["pos"], C.CONF_PRIMARY)
    pos2, v2, _ = pp.interpolate_and_smooth(z["pos"], raw, z["present"], TRUNK)
    W = gravity.to_world(pos2, C.ALPHA_DEG)
    fl, la = gravity.trunk_flex_lat_deg(W[:, C.NECK], W[:, C.PELVIS])
    ok = v2[:, C.PELVIS] & v2[:, C.NECK]
    lead = np.zeros(len(a), bool); lead[:first_op] = True
    ms = ok & lead; mw = ok & (a > 0)
    n_lead_valid = int(ms.sum())
    # leg-axis corroboration (independent gravity reference; hip->knee is ~vertical when standing); knee positions are SDK-predicted when occluded
    rawl = pp.valid_mask(z["conf"], z["present"], z["pos"], 1)
    pl, vl, _ = pp.interpolate_and_smooth(z["pos"], rawl, z["present"], LEG)
    Wl = gravity.to_world(pl, C.ALPHA_DEG)
    legf = []
    for h, k in ((C.HIP["L"], 19), (C.HIP["R"], 23)):
        f_, _ = gravity.trunk_flex_lat_deg(Wl[:, h], Wl[:, k])          # vector knee->hip (points up)
        m = lead & vl[:, h] & vl[:, k]
        legf.append(float(np.median(f_[m])) if m.sum() >= N_MIN else np.nan)
    h1 = ms & (np.arange(len(a)) < first_op / 2); h2 = ms & (np.arange(len(a)) >= first_op / 2)
    fvals = fl[ms]
    T[t] = dict(trial=t, operator=L.operator_of(t), camera=man[t]["cam"], idx=int(t[-3:]), n_lead_label=first_op, n_lead_valid=n_lead_valid,
                base=float(np.median(fvals)) if n_lead_valid >= 1 else np.nan, lead_sd=float(fvals.std()) if n_lead_valid >= 2 else np.nan,
                half1=float(np.median(fl[h1])) if h1.sum() >= 3 else np.nan, half2=float(np.median(fl[h2])) if h2.sum() >= 3 else np.nan,
                lead_lat=float(np.median(la[ms])) if n_lead_valid >= 1 else np.nan, leg_axis=float(np.nanmean(legf)) if not np.all(np.isnan(legf)) else np.nan,
                work_n=int(mw.sum()), work_med=float(np.median(fl[mw])))
    work_flex[t] = fl[mw].astype(np.float32)
for t in trials:
    T[t]["usable"] = T[t]["n_lead_valid"] >= N_MIN

camt = {c: [T[t] for t in trials if T[t]["camera"] == c] for c in cams}
q = lambda x, p: float(np.percentile(x, p))


def desc(x):
    x = np.asarray(x, float)
    return "n=%3d median %+6.2f IQR [%+6.2f, %+6.2f] (width %.2f) SD %.2f MAD*1.4826 %.2f min %+.1f max %+.1f" % (
        len(x), np.median(x), q(x, 25), q(x, 75), q(x, 75) - q(x, 25), x.std(ddof=1), 1.4826 * np.median(np.abs(x - np.median(x))), x.min(), x.max())


# ------------------------------------------------------------------ (1) + (4) distribution of standing trunk flexion, usable data
P("=== (1)/(4) STANDING (pre-operation) trunk flexion at nominal alpha = 17, per camera; trial = unit; baseline needs >= %d valid frames ===" % N_MIN)
for c in cams:
    rr = camt[c]
    P("camera %s: trials %d, operators %d" % (c, len(rr), len({r["operator"] for r in rr})))
    nl = np.array([r["n_lead_valid"] for r in rr])
    P("   valid standing frames per trial: median %.0f, IQR [%.0f, %.0f], min %d, max %d (30 fps; 15 frames = 0.5 s)" % (np.median(nl), q(nl, 25), q(nl, 75), nl.min(), nl.max()))
    for nm in (5, 15, 30):
        P("   trials with >= %2d valid standing frames: %3d of %d" % (nm, int((nl >= nm).sum()), len(rr)))
    P("   trials with NO leading segment in the labels: %d ; with a leading segment but < %d valid frames: %d" % (
        sum(r["n_lead_label"] == 0 for r in rr), N_MIN, sum((r["n_lead_label"] > 0) and not r["usable"] for r in rr)))
    P("   trial baselines b_t (usable trials): " + desc([r["base"] for r in rr if r["usable"]]))
    P("   per-trial within-segment SD of flexion: median %.2f deg (frames inside a standing segment are stable)" % np.nanmedian([r["lead_sd"] for r in rr if r["usable"]]))
unus = [r["trial"] + "(%s,%d)" % (SC(r["camera"]), r["n_lead_valid"]) for t in trials for r in [T[t]] if not r["usable"]]
P("trials WITHOUT sufficient calibration data (%d): %s" % (len(unus), " ".join(unus)))
ops_no = {}
for r in T.values():
    ops_no.setdefault(r["operator"], [0, 0])
    ops_no[r["operator"]][0] += 1; ops_no[r["operator"]][1] += (not r["usable"])
P("operators with NO usable baseline trial at all: %s" % ([u for u, (n, k) in ops_no.items() if n == k] or "none"))

# ------------------------------------------------------------------ (2) estimator
use = {c: np.array([r["base"] for r in camt[c] if r["usable"]]) for c in cams}
m = {c: float(np.median(use[c])) for c in cams}
allb = np.concatenate([use[c] for c in cams])
theta_pool = float(np.median(allb))
theta_mean_cam = float(np.mean([m[c] for c in cams]))
P("\n=== (2) camera-specific estimate (robust: median of trial medians) ===")
for c in cams:
    P("camera %s: m_c = %+.2f deg" % (c, m[c]))
P("anchor candidates theta0: pooled trial median %+.2f ; mean of the two camera medians %+.2f ; vertical 0.00. (a COMMON offset is not identifiable from the data)" % (theta_pool, theta_mean_cam))
THETA = theta_mean_cam      # primary anchor: equal-weight mean of the camera medians (pooled-trial median depends on how many usable trials each camera has: 66 vs 106)
shift = {c: m[c] - THETA for c in cams}
for c in cams:
    P("   primary (theta0 = mean of camera medians %+.2f): flexion correction = -(%+.2f) deg  =>  alpha_c = 17 + %+.2f = %.2f deg   [anchor 0: alpha_c = %.2f]" % (
        THETA, shift[c], shift[c], 17 + shift[c], 17 + m[c]))
P("   (pooled-trial-median anchor would be %+.2f; it is composition-dependent and is NOT used)" % theta_pool)
diff_raw = m[cams[1]] - m[cams[0]]
P("   between-camera difference of medians at alpha=17: %+.2f deg (%s minus %s)" % (diff_raw, cams[1], cams[0]))

# ------------------------------------------------------------------ (3) uncertainty: trial-level and operator-level resampling
P("\n=== (3) uncertainty: bootstrap over TRIALS within camera (B=%d) and, because trials of one operator are correlated, over OPERATORS (cluster) ===" % B)
res = {}
for lab_, ids in (("trial-level", None), ("operator-level (cluster)", True)):
    bs = {c: np.empty(B) for c in cams}
    for c in cams:
        rr = [r for r in camt[c] if r["usable"]]
        if ids is None:
            x = np.array([r["base"] for r in rr])
            for b in range(B):
                bs[c][b] = np.median(x[rng.integers(0, len(x), len(x))])
        else:
            byop = {}
            for r in rr:
                byop.setdefault(r["operator"], []).append(r["base"])
            keys = list(byop)
            for b in range(B):
                pick = rng.integers(0, len(keys), len(keys))
                bs[c][b] = np.median(np.concatenate([byop[keys[i]] for i in pick]))
    d = bs[cams[1]] - bs[cams[0]]
    res[lab_] = {c: [float(np.percentile(bs[c], 2.5)), float(np.percentile(bs[c], 97.5))] for c in cams}
    res[lab_]["diff"] = [float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))]
    for c in cams:
        P("   %-26s camera %s: m_c %+.2f  95%% CI [%+.2f, %+.2f]  (SE %.2f)  =>  alpha_c CI [%.2f, %.2f]" % (lab_, c, m[c], *res[lab_][c], bs[c].std(), 17 + res[lab_][c][0] - THETA, 17 + res[lab_][c][1] - THETA))
    P("   %-26s difference %+.2f deg  95%% CI [%+.2f, %+.2f]" % (lab_, diff_raw, *res[lab_]["diff"]))
# within / between operator structure
P("   variance structure of trial baselines (usable trials): ")
for c in cams:
    byop = {}
    for r in camt[c]:
        if r["usable"]:
            byop.setdefault(r["operator"], []).append(r["base"])
    within = np.sqrt(np.mean([np.var(v, ddof=1) for v in byop.values() if len(v) > 1]))
    between = np.std([np.mean(v) for v in byop.values()], ddof=1)
    P("      camera %s: within-operator SD %.2f deg, SD of operator means %.2f deg (operators %d); baseline vs trial index (Spearman) %.2f" % (
        c, within, between, len(byop), float(np.corrcoef(np.argsort(np.argsort([r['idx'] for r in camt[c] if r['usable']])), np.argsort(np.argsort([r['base'] for r in camt[c] if r['usable']])))[0, 1])))
hh = [(r["half1"], r["half2"]) for r in T.values() if r["usable"] and np.isfinite(r["half1"]) and np.isfinite(r["half2"])]
P("   drift inside a standing segment (2nd half minus 1st half, %d trials): median %+.2f deg, IQR [%+.2f, %+.2f]" % (len(hh), np.median([b - a for a, b in hh]), q([b - a for a, b in hh], 25), q([b - a for a, b in hh], 75)))

P("   standing baseline vs working-posture median across trials (usable trials; shows how much of between-trial working lean is shared with the standing baseline):")
for c in cams:
    rr = [r for r in camt[c] if r["usable"]]
    x = np.array([r["base"] for r in rr]); y = np.array([r["work_med"] for r in rr])
    xd = np.array([r["base"] - np.mean([q_["base"] for q_ in rr if q_["operator"] == r["operator"]]) for r in rr])
    yd = np.array([r["work_med"] - np.mean([q_["work_med"] for q_ in rr if q_["operator"] == r["operator"]]) for r in rr])
    P("      camera %s: Pearson r = %+.2f across trials; within-operator (operator means removed) r = %+.2f" % (c, np.corrcoef(x, y)[0, 1], np.corrcoef(xd, yd)[0, 1]))
P("   usable baseline trials per operator (min / median / max): " + "; ".join("camera %s: %d / %.0f / %d (operators with exactly 1: %d)" % (SC(c),
  *[f(list({o: sum(1 for r in camt[c] if r["usable"] and r["operator"] == o) for o in {r["operator"] for r in camt[c]}}.values())) for f in (min, np.median, max)],
  sum(1 for o in {r["operator"] for r in camt[c]} if sum(1 for r in camt[c] if r["usable"] and r["operator"] == o) == 1)) for c in cams))

# ------------------------------------------------------------------ independent corroboration (leg axis; diagnostic only, NOT used for calibration)
P("\n=== independent gravity reference (NOT used to calibrate): standing leg axis hip->knee, alpha = 17, confidence >= 0.33 (knees are model-predicted when hidden by the table) ===")
lg = {}
for c in cams:
    v = np.array([r["leg_axis"] for r in camt[c] if np.isfinite(r["leg_axis"])])
    lg[c] = v
    P("   camera %s: %s" % (c, desc(v)))
dl = float(np.median(lg[cams[1]]) - np.median(lg[cams[0]]))
bl = np.array([np.median(rng.choice(lg[cams[1]], len(lg[cams[1]]))) - np.median(rng.choice(lg[cams[0]], len(lg[cams[0]]))) for _ in range(B)])
P("   trial-level bootstrap 95%% CI of the leg-axis difference: [%+.2f, %+.2f] (consistent with the trunk difference %+.2f if it contains it; excludes 0 if the lower bound > 0)" % (np.percentile(bl, 2.5), np.percentile(bl, 97.5), diff_raw))
P("   between-camera difference of leg-axis medians: %+.2f deg  (trunk-axis difference: %+.2f deg). Same sign and similar size => the offset is in the camera pitch, not only in how people stand;" % (dl, diff_raw))
P("   this corroborates but does NOT prove a purely technical cause (camera is confounded with operator and laboratory).")

# ------------------------------------------------------------------ (5) apply correction: remaining difference
def trial_shift(r, mode, theta=THETA, mshift=None):
    ms_ = m if mshift is None else mshift
    if mode == "global":
        return 0.0
    if mode == "camera":
        return ms_[r["camera"]] - theta
    if mode == "trial":
        return (r["base"] - theta) if r["usable"] else (ms_[r["camera"]] - theta)
    raise ValueError(mode)


P("\n=== (5)/(6) trunk-flexion distributions under the three corrections ===")
P("   STANDING frames (used for calibration => the camera/trial rows are zero by construction; shown for completeness):")
for mode in ("global", "camera", "trial"):
    row = []
    for c in cams:
        v = [r["base"] - trial_shift(r, mode) for r in camt[c] if r["usable"]]
        row.append("camera %s median %+.2f" % (SC(c), np.median(v)))
    P("      %-8s %s ; difference %+.2f" % (mode, " | ".join(row), np.median([r["base"] - trial_shift(r, mode) for r in camt[cams[1]] if r["usable"]]) - np.median([r["base"] - trial_shift(r, mode) for r in camt[cams[0]] if r["usable"]])))
P("   WORKING frames (OUT-OF-SAMPLE check: never used for calibration). Pooled frames per camera; per-trial medians; difference between cameras:")
outsample = {}
for mode in ("global", "camera", "trial"):
    P("      correction = %s" % mode)
    meds = {}
    for c in cams:
        fr = np.concatenate([work_flex[r["trial"]] - trial_shift(r, mode) for r in camt[c]])
        tm = np.array([r["work_med"] - trial_shift(r, mode) for r in camt[c]])
        meds[c] = float(np.median(tm))
        P("         camera %s: pooled frames n=%d median %+6.2f IQR [%+6.2f, %+6.2f] p5 %+6.1f p95 %+6.1f | trial medians: %s" % (
            c, len(fr), np.median(fr), q(fr, 25), q(fr, 75), q(fr, 5), q(fr, 95), desc(tm)))
    outsample[mode] = meds[cams[1]] - meds[cams[0]]
    P("         => between-camera difference of per-trial working-flexion medians: %+.2f deg" % outsample[mode])
allw = lambda mode: np.concatenate([work_flex[t] - trial_shift(T[t], mode) for t in trials])
for mode in ("global", "camera", "trial"):
    x = allw(mode)
    P("   all 217 trials pooled, %-6s: median %+6.2f IQR [%+6.2f, %+6.2f] p5 %+6.1f p95 %+6.1f ; share of working frames with flexion > 20 deg (RULA trunk 3): %.1f%%, > 60: %.2f%%" % (
        mode, np.median(x), q(x, 25), q(x, 75), q(x, 5), q(x, 95), 100 * (x > 20).mean(), 100 * (x > 60).mean()))

# ------------------------------------------------------------------ (8) stability
P("\n=== (8) stability ===")
def med_by(rr):
    return {c: float(np.median([r["base"] for r in rr if r["usable"] and r["camera"] == c])) for c in cams}
us = [r for r in T.values() if r["usable"]]
loo = []
for i in range(len(us)):
    mm = med_by(us[:i] + us[i + 1:])
    loo.append((mm[cams[1]] - mm[cams[0]], us[i]["trial"], mm))
dv = np.array([x[0] for x in loo])
P("leave-one-TRIAL-out: difference of camera medians ranges %+.2f .. %+.2f (full-sample %+.2f); max change of any camera median %.2f deg" % (
    dv.min(), dv.max(), diff_raw, max(max(abs(x[2][c] - m[c]) for c in cams) for x in loo)))
ops = sorted({r["operator"] for r in us})
loo_o = []
for u in ops:
    mm = med_by([r for r in us if r["operator"] != u])
    loo_o.append((mm[cams[1]] - mm[cams[0]], u, mm))
dvo = np.array([x[0] for x in loo_o])
P("leave-one-OPERATOR-out: difference ranges %+.2f .. %+.2f; max change of any camera median %.2f deg; most influential operators: %s" % (
    dvo.min(), dvo.max(), max(max(abs(x[2][c] - m[c]) for c in cams) for x in loo_o),
    sorted([(x[1], round(x[0] - diff_raw, 2)) for x in loo_o], key=lambda y: -abs(y[1]))[:3]))
P("alternative estimators / settings (difference of camera locations at alpha=17, m_%s - m_%s):" % (SC(cams[1]), SC(cams[0])))
from scipy import stats as _st
for lab_, fn in (("median of trial baselines (primary)", np.median), ("20% trimmed mean", lambda v: _st.trim_mean(v, 0.2)), ("mean", np.mean)):
    P("   %-38s %+.2f   (camera locations %s)" % (lab_, fn([r["base"] for r in us if r["camera"] == cams[1]]) - fn([r["base"] for r in us if r["camera"] == cams[0]]),
      ", ".join("%+.2f" % fn([r["base"] for r in us if r["camera"] == c]) for c in cams)))
opm = {c: np.median([np.mean([r["base"] for r in us if r["operator"] == u]) for u in {r["operator"] for r in us if r["camera"] == c}]) for c in cams}
P("   %-38s %+.2f   (camera locations %s)" % ("median of operator means", opm[cams[1]] - opm[cams[0]], ", ".join("%+.2f" % opm[c] for c in cams)))
for nm in (5, 15, 30):
    bb = {c: np.median([r["base"] for r in T.values() if r["camera"] == c and r["n_lead_valid"] >= nm]) for c in cams}
    P("   min valid standing frames %2d: trials used %d ; difference %+.2f" % (nm, sum(r["n_lead_valid"] >= nm for r in T.values()), bb[cams[1]] - bb[cams[0]]))
fh = {c: np.median([r["half1"] for r in us if r["camera"] == c and np.isfinite(r["half1"])]) for c in cams}
sh = {c: np.median([r["half2"] for r in us if r["camera"] == c and np.isfinite(r["half2"])]) for c in cams}
P("   first half of standing segment only: difference %+.2f ; second half only: %+.2f" % (fh[cams[1]] - fh[cams[0]], sh[cams[1]] - sh[cams[0]]))

# ------------------------------------------------------------------ (7) effect on RULA on a small representative sample
P("\n=== (7) effect on RULA on a SMALL SAMPLE (diagnostic; one trial per operator, seed 0; the posture pipeline of Stage 2 is used only to count score changes) ===")
by = {}
for t in trials:
    by.setdefault(L.operator_of(t), []).append(t)
srng = np.random.default_rng(0)
sample = [by[u][int(srng.integers(0, len(by[u])))] for u in sorted(by)]
level = lambda g: np.select([g <= 2, g <= 4, g <= 6], [1, 2, 3], 4)
variants = {"global alpha=17 (reference)": ("global", 0.0), "camera-specific": ("camera", 0.0), "per-trial baseline": ("trial", 0.0),
            "camera-specific, anchor +5 deg": ("camera", -5.0), "camera-specific, anchor -5 deg": ("camera", 5.0)}
acc = {k: {c: dict(n=0, chg=0, lvl=0, trk=0, absd=0.0, sumr=0.0) for c in cams + ["all"]} for k in variants}
acc2 = {k: {c: dict(n=0, chg=0, lvl=0) for c in cams + ["all"]} for k in variants}
for t in sample:
    z = np.load("%s/data/skeleton_npz/%s.npz" % (ROOT, t))
    a, _ = L.read_labels(t)
    raw = pp.valid_mask(z["conf"], z["present"], z["pos"], C.CONF_PRIMARY)
    pos2, v2, _ = pp.interpolate_and_smooth(z["pos"], raw, z["present"], C.NEEDED_JOINTS)
    r_ = T[t]
    out = {}
    for k, (mode, dtheta) in variants.items():
        sh_ = trial_shift(r_, mode, theta=THETA + dtheta)
        W = gravity.to_world(pos2, 17.0 + sh_)
        ang = angles.compute(W)
        sc = rula.score_frames(ang, True)
        bil = (sc["L"] > 0) & (sc["R"] > 0) & (a > 0)
        out[k] = (np.maximum(sc["L"], sc["R"]), sc["trunk"], bil)
    ref = out["global alpha=17 (reference)"]
    ref2 = out["camera-specific"]
    for k in variants:
        g, tr, bil = out[k]
        m2 = bil & ref2[2]
        for key in (r_["camera"], "all"):
            acc2[k][key]["n"] += int(m2.sum()); acc2[k][key]["chg"] += int((g[m2] != ref2[0][m2]).sum()); acc2[k][key]["lvl"] += int((level(g[m2]) != level(ref2[0][m2])).sum())
        m_ = bil & ref[2]
        for key in (r_["camera"], "all"):
            A_ = acc[k][key]
            A_["n"] += int(m_.sum()); A_["chg"] += int((g[m_] != ref[0][m_]).sum()); A_["lvl"] += int((level(g[m_]) != level(ref[0][m_])).sum())
            A_["trk"] += int((tr[m_] != ref[1][m_]).sum()); A_["absd"] += float(np.abs(g[m_].astype(int) - ref[0][m_].astype(int)).sum()); A_["sumr"] += float(g[m_].sum())
P("sample: %d trials (%s on %s, %s on %s); bilateral operation frames compared per variant (frames scorable under both)" % (
    len(sample), sum(T[t]["camera"] == cams[0] for t in sample), SC(cams[0]), sum(T[t]["camera"] == cams[1] for t in sample), SC(cams[1])))
P("%-34s %-8s %9s %12s %14s %14s %10s %9s" % ("variant vs global alpha=17", "camera", "frames", "grand score", "action level", "trunk comp.", "mean |d|", "mean RULA"))
for k in variants:
    for key in cams + ["all"]:
        A_ = acc[k][key]
        if A_["n"]:
            P("%-34s %-8s %9d %11.1f%% %13.1f%% %13.1f%% %10.3f %9.2f" % (k, SC(key) if key != "all" else key, A_["n"], 100 * A_["chg"] / A_["n"], 100 * A_["lvl"] / A_["n"], 100 * A_["trk"] / A_["n"], A_["absd"] / A_["n"], A_["sumr"] / A_["n"]))

P("same variants compared with the CAMERA-SPECIFIC primary correction (what the unidentifiable common offset / the per-trial refinement change):")
P("%-34s %-8s %9s %12s %14s" % ("variant vs camera-specific", "camera", "frames", "grand score", "action level"))
for k in ("per-trial baseline", "camera-specific, anchor +5 deg", "camera-specific, anchor -5 deg"):
    for key in cams + ["all"]:
        A_ = acc2[k][key]
        P("%-34s %-8s %9d %11.1f%% %13.1f%%" % (k, SC(key) if key != "all" else key, A_["n"], 100 * A_["chg"] / A_["n"], 100 * A_["lvl"] / A_["n"]))
gap = lambda k: acc[k][cams[1]]["sumr"] / acc[k][cams[1]]["n"] - acc[k][cams[0]]["sumr"] / acc[k][cams[0]]["n"]
P("camera gap in mean RULA grand score (%s minus %s), bilateral frames of the sample: global alpha=17 %+.2f ; camera-specific %+.2f ; per-trial %+.2f" % (SC(cams[1]), SC(cams[0]), gap("global alpha=17 (reference)"), gap("camera-specific"), gap("per-trial baseline")))

# ------------------------------------------------------------------ write
with open(ROOT + "/stage2/calibration_by_trial.csv", "w", newline="") as f:
    keys = ["trial", "operator", "camera", "n_lead_label", "n_lead_valid", "usable", "base", "lead_sd", "half1", "half2", "lead_lat", "leg_axis", "work_n", "work_med"]
    w = csv.DictWriter(f, fieldnames=keys); w.writeheader()
    for t in trials:
        w.writerow({k: T[t][k] for k in keys})
json.dump(dict(n_min=N_MIN, B=B, camera_median=m, theta_pooled=theta_pool, theta_mean_of_camera_medians=theta_mean_cam,
               alpha_camera={c: 17 + m[c] - THETA for c in cams}, alpha_camera_anchor0={c: 17 + m[c] for c in cams},
               ci_trial=res["trial-level"], ci_operator=res["operator-level (cluster)"], difference_raw=diff_raw, outsample_difference=outsample,
               leg_axis_difference=dl, unusable_trials=[t for t in trials if not T[t]["usable"]]), open(ROOT + "/stage2/calibration_feasibility.json", "w"), indent=1)
open(ROOT + "/stage2/calibration_feasibility_report.txt", "w", encoding="utf8").write("\n".join(rep) + "\n")
print("\n".join(rep))
