"""v4 numeric audit: every v4 number quoted in the manuscript (md + tex) is regenerated from results/stage8_v4/*.json|parquet
and must appear (rounded) in the text. Unlike the v3 audit this checks VALUES, not substring presence of small integers."""
import json, sys
import pandas as pd
o = json.load(open('results/stage8_v4/v4_inference.json'))
g7 = json.load(open('results/stage8_v4/g7_extended.json'))
txt = open('paper/IEOM_2026_Paper1_Draft.md', encoding='utf8').read() + open('paper/IEOM_2026_Paper1_Draft.tex', encoding='utf8').read()
fails = []

def chk(name, s):
    ok = s in txt
    print(('[PASS] ' if ok else '[FAIL] ') + name + ': ' + s)
    if not ok: fails.append(name)

def f3(x): return ('%+.3f' % x).replace('+0.000', '0.000').replace('-0.000', '0.000')
def sg(x): return '%.3f' % x
def get(lst, name): return [c for c in lst if c['contrast'] == name][0]

a = {c['contrast']: c for c in o['A_ablations']}
for name, key in [('M2_variance - M1', 'M2_variance'), ('ABL_taskonly_poolE - M1', 'taskonly'), ('ABL_opmatch_only - M1', 'opmatch'),
                  ('PLACEBO_shuffledE - M1', 'placebo'), ('CAM_M3_0.10 - CAM_M1', 'camera')]:
    c = a[name]; chk(key + ' mean', ('%.3f' % c['mean']).replace('0.', '0.'))
    chk(key + ' CI', '%.3f' % abs(c['ci'][0]))
p = get(o['A_primary_family_holm'], 'M3_0.10 - M1')
chk('primary p', '%.3f' % p['p']); chk('holm p', '%.2f' % p['p_holm'])
chk('helped 65%', '%d%%' % round(100 * p['frac_helped'])); chk('harmed 20%', '%d%%' % round(100 * p['frac_harmed']))
for h in o['A_HAE']:
    chk(h['metric'] + ' ci', '%.1f' % abs(h['mean'] * 100))
d = [r for r in o['D_throughput_CRN'] if r['method'] == 'M3_0.10' and r['B'] == 2][0]
chk('throughput ratio-of-means', '%.2f' % abs(100 * d['ratio_of_means_change'])); chk('throughput CI lo', '%.1f' % abs(100 * d['ci'][0])); chk('throughput CI hi', '%.1f' % abs(100 * d['ci'][1]))
chk('throughput identical across B', 'identical for $B=1, 2, 5$')
for c in g7['cells']:
    chk('G7ext coverage', '%.1f' % (100 * c['coverage']['pigeonhole']))
loo = o['A_leave_one_operator_out_dE']; chk('LOO min', '%.3f' % abs(loo['min'])); chk('LOO max', '%.3f' % abs(loo['max']))
for r in o['B_heldout_by_split_or_dag']:
    if r['contrast'] == 'M3_0.10 - M1' and r['group'] != 'seed0_100': chk(r['group'], '%.3f' % abs(r['mean']))
print('FAILED (v4):', fails)

# ---- v5/v6 additions: Table 4 (final_method_table.csv) and Table 5 (v6_summary.csv / v6_variants.parquet) vs manuscript ----
import re
t4 = pd.read_csv('results/stage8_v4/final_method_table.csv'); fails2 = []
def chk2(name, s):
    ok = s in txt; print(('[PASS] ' if ok else '[FAIL] ') + name + ': ' + s)
    if not ok: fails2.append(name)
for _, r in t4.iterrows():
    chk2(r.method + ' E_max', '%.3f' % r.E_max); chk2(r.method + ' thr', '%.5f' % r.thr); chk2(r.method + ' dose', '%.1f' % r.dose)
    if r.method != 'M1':
        for col in ('d_E_max', 'd_dose', 'd_HAE_pooled', 'd_thr'):
            nums = re.findall(r'[-+]?\d+\.\d+', r[col]); chk2(r.method + ' ' + col, ('%+.2f' if col in ('d_dose', 'd_HAE_pooled') else '%+.3f' if col == 'd_E_max' else '%+.1f') % float(nums[0]) if col != 'd_dose' else '%.2f' % abs(float(nums[0])))
v6 = pd.read_parquet('results/stage9_measurement/v6_variants.parquet')
names = {'base': 'Original', 'mu0': 'No muscle-use term', 'neck': 'Neck offset removed', 'mean': 'Mean of sides', 'core': 'Central 60', 'best': 'All three fixes'}
for v in names:
    d = v6[v6.variant == v]; m1 = d[d.method == 'M1'].HAE_pooled.mean(); m4 = d[d.method == 'M4_0.10'].HAE_pooled.mean()
    chk2('Table5 ' + v + ' M1 share', '%.1f' % (100 * m1)); chk2('Table5 ' + v + ' M4 rel', '%.1f' % abs(100 * (m4 / m1 - 1)))
print('FAILED (v5/v6):', fails2); sys.exit(1 if (fails or fails2) else 0)
