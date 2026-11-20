"""Compare a clean-room re-run workspace against the committed results.
Usage: python tests/compare_rerun.py <rerun_dir> [--rtol 1e-6] [--only substring]
Walks results/, stage2/ and data/gravity_gate.json in the repo (cwd) and compares each file with the same path in <rerun_dir>.
json/csv/parquet are compared numerically (rtol), keys/columns containing runtime/timestamp/elapsed/date are ignored;
txt reports are compared line-by-line ignoring timing/date lines; png/pdf are only checked for existence."""
import json, math, os, re, sys
import numpy as np, pandas as pd

RT = 1e-6
IGN_KEY = re.compile(r'runtime|timestamp|elapsed|date|seconds_total|time_s|speedup|ms_per|per_crew|wall_clock|extrapolated|_ms$', re.I)
IGN_LINE = re.compile(r'date|timestamp|completed in|runtime|elapsed|\bsec\b|\d+(\.\d+)?\s*s\)|ms\b|time', re.I)
diffs = []


def num_close(a, b):
    if isinstance(a, float) or isinstance(b, float):
        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
            if (isinstance(a, float) and math.isnan(a)) and (isinstance(b, float) and math.isnan(b)): return True
            if a == b: return True  # covers inf
            return abs(a - b) <= RT * max(1.0, abs(a), abs(b))
    return a == b


def cmp_json(a, b, path, out):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if IGN_KEY.search(str(k)): continue
            if k not in a or k not in b: out.append(f'{path}/{k}: key missing in one side'); continue
            cmp_json(a[k], b[k], f'{path}/{k}', out)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b): out.append(f'{path}: len {len(a)} vs {len(b)}'); return
        for i, (x, y) in enumerate(zip(a, b)): cmp_json(x, y, f'{path}[{i}]', out)
    elif not num_close(a, b): out.append(f'{path}: {a!r} vs {b!r}')


def cmp_df(a, b, out):
    cols = [c for c in a.columns if not IGN_KEY.search(str(c))]
    if list(a.columns) != list(b.columns): out.append(f'columns differ: {list(a.columns)[:6]} vs {list(b.columns)[:6]}')
    if len(a) != len(b): out.append(f'rows {len(a)} vs {len(b)}'); return
    for c in cols:
        if c not in b.columns: continue
        x, y = a[c], b[c]
        try:
            if pd.api.types.is_numeric_dtype(x) and pd.api.types.is_numeric_dtype(y):
                xv, yv = x.to_numpy(float), y.to_numpy(float)
                bad = ~((np.isnan(xv) & np.isnan(yv)) | (xv == yv) | (np.abs(xv - yv) <= RT * np.maximum(1.0, np.maximum(np.abs(xv), np.abs(yv)))))
                if bad.any(): out.append(f'col {c}: {bad.sum()}/{len(bad)} differ, max abs diff {np.nanmax(np.abs(xv - yv)[bad]):.3g}')
            else:
                xs = x.map(lambda v: json.dumps(v.tolist() if hasattr(v, 'tolist') else v, default=str)); ys = y.map(lambda v: json.dumps(v.tolist() if hasattr(v, 'tolist') else v, default=str))
                n = (xs != ys).sum()
                if n: out.append(f'col {c}: {n}/{len(xs)} differ (non-numeric)')
        except Exception as e:
            out.append(f'col {c}: compare error {e}')


def cmp_txt(a, b, out):
    la = [l.rstrip() for l in a.splitlines() if not IGN_LINE.search(l)]
    lb = [l.rstrip() for l in b.splitlines() if not IGN_LINE.search(l)]
    if la != lb:
        n = sum(1 for x, y in zip(la, lb) if x != y) + abs(len(la) - len(lb)); out.append(f'{n} differing lines (timing/date lines ignored)')


def main():
    global RT
    rerun = sys.argv[1]; only = None
    if '--rtol' in sys.argv: RT = float(sys.argv[sys.argv.index('--rtol') + 1])
    if '--only' in sys.argv: only = sys.argv[sys.argv.index('--only') + 1]
    files = []
    for root in ('results', 'stage2'):
        for d, _, fs in os.walk(root):
            for f in fs: files.append(os.path.join(d, f).replace('\\', '/'))
    files.append('data/gravity_gate.json')
    stats = dict(identical=0, tol=0, different=0, missing=0, skipped=0); report = []
    for f in sorted(files):
        if only and only not in f: continue
        g = os.path.join(rerun, f)
        if f.endswith(('.py',)): stats['skipped'] += 1; continue
        if not os.path.exists(g): stats['missing'] += 1; report.append((f, 'MISSING in rerun')); continue
        if f.endswith(('.png', '.pdf')): stats['skipped'] += 1; continue
        out = []
        try:
            if f.endswith('.json'): cmp_json(json.load(open(f, encoding='utf8')), json.load(open(g, encoding='utf8')), '', out)
            elif f.endswith('.csv'): cmp_df(pd.read_csv(f), pd.read_csv(g), out)
            elif f.endswith('.parquet'): cmp_df(pd.read_parquet(f), pd.read_parquet(g), out)
            elif f.endswith('.txt'): cmp_txt(open(f, encoding='utf8', errors='replace').read(), open(g, encoding='utf8', errors='replace').read(), out)
            elif f.endswith('.tex'): cmp_txt(open(f, encoding='utf8').read(), open(g, encoding='utf8').read(), out)
            else: stats['skipped'] += 1; continue
        except Exception as e:
            out.append(f'compare error: {e}')
        if out: stats['different'] += 1; report.append((f, '; '.join(out[:4]) + (f' (+{len(out)-4} more)' if len(out) > 4 else '')))
        else: stats['identical'] += 1
    for f, msg in report: print(f'DIFF  {f}: {msg}')
    print('SUMMARY', stats)
    sys.exit(1 if stats['different'] or stats['missing'] else 0)


if __name__ == '__main__':
    main()
