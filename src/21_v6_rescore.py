"""v6: re-score all 217 trials from raw skeletons under scoring variants (same preprocessing/calibration/scorability as v3)."""
import json, sys, time
from pathlib import Path
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, 'src')
from ergo import config as C, gravity, labels as L, preprocess as pp, angles, rula

DATA = Path('E:/ieom/data/skeleton_npz'); MAN = Path('E:/ieom/data/skeleton_manifest.jsonl')
ALPHA = {'000099302712': 9.65, '000124702712': 24.35}
VARIANTS = {'base': dict(mu=1, neck=0.0, mode='max', core=False), 'mu0': dict(mu=0, neck=0.0, mode='max', core=False),
            'neck': dict(mu=1, neck=10.0, mode='max', core=False), 'mean': dict(mu=1, neck=0.0, mode='mean', core=False),
            'core': dict(mu=1, neck=0.0, mode='max', core=True), 'best': dict(mu=0, neck=10.0, mode='mean', core=False)}

def frame_scores(ang, v):
    C.MUSCLE_USE = v['mu']
    a2 = dict(ang); a2['neck_flex'] = ang['neck_flex'] - v['neck']
    sc = rula.score_frames(a2); Lf, Rf = sc['L'], sc['R']; C.MUSCLE_USE = 1
    bil = (Lf > 0) & (Rf > 0)
    f = np.maximum(Lf, Rf).astype(float) if v['mode'] == 'max' else (Lf + Rf) / 2.0
    return f, bil

def work(args):
    t, split_of, cam = args
    z = np.load(DATA / f'{t}.npz'); a, r = L.read_labels(t)
    raw = pp.valid_mask(z['conf'], z['present'], z['pos'], C.CONF_PRIMARY)
    pos2, v2, _ = pp.interpolate_and_smooth(z['pos'], raw, z['present'], C.NEEDED_JOINTS)
    ang = angles.compute(gravity.to_world(pos2, ALPHA[cam]))
    out = {k: [] for k in VARIANTS}
    scs = {k: frame_scores(ang, v) for k, v in VARIANTS.items()}
    for op_idx, s, e in L.instances(a, r):
        n = e - s; bil0 = scs['base'][1][s:e]; cov = bil0.sum() / n
        for k, v in VARIANTS.items():
            f, bil = scs[k]; s2, e2 = (s + int(0.2 * n), e - int(0.2 * n)) if v['core'] else (s, e)
            m = bil[s2:e2]; x = f[s2:e2][m]
            if v['mode'] == 'mean': x_al = np.floor(x + 0.5)
            else: x_al = x
            if len(x):
                al = [np.mean((x_al >= 1) & (x_al <= 2)), np.mean((x_al >= 3) & (x_al <= 4)), np.mean((x_al >= 5) & (x_al <= 6)), np.mean(x_al >= 7)]; mr = float(x.mean())
            else: al, mr = [np.nan] * 4, np.nan
            out[k].append(dict(trial=t, operator=L.operator_of(t), camera=cam, split=split_of[t], operation_index=op_idx, operation_name=L.OPNAME[op_idx],
                               duration_seconds=round(n / 30.0, 3), coverage_ratio=round(float(cov), 4), scorable_cov50=bool(cov >= 0.5), rula_primary=mr,
                               al1_fraction=al[0], al2_fraction=al[1], al3_fraction=al[2], al4_fraction=al[3]))
    return out

if __name__ == '__main__':
    t0 = time.time(); man = {}
    for l in open(MAN):
        d = json.loads(l)
        if d.get('status') == 'ok': man[d['trial']] = d['cam']
    tr, he = L.split(0, 0.4); sp = {t: 'train' for t in tr}; sp.update({t: 'held-out' for t in he})
    jobs = [(t, sp, man[t]) for t in L.trial_ids()]
    with ProcessPoolExecutor(max_workers=10) as ex: res = list(ex.map(work, jobs))
    Path('results/stage9_measurement').mkdir(parents=True, exist_ok=True)
    for k in VARIANTS:
        pd.DataFrame([r for o in res for r in o[k]]).to_csv(f'results/stage9_measurement/instances_{k}.csv', index=False)
    print('done', round(time.time() - t0), 's')
