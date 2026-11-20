"""Build the EXPERT-VALIDATION PACK for the Kinect-skeleton RULA scores (the one validity gap code alone cannot close).

What it does (deterministic, seeded; nothing is chosen by hand):
 1. Samples N operation instances from results/stage2_scoring/operation_instances.csv, stratified by camera x skeleton-RULA tertile,
    at most 2 per operator.
 2. For each instance picks TWO frames: the frame the skeleton scores worst, and a random scorable frame.
 3. Downloads the matching RGB frame from the public HA4M share, converts to JPEG, and writes
      validation/rating_pack/images/<item>.jpg                (given to raters; no skeleton overlay)
      validation/rating_sheet_blank.csv                       (given to raters; one row per item)
      validation/skeleton_key_PRIVATE.csv                     (NOT given to raters: skeleton component + grand scores per item)
      validation/README_RATERS.md                             (scoring conventions = the fixed assumptions used by the code)
 4. validation/sample_manifest.json records seed, strata and counts.
Usage: python src/26_expert_validation_pack.py [--n 50] [--seed 2026] [--data-dir data/skeleton_npz] [--no-download]
Analysis of filled sheets: src/27_expert_validation_analysis.py
"""
import argparse, json, os, re, subprocess, sys, urllib.parse
import numpy as np, pandas as pd
sys.path.insert(0, 'src')
from ergo import config as C, gravity, labels as L, preprocess as pp, angles, rula

BASE = "https://cloud.cnr.it/owncloud/public.php/webdav/"
AUTH = "j5BZvG1sXPzh6x1:"     # public HA4M share token (same as src/00_download_skeletons.py)
ALPHA = {'000099302712': 9.65, '000124702712': 24.35}


def list_dir(path):
    out = subprocess.run(["curl", "-s", "-L", "--max-time", "180", "-X", "PROPFIND", "-H", "Depth: 1", "-u", AUTH, BASE + path], capture_output=True).stdout.decode("utf-8", "replace")
    names = [urllib.parse.unquote(h).replace("/owncloud/public.php/webdav/", "") for h in re.findall(r"<d:href>([^<]+)</d:href>", out)]
    return sorted(n for n in names if n.strip("/") != path.strip("/"))


def frame_scores(trial, cam, data_dir):
    z = np.load(os.path.join(data_dir, f"{trial}.npz"))
    raw = pp.valid_mask(z['conf'], z['present'], z['pos'], C.CONF_PRIMARY)
    pos2, v2, _ = pp.interpolate_and_smooth(z['pos'], raw, z['present'], C.NEEDED_JOINTS)
    ang = angles.compute(gravity.to_world(pos2, ALPHA[cam])); sc = rula.score_frames(ang)
    return ang, sc


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--n', type=int, default=50); ap.add_argument('--seed', type=int, default=2026)
    ap.add_argument('--data-dir', default='data/skeleton_npz'); ap.add_argument('--out', default='validation'); ap.add_argument('--no-download', action='store_true')
    a = ap.parse_args(); rng = np.random.default_rng(a.seed)
    os.makedirs(f'{a.out}/rating_pack/images', exist_ok=True)
    df = pd.read_csv('results/stage2_scoring/operation_instances.csv', dtype={'camera': str}); df['camera'] = df.camera.str.zfill(12); df = df[(df.scorable_cov50 == True) & df.rula_primary.notna()].reset_index(drop=True)
    q = df.rula_primary.quantile([1 / 3, 2 / 3]).to_numpy(); df['tert'] = np.digitize(df.rula_primary, q)
    cams = sorted(df.camera.astype(str).unique()); per_cell = a.n // (len(cams) * 3); chosen = []; opcount = {}
    for cam in cams:
        for t in range(3):
            cell = df[(df.camera.astype(str) == cam) & (df.tert == t)].sample(frac=1.0, random_state=int(rng.integers(1 << 31)))
            got = 0
            for _, r in cell.iterrows():
                if opcount.get(r.operator, 0) >= 2: continue
                chosen.append(r); opcount[r.operator] = opcount.get(r.operator, 0) + 1; got += 1
                if got >= per_cell: break
    rest = df.drop(pd.DataFrame(chosen).index).sample(frac=1.0, random_state=int(rng.integers(1 << 31)))
    for _, r in rest.iterrows():
        if len(chosen) >= a.n: break
        if opcount.get(r.operator, 0) < 2: chosen.append(r); opcount[r.operator] = opcount.get(r.operator, 0) + 1
    items = []
    for r in chosen:
        ang, sc = frame_scores(r.trial, str(r.camera), a.data_dir); s, e = int(r.start_frame), int(r.end_frame)
        bil = (sc['L'][s:e] > 0) & (sc['R'][s:e] > 0)
        if not bil.any(): continue
        grand = np.maximum(sc['L'], sc['R'])[s:e].astype(float); worst = s + int(np.argmax(np.where(bil, grand, -1)))
        rnd = s + int(rng.choice(np.where(bil)[0]))
        for kind, f in (('worst', worst), ('random', rnd)):
            items.append(dict(trial=r.trial, camera=str(r.camera), operator=int(r.operator), operation=str(r.operation_name), frame=int(f), kind=kind, tertile=int(r.tert),
                              sk_grand_L=int(sc['L'][f]), sk_grand_R=int(sc['R'][f]), sk_neck=int(sc['neck'][f]), sk_trunk=int(sc['trunk'][f]),
                              sk_ua_L=int(sc['ua_L'][f]), sk_ua_R=int(sc['ua_R'][f]), sk_la_L=int(sc['la_L'][f]), sk_la_R=int(sc['la_R'][f]), sk_wr_L=int(sc['wr_L'][f]), sk_wr_R=int(sc['wr_R'][f]),
                              ang_trunk_flex=float(ang['trunk_flex'][f]), ang_neck_flex=float(ang['neck_flex'][f]), ang_ua_flex_L=float(ang['ua_flex_L'][f]), ang_ua_flex_R=float(ang['ua_flex_R'][f])))
    order = rng.permutation(len(items))                                  # blind, shuffled item ids (no stratum leakage)
    key = pd.DataFrame([items[i] for i in order]); key.insert(0, 'item_id', [f'I{k+1:03d}' for k in range(len(key))]); key['image_file'] = key.item_id + '.jpg'
    # ---- images
    if not a.no_download:
        from PIL import Image
        names = {}
        for (trial, cam), g in key.groupby(['trial', 'camera']):
            files = list_dir(f"{trial}/Color/{cam}/"); names[(trial, cam)] = {int(re.search(r'FrameID(\d+)_', f).group(1)): f for f in files if 'FrameID' in f}
        miss = 0
        for _, r in key.iterrows():
            f = names[(r.trial, r.camera)].get(int(r.frame))
            if f is None: miss += 1; continue
            png = f"{a.out}/rating_pack/images/{r.item_id}.png"
            subprocess.run(["curl", "-s", "-L", "--max-time", "120", "--fail", "-u", AUTH, "-o", png, BASE + urllib.parse.quote(f)], capture_output=True)
            if os.path.exists(png) and os.path.getsize(png) > 10000:
                Image.open(png).convert('RGB').save(f"{a.out}/rating_pack/images/{r.item_id}.jpg", quality=90); os.remove(png)
            else: miss += 1
        print('images missing:', miss)
    # ---- files
    key.to_csv(f'{a.out}/skeleton_key_PRIVATE.csv', index=False)
    cols = ['item_id', 'image_file', 'rater_id', 'neck_1to6', 'trunk_1to6', 'upper_arm_L_1to6', 'upper_arm_R_1to6', 'lower_arm_L_1to3', 'lower_arm_R_1to3', 'wrist_L_1to4', 'wrist_R_1to4',
            'grand_L_1to7', 'grand_R_1to7', 'unusable_Y_N', 'confidence_1to3', 'notes']
    blank = pd.DataFrame({'item_id': key.item_id, 'image_file': key.image_file}); [blank.__setitem__(c, '') for c in cols[2:]]; blank[cols].to_csv(f'{a.out}/rating_sheet_blank.csv', index=False)
    open(f'{a.out}/README_RATERS.md', 'w', encoding='utf8').write(f"""# Posture rating instructions (RULA, posture-only)
You will rate {len(key)} still images of an operator assembling a gear train (frontal camera view). Rate each image independently and WITHOUT seeing any skeleton output.
Copy `rating_sheet_blank.csv` to `ratings/rater_<yourid>.csv`, fill `rater_id` and the columns, and do not share it with the other rater until both are finished.

Score each side visible (L = operator's left). Use the original RULA tables (McAtamney & Corlett 1993) for: upper arm 1-6, lower arm 1-3, wrist 1-4, neck 1-6, trunk 1-6, then the grand score.
**Use exactly these fixed conventions (same as the software; do not judge them from the image):** muscle-use +1 (repetitive), force/load 0, wrist twist 1, legs 1 (standing, balanced),
shoulder raised 0, arm supported 0, wrist radial/ulnar deviation 0 (cannot be judged), neck/trunk twist or side-bend adjustment only if clearly >= 15 degrees, abduction / forearm out-to-side
adjustment only if clearly >= 30 degrees. Trunk: 0-20 deg flexion = 2, 20-60 = 3, >60 = 4. If a joint is hidden, leave that cell empty and mark unusable=Y only if the whole posture cannot be scored.
Confidence: 1 = guess, 2 = fairly sure, 3 = certain. Rate each image once; do not revise after finishing.
""")
    json.dump(dict(seed=a.seed, n_instances=len(chosen), n_items=len(key), strata=key.groupby(['camera', 'kind']).size().rename(lambda x: str(x)).to_dict() if False else {f'{c}|{k}': int(v) for (c, k), v in key.groupby(['camera', 'kind']).size().items()},
                   tertiles_of_skeleton_rula=[float(x) for x in q], operators=int(key.operator.nunique())), open(f'{a.out}/sample_manifest.json', 'w'), indent=1)
    print(f"items {len(key)} from {len(chosen)} instances, {key.operator.nunique()} operators; camera x kind:\n{key.groupby(['camera','kind']).size().to_string()}")


if __name__ == '__main__':
    main()
