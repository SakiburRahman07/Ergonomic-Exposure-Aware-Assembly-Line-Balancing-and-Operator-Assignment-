"""Resumable HA4M skeleton downloader (ownCloud public share).

For each trial: list the skeleton folder, download the per-frame TXT files in
batches (curl, HTTP/2 multiplexing, retries), verify, convert to one compact
npz (positions float32 mm, confidence uint8 code 0/1/2 = 0 / 0.33 / 0.67,
present mask), re-load and verify the npz, and only then delete the raw files.

Usage:  python -I -X utf8 00_download_skeletons.py --tmp <raw_tmp_dir> [--shard i/n] [--trials IDU001V001 ...]
Safe to stop and restart: finished trials (npz + manifest line) are skipped.
Output: data/skeleton_npz/<trial>.npz, data/skeleton_manifest.jsonl
"""
import argparse, json, os, re, shutil, subprocess, sys, time, urllib.parse
import numpy as np

BASE = "https://cloud.cnr.it/owncloud/public.php/webdav/"
AUTH = "j5BZvG1sXPzh6x1:"
ROOT = r"E:/ieom"
OUT = ROOT + "/data/skeleton_npz"
MANIFEST = ROOT + "/data/skeleton_manifest.jsonl"
LABELS = ROOT + "/stage0/labels"
CONF_CODE = {0.0: 0, 0.33: 1, 0.67: 2}


def propfind(path):
    out = subprocess.run(["curl", "-s", "-L", "--max-time", "180", "-X", "PROPFIND", "-H", "Depth: 1",
                          "-u", AUTH, BASE + path], capture_output=True).stdout.decode("utf-8", "replace")
    names = []
    for h in re.findall(r"<d:href>([^<]+)</d:href>", out):
        h = urllib.parse.unquote(h).replace("/owncloud/public.php/webdav/", "")
        names.append(h)
    return [n for n in names if n.strip("/") != path.strip("/")]


def download_batch(trial, cam, fnames, tmpdir, par):
    cfg = os.path.join(tmpdir, "_cfg.txt")
    with open(cfg, "w") as f:
        for n in fnames:
            f.write('url = "%s%s/Skeletons/%s/%s"\noutput = "%s/%s"\n' % (BASE, trial, cam, n, tmpdir, n))
    subprocess.run(["curl", "-s", "-u", AUTH, "--parallel", "--parallel-max", str(par), "--retry", "3",
                    "--max-time", "600", "--fail", "-K", cfg], capture_output=True)


def parse_file(path):
    L = open(path).read().splitlines()[1:]
    rows = [l.split() for l in L if l.strip()]
    if not rows or any(len(r) < 6 for r in rows):
        return None
    body = rows[0][0]
    rows = [r for r in rows if r[0] == body]
    if len(rows) == 64 and [int(r[1]) for r in rows] == list(range(32)) * 2:
        return "AMBIGUOUS"  # two different skeletons share one body ID: operator cannot be identified; never guess
    if len(rows) != 32:
        return None
    jid = [int(r[1]) for r in rows]
    if jid != list(range(32)):
        return None
    conf = np.array([CONF_CODE[round(float(r[2]), 2)] for r in rows], np.uint8)
    pos = np.array([[float(r[3]), float(r[4]), float(r[5])] for r in rows], np.float32)
    return pos, conf, len(L)


def done_set():
    s = set()
    if os.path.exists(MANIFEST):
        for l in open(MANIFEST):
            try:
                d = json.loads(l)
                if d.get("status") == "ok":
                    s.add(d["trial"])
            except Exception:
                pass
    return s


def log(d):
    with open(MANIFEST, "a") as f:
        f.write(json.dumps(d) + "\n")


def process(trial, tmproot, par):
    t0 = time.time()
    nlab = sum(1 for l in open("%s/%s.txt" % (LABELS, trial)) if l.strip())
    cams = [n for n in propfind(trial + "/Skeletons/") if n.endswith("/")]
    if len(cams) != 1:
        raise RuntimeError("expected 1 camera folder, got %s" % cams)
    cam = cams[0].rstrip("/").split("/")[-1]
    files = [n.split("/")[-1] for n in propfind("%s/Skeletons/%s/" % (trial, cam)) if n.endswith(".txt")]
    ids = {}
    for n in files:
        m = re.match(r"FrameID(\d+)_", n)
        ids[int(m.group(1))] = n
    tmpdir = "%s/%s" % (tmproot, trial)
    os.makedirs(tmpdir, exist_ok=True)
    pending = [n for n in ids.values()]
    for rnd in range(4):  # retry rounds
        pending = [n for n in pending if not (os.path.exists("%s/%s" % (tmpdir, n)) and os.path.getsize("%s/%s" % (tmpdir, n)) > 1000)]
        if not pending:
            break
        for i in range(0, len(pending), 400):
            download_batch(trial, cam, pending[i:i + 400], tmpdir, par)
    pos = np.full((nlab, 32, 3), np.nan, np.float32)
    conf = np.zeros((nlab, 32), np.uint8)
    present = np.zeros(nlab, bool)
    bad = []
    extra_ids = []
    ambiguous = []
    for fid, n in ids.items():
        p = "%s/%s" % (tmpdir, n)
        r = parse_file(p) if os.path.exists(p) else None
        if r is None:
            bad.append(fid)
            continue
        if isinstance(r, str):
            ambiguous.append(fid)
            continue
        if fid >= nlab:
            extra_ids.append(fid)
            continue
        pos[fid], conf[fid], _ = r
        present[fid] = True
    if bad:
        raise RuntimeError("%d unreadable/missing files after retries (e.g. %s)" % (len(bad), bad[:5]))
    outp = "%s/%s.npz" % (OUT, trial)
    np.savez_compressed(outp + ".tmp.npz", pos=pos, conf=conf, present=present)
    with np.load(outp + ".tmp.npz") as chk:
        assert chk["pos"].shape == (nlab, 32, 3) and int(chk["present"].sum()) == int(present.sum())
        assert np.array_equal(chk["conf"], conf) and np.allclose(chk["pos"], pos, equal_nan=True)
    os.replace(outp + ".tmp.npz", outp)
    shutil.rmtree(tmpdir)  # raw files deleted only after verified conversion
    log(dict(trial=trial, status="ok", cam=cam, label_rows=nlab, skeleton_files=len(ids),
             frames_present=int(present.sum()), frames_absent=int(nlab - present.sum()),
             files_beyond_labels=len(extra_ids), ambiguous_frames=ambiguous, seconds=round(time.time() - t0, 1)))
    return nlab, time.time() - t0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--tmp", required=True)
    ap.add_argument("--shard", default="0/1")
    ap.add_argument("--trials", nargs="*")
    ap.add_argument("--par", type=int, default=16)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(a.tmp, exist_ok=True)
    trials = a.trials or sorted(f[:-4] for f in os.listdir(LABELS) if f.endswith(".txt"))
    k, n = map(int, a.shard.split("/"))
    trials = [t for i, t in enumerate(trials) if i % n == k]
    for t in trials:
        if t in done_set():
            continue
        for attempt in range(3):
            try:
                nl, sec = process(t, a.tmp, a.par)
                print("%s ok %d frames %.0fs (%.1f f/s)" % (t, nl, sec, nl / sec), flush=True)
                break
            except Exception as e:
                print("%s attempt %d failed: %s" % (t, attempt + 1, e), flush=True)
                time.sleep(10)
        else:
            log(dict(trial=t, status="failed"))
