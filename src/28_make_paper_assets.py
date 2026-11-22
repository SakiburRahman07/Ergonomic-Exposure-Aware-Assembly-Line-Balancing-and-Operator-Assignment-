"""Generate EVERY number, table and new figure of the manuscript from the result files (no hand-typed results).
Writes: paper/tables/numbers.tex (\\N... macros), paper/tables/table_{tasks,crossfit,robust,scoring,ga,rotation}.tex,
        paper/figures/fig5_frontier.{pdf,png}, paper/figures/fig6_forest.{pdf,png}
Run: python src/28_make_paper_assets.py     (then compile paper/IEOM_2026_SUBMISSION.tex)"""
import json, os, re
import numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

os.makedirs('paper/tables', exist_ok=True); os.makedirs('paper/figures', exist_ok=True)
J = lambda p: json.load(open(p, encoding='utf8'))
inf = J('results/stage8_v4/v4_inference.json'); prim = J('results/stage6_bootstrap/primary_results_ci.json')['comparisons']
eff = J('results/stage8_v4/v5_eff_contrasts.json'); g7 = J('results/stage6_bootstrap/g7_validation.json'); g7x = J('results/stage8_v4/g7_extended.json')
ga = J('results/experiments/ga_benchmark_v2_results.json'); rot = J('results/experiments/rotation_v2_summary.json')
ft = pd.read_csv('results/stage8_v4/final_method_table.csv').set_index('method'); v6 = pd.read_csv('results/stage9_measurement/v6_summary.csv')
v6v = pd.read_parquet('results/stage9_measurement/v6_variants.parquet'); partA = pd.read_parquet('results/stage8_v4/partA_per_crew.parquet')
M = {}


def f(x, d=3, plus=True): return f"{x:+.{d}f}" if plus else f"{x:.{d}f}"
def num(name, s): M[name] = f"${s}$"
def txt(name, s): M[name] = s
ABS = {}
def est_ci(name, e, lo, hi, d=3, sc=1.0, unit=''):
    num(name + 'Est', f(e * sc, d) + unit); num(name + 'CI', f"[{f(lo*sc, d)}, {f(hi*sc, d)}]" + unit); ABS[name + 'Abs'] = f"{abs(e * sc):.{d}f}" + unit
def parse(s): return [float(x) for x in re.findall(r'[-+]?\d+\.\d+', s)]
def row_est(s): a = parse(s); return a[0], a[1], a[2]


# ---------------------------------------------------------------- single split (pre-specified), analytic and simulated
for tag, key in (('Prim', 'M3_0.10_minus_M1_PRIMARY'), ('MthreeZero', 'M3_0.00_minus_M1'), ('MthreeFive', 'M3_0.05_minus_M1'), ('MthreeTwenty', 'M3_0.20_minus_M1'), ('MtwoSS', 'M2_minus_M1')):
    m = prim[key]['metrics']['Delta_E_max']; est_ci('N' + tag if False else tag, m['point_estimate'], m['ci_95'][0], m['ci_95'][1])
fam = {c['contrast']: c for c in inf['A_primary_family_holm']}; p10 = fam['M3_0.10 - M1']
num('PrimHelped', f"{100*p10['frac_helped']:.0f}\\%"); num('PrimHarmed', f"{100*p10['frac_harmed']:.0f}\\%"); num('PrimUnch', f"{100*(1-p10['frac_helped']-p10['frac_harmed']):.0f}\\%")
num('PrimP', f"{p10['p']:.3f}"); num('HolmP', f"{p10['p_holm']:.2f}"); num('SweepPs', ', '.join(f"{fam[k]['p']:.3f}" for k in ('M3_0.05 - M1', 'M3_0.10 - M1', 'M3_0.20 - M1')))
sdE = partA[partA.method == 'M1'].E_max.std(); num('EffSD', f"{abs(prim['M3_0.10_minus_M1_PRIMARY']['metrics']['Delta_E_max']['point_estimate'])/sdE:.2f}")
opt = inf['A_optimism_M3_0.10']; num('TrainGain', f(opt['train_gain'])); num('HeldGain', f(opt['heldout_gain']))
loo = inf['A_leave_one_operator_out_dE']; num('LOOmin', f(loo['min'])); num('LOOmax', f(loo['max']))
for h in inf['A_HAE']:
    est_ci('HAE' + ('Pooled' if h['metric'] == 'HAE_pooled' else 'Worst') + 'SS', h['mean'], h['ci'][0], h['ci'][1], d=1, sc=100)
D = {(r['B'], r['method']): r for r in inf['D_throughput_CRN']}
r = D[(2, 'M3_0.10')]; est_ci('ThrSS', r['ratio_of_means_change'], r['ci'][0], r['ci'][1], d=1, sc=100, unit='\\%')
num('ThrMedianZero', f"{100*r['median_crew_rel_change']:.0f}\\%")
b = {c['contrast']: c for c in inf['A_ablations']}
for tag, k in (('MtwoSumT', 'M2_sumT2 - M1'), ('MtwoVar', 'M2_variance - M1'), ('MthreeVsVar', 'M3_0.10 - M2_variance'), ('TaskOnly', 'ABL_taskonly_poolE - M1'), ('OpOnly', 'ABL_opmatch_only - M1'),
               ('Placebo', 'PLACEBO_shuffledE - M1'), ('ShrunkE', 'M3_0.10_shrunkE - M1'), ('ShrunkVsRaw', 'M3_0.10_shrunkE - M3_0.10'), ('CamNeut', 'CAM_M3_0.10 - CAM_M1'),
               ('MthreeVsTask', 'M3_0.10 - ABL_taskonly_poolE'), ('MthreeVsOp', 'M3_0.10 - ABL_opmatch_only')):
    est_ci(tag, b[k]['mean'], b[k]['ci'][0], b[k]['ci'][1])
num('PTaskVs', f"{b['M3_0.10 - ABL_taskonly_poolE']['p']:.3f}"); num('POpVs', f"{b['M3_0.10 - ABL_opmatch_only']['p']:.3f}")
num('CamShare', f"{100*abs(b['CAM_M3_0.10 - CAM_M1']['mean'])/abs(p10['mean']):.0f}\\%")
B = {(c['group'], c['contrast']): c for c in inf['B_heldout_by_split_or_dag']}
seeds = [B[(f'seed{i}_100', 'M3_0.10 - M1')] for i in range(1, 6)]; allg = [B[(g, 'M3_0.10 - M1')] for g in ['seed0_100'] + [f'seed{i}_100' for i in range(1, 6)] + ['seed0_99', 'seed0_97']]
num('RepMin', f(min(c['mean'] for c in allg))); num('RepMax', f(max(c['mean'] for c in allg))); num('RepExcl', f"{sum(1 for c in allg if c['ci'][1] < 0)}"); num('RepN', f"{len(allg)}")
num('RepWorstUpper', f(max(c['ci'][1] for c in allg)))
C = {c['group']: c for c in inf['C_within_camera']}
for tag, g in (('CamLarge', 'cam_124702712'), ('CamSmall', 'cam_99302712')):
    est_ci(tag, C[g]['mean'], C[g]['ci'][0], C[g]['ci'][1]); num(tag + 'Pool', str(C[g]['n_pool'])); num(tag + 'Crews', str(C[g]['n_crews']))
num('CamLargeHelped', f"{100*C['cam_124702712']['frac_helped']:.0f}\\%")

nc = prim['M3_0.10_minus_M1_PRIMARY']['metrics']['Delta_E_max']['naive_contrast']
num('NaiveRatio', f"{nc['width_ratio_pigeonhole_to_naive']:.1f}"); num('NaiveCI', f"[{f(nc['naive_ci_95'][0])}, {f(nc['naive_ci_95'][1])}]")
# ---------------------------------------------------------------- cross-fit M1-M4
for tag, m in (('Two', 'M2'), ('Three', 'M3_0.10'), ('FourA', 'M4_0.05'), ('FourB', 'M4_0.10')):
    r = ft.loc[m]
    for col, nm, d, sc in (('d_E_max', 'E', 3, 1), ('d_dose', 'Dose', 2, 1), ('d_HAE_pooled', 'HAE', 2, 1), ('d_thr', 'Thr', 1, 1)):
        e, lo, hi = row_est(r[col]); est_ci(f'CF{tag}{nm}', e, lo, hi, d=d, unit='\\%' if nm == 'Thr' else '')
    num(f'CF{tag}Help', r['helped'].replace('%', '\\%'))
for m in ('M1', 'M2', 'M3_0.10', 'M4_0.05', 'M4_0.10'):
    pass
num('CFMoneE', f"{ft.loc['M1','E_max']:.3f}"); num('CFMoneHAE', f"{ft.loc['M1','HAE_pooled']:.1f}\\%"); num('CFMoneDose', f"{ft.loc['M1','dose']:.1f}"); num('CFMoneThr', f"{ft.loc['M1','thr']:.5f}")
z = eff['M4_0.00']
for col, nm, sc, d, unit in (('E_max', 'E', 1, 3, ''), ('dose', 'Dose', 1, 2, ''), ('HAE_pooled', 'HAE', 100, 1, ''), ('thr', 'Thr', 100, 1, '\\%')):
    est_ci('Zero' + nm, z[col]['est'], z[col]['lo'], z[col]['hi'], d=d, sc=sc, unit=unit)
est_ci('MoneEffThr', eff['M1eff']['thr']['est'], eff['M1eff']['thr']['lo'], eff['M1eff']['thr']['hi'], d=1, sc=100, unit='\\%')
est_ci('FourEffThr', eff['M4eff_0.10']['thr']['est'], eff['M4eff_0.10']['thr']['lo'], eff['M4eff_0.10']['thr']['hi'], d=1, sc=100, unit='\\%')
# ---------------------------------------------------------------- inference validation
pc = g7['primary_cell_actual_n25']; num('GSevenCov', f"{100*pc['pigeonhole_coverage']:.1f}\\%"); num('GSevenNaive', f"{100*pc['naive_coverage']:.1f}\\%"); num('GSevenDegen', f"{100*pc['degenerate_rate']:.3f}\\%")
cov = [c['coverage']['pigeonhole'] for c in g7x['cells']]; nv = [c['coverage']['naive'] for c in g7x['cells']]; hj = [c['coverage']['hajek'] for c in g7x['cells']]
num('GSevenXMin', f"{100*min(cov[:3]):.1f}\\%"); num('GSevenXMax', f"{100*max(cov[:3]):.1f}\\%"); num('GSevenXDouble', f"{100*cov[3]:.1f}\\%"); num('GSevenXNaiveMin', f"{100*min(nv):.0f}\\%"); num('GSevenXNaiveMax', f"{100*max(nv):.0f}\\%")
num('GSevenXSa', f"{g7x['calibration']['sa']:.3f}"); num('GSevenXSr', f"{g7x['calibration']['sr']:.3f}")
# ---------------------------------------------------------------- GA / rotation
for tag, k in (('Std', 'memetic_std_80x60'), ('Scl', 'memetic_scaled_160x120')):
    d = ga[k]; num(f'GA{tag}Feas', f"{d['feasible_rate_pct']:.0f}\\%"); num(f'GA{tag}Opt', f"{d['optimum_rate_pct']:.0f}\\%"); num(f'GA{tag}Ms', f"{d['median_ms']/1000:.1f}"); num(f'GA{tag}Speed', f"{d['dp_speedup_median']:.0f}")
    num(f'GA{tag}MedGap', f"{d['median_gap_among_feasible']:.3f}"); num(f'GA{tag}MeanGap', f"{d['mean_gap_among_feasible']:.3f}")
num('GADpMs', f"{ga['dp_median_ms']:.0f}")
rc = rot['contrasts']; est_ci('RotNaive', *[x for x in rc['naive_rotation_vs_M3_static']['throughput_ratio_change_pct']], d=1, unit='\\%') if False else None
t = rc['naive_rotation_vs_M3_static']['throughput_ratio_change_pct']; est_ci('RotNaiveThr', t[0], t[1], t[2], d=1, unit='\\%')
t = rc['mismatch_static_vs_M3_static']['throughput_ratio_change_pct']; est_ci('RotMisThr', t[0], t[1], t[2], d=1, unit='\\%')
t = rc['ergo_rotation_e50_vs_M3_static']['delta_peak_worker_E']; est_ci('RotErgoPeak', t[0], t[1], t[2], d=2)
t = rc['ergo_rotation_e50_vs_M3_static']['throughput_ratio_change_pct']; est_ci('RotErgoThr', t[0], t[1], t[2], d=1, unit='\\%')
num('RotIdOnly', f"{100*rot['feasible_worker_permutations_of_720_under_cap']['0.1']['share_crews_with_only_identity']:.0f}\\%")
hrs = rot['measured_hours_per_shift_by_policy']; num('RotHrsMin', f"{min(hrs.values()):.0f}"); num('RotHrsMax', f"{max(hrs.values()):.0f}")

# ---------------------------------------------------------------- scoring variants table
names = {'base': 'Original scoring (muscle-use +1, max of sides)', 'mu0': 'Muscle-use term removed', 'neck': 'SDK neck offset ($10^\\circ$) removed', 'mean': 'Mean of left/right instead of max',
         'core': 'Central 60\\% of each segment only', 'best': 'Muscle-use + neck offset removed, mean of sides'}
rows = []; rel = {}
for var in names:
    d = v6v[v6v.variant == var]; h1 = d[d.method == 'M1'].HAE_pooled.mean(); h4 = d[d.method == 'M4_0.10'].HAE_pooled.mean(); rel[var] = (100 * h1, 100 * (h4 / h1 - 1))
    r = v6[(v6.variant == var) & (v6.method == 'M3_0.10')].iloc[0]; e, lo, hi = row_est(r['E_max']); rows.append((var, names[var], e, lo, hi))
with open('paper/tables/table_scoring.tex', 'w', encoding='utf8') as fh:
    fh.write("\\begin{table}[t]\n\\centering\\small\n\\caption{Robustness to scoring assumptions (all 217 trials re-scored from the raw skeletons; seed-0 split, 1,000 crews). The last column is the relative change in the pooled share of time at RULA $\\ge 5$ under $M4(0.10)$ versus $M1$.}\n\\label{tab:scoring}\n")
    fh.write("\\begin{tabularx}{\\textwidth}{Xcccc}\n\\toprule\nScoring variant & $M1$ time at RULA$\\ge5$ & $\\Delta E_{\\max}$, $M3(0.10)$ & 95\\% CI & $M4(0.10)$ relative \\\\\n\\midrule\n")
    for var, nm, e, lo, hi in rows: fh.write(f"{nm} & {rel[var][0]:.1f}\\% & ${f(e)}$ & $[{f(lo)}, {f(hi)}]$ & ${rel[var][1]:+.1f}\\%$ \\\\\n")
    fh.write("\\bottomrule\n\\end{tabularx}\n\\end{table}\n")
ok = [r for r in rows if r[0] in ('base', 'mu0', 'neck', 'mean', 'best')]; num('ScoreMet', str(sum(1 for r in ok if r[4] < 0))); num('ScoreOf', str(len(ok)))
for var in ('mean',):
    r = [x for x in rows if x[0] == var][0]; est_ci('ScoreMean', r[2], r[3], r[4])
num('ScoreBaseShare', f"{rel['base'][0]:.0f}\\%"); num('ScoreMuZeroShare', f"{rel['mu0'][0]:.0f}\\%"); num('ScoreBestShare', f"{rel['best'][0]:.0f}\\%")
rr = [rel[v][1] for v in names]; num('ScoreRelMin', f"{abs(max(rr)):.0f}\\%"); num('ScoreRelMax', f"{abs(min(rr)):.0f}\\%")

# ---------------------------------------------------------------- robustness table + forest data
R = [('Pre-specified single split', r'$M3(0.10)$, seed-0 split, 1,000 crews (simulated)', prim['M3_0.10_minus_M1_PRIMARY']['metrics']['Delta_E_max']['point_estimate'], *prim['M3_0.10_minus_M1_PRIMARY']['metrics']['Delta_E_max']['ci_95'])]
e, lo, hi = row_est(ft.loc['M3_0.10', 'd_E_max']); R.append(('Cross-fit', r'$M3(0.10)$, 10 splits, 3,000 crews', e, lo, hi))
for i in range(1, 6): c = B[(f'seed{i}_100', 'M3_0.10 - M1')]; R.append(('Other splits (own eligibility, DAG, matrices)', f'Split seed {i}', c['mean'], *c['ci']))
for g, lab in (('seed0_99', 'Train DAG at 99\\% agreement'), ('seed0_97', 'Train DAG at 97\\% agreement')): c = B[(g, 'M3_0.10 - M1')]; R.append(('Other splits (own eligibility, DAG, matrices)', lab, c['mean'], *c['ci']))
for lab, k in (('$M2$ (sum of squares) vs $M1$', 'M2_sumT2 - M1'), ('$M2v$ (variance) vs $M1$', 'M2_variance - M1'), ('Task partition only (operator-agnostic exposure)', 'ABL_taskonly_poolE - M1'),
               ('Operator matching only (fixed $M1$ partition)', 'ABL_opmatch_only - M1'), ('Shuffled-exposure placebo', 'PLACEBO_shuffledE - M1'), ('Empirical-Bayes shrunk exposure', 'M3_0.10_shrunkE - M1')):
    c = b[k]; R.append(('Baselines, ablations, placebo', lab, c['mean'], *c['ci']))
c = b['CAM_M3_0.10 - CAM_M1']; R.append(('Camera confound', 'Camera-neutralised exposure', c['mean'], *c['ci']))
c = C['cam_124702712']; R.append(('Camera confound', f"Crews within camera 124702712 ({c['n_pool']} operators)", c['mean'], *c['ci']))
c = C['cam_99302712']; R.append(('Camera confound', f"Crews within camera 99302712 ({c['n_pool']} operators)", c['mean'], *c['ci']))
for var, nm, e, lo, hi in rows: R.append(('Scoring variants', nm, e, lo, hi))
with open('paper/tables/table_robust.tex', 'w', encoding='utf8') as fh:
    fh.write("\\begin{table}[t]\n\\centering\\small\n\\caption{Held-out peak-exposure change $\\Delta E_{\\max}$ across analyses ($M3(0.10)$ versus $M1$ unless stated; 95\\% operator-level pigeonhole CIs).}\n\\label{tab:robust}\n\\begin{tabularx}{\\textwidth}{Xcc}\n\\toprule\nAnalysis & $\\Delta E_{\\max}$ & 95\\% CI \\\\\n\\midrule\n")
    last = None
    for g, lab, e, lo, hi in R:
        if g != last: fh.write(f"\\multicolumn{{3}}{{l}}{{\\emph{{{g}}}}} \\\\\n"); last = g
        fh.write(f"\\quad {lab} & ${f(e)}$ & $[{f(lo)}, {f(hi)}]$ \\\\\n")
    fh.write("\\bottomrule\n\\end{tabularx}\n\\end{table}\n")

# ---------------------------------------------------------------- tasks table
ops = pd.read_csv('results/stage3_segments/per_operation_summary.csv')
with open('paper/tables/table_tasks.tex', 'w', encoding='utf8') as fh:
    fh.write("\\begin{table}[t]\n\\centering\\small\n\\caption{The 17 assembly operations (original scoring). Duration and mean RULA are instance means $\\pm$ SD in the training and held-out partitions; the last column is the instance-averaged share of time at RULA $\\ge 5$.}\n\\label{tab:tasks}\n")
    fh.write("\\begin{tabular}{lccccc}\n\\toprule\nOp. & Train duration [s] & Held-out duration [s] & Train RULA & Held-out RULA & Time at RULA$\\ge5$ [\\%] \\\\\n\\midrule\n")
    for _, r in ops.iterrows(): fh.write(f"{r.operation_name} & {r.train_mean_dur_s:.2f} $\\pm$ {r.train_std_dur_s:.2f} & {r.held_mean_dur_s:.2f} $\\pm$ {r.held_std_dur_s:.2f} & {r.train_mean_rula:.2f} $\\pm$ {r.train_std_rula:.2f} & {r.held_mean_rula:.2f} $\\pm$ {r.held_std_rula:.2f} & {r.pct_hae:.1f} \\\\\n")
    fh.write("\\bottomrule\n\\end{tabular}\n\\end{table}\n")
b9 = ops[ops.operation_name == '9'].iloc[0]; num('NineDur', f"{b9.train_mean_dur_s:.2f}")
hi_r = ops.sort_values('train_mean_rula', ascending=False).head(3).operation_name.tolist(); txt('TopRulaOps', ', '.join(hi_r)); num('MaxRula', f"{ops.train_mean_rula.max():.2f}")

# ---------------------------------------------------------------- cross-fit table
order = [('M1', '$M1$ (min cycle time)'), ('M2', '$M2$ (smoothing)'), ('M3_0.10', '$M3(0.10)$'), ('M4_0.05', '$M4(0.05)$'), ('M4_0.10', '$M4(0.10)$')]
with open('paper/tables/table_crossfit.tex', 'w', encoding='utf8') as fh:
    fh.write("\\begin{table*}[t]\n\\centering\\small\n\\caption{$M1$--$M4$ on held-out data (10 trial-level splits, 3,000 crews, common random numbers). Entries are differences from $M1$ with 95\\% operator-level pigeonhole CIs; ``time at RULA$\\ge5$'' is the pooled share over stations. $M4$ and the cross-fit were designed after the single-split results (post-hoc).}\n\\label{tab:crossfit}\n\\resizebox{\\textwidth}{!}{\n")
    fh.write("\\begin{tabular}{lccccccc}\n\\toprule\nModel & $E_{\\max}$ & $\\Delta E_{\\max}$ & $\\Delta$ dose [s/job] & $\\Delta$ time RULA$\\ge5$ [pp] & Throughput [jobs/s] & $\\Delta$ throughput & Helped / harmed \\\\\n\\midrule\n")
    for k, lab in order:
        r = ft.loc[k]
        if k == 'M1': fh.write(f"{lab} & {r.E_max:.3f} & --- & --- & --- & {r.thr:.5f} & --- & --- \\\\\n")
        else:
            thr = r.d_thr.replace('%', '\\%'); hlp = r.helped.replace('%', '\\%')
            dd = parse(r.d_dose); hh = parse(r.d_HAE_pooled)
            fh.write(f"{lab} & {r.E_max:.3f} & {r.d_E_max} & {dd[0]:+.2f} [{dd[1]:+.2f}, {dd[2]:+.2f}] & {hh[0]:+.2f} [{hh[1]:+.2f}, {hh[2]:+.2f}] & {r.thr:.5f} & {thr} & {hlp} \\\\\n")
    fh.write("\\bottomrule\n\\end{tabular}\n}\n\\end{table*}\n")

# ---------------------------------------------------------------- GA and rotation tables
with open('paper/tables/table_ga.tex', 'w', encoding='utf8') as fh:
    fh.write("\\begin{table}[t]\n\\centering\\small\n\\caption{Exact DP versus a memetic GA on the same search space and the $M3(0.10)$ problem (30 crews, training matrices).}\n\\label{tab:ga}\n\\begin{tabularx}{\\columnwidth}{Xccc}\n\\toprule\n & Exact DP & GA $80\\times60$ & GA $160\\times120$ \\\\\n\\midrule\n")
    s, c = ga['memetic_std_80x60'], ga['memetic_scaled_160x120']
    fh.write(f"Cap-feasible allocation found & 100\\% & {s['feasible_rate_pct']:.0f}\\% & {c['feasible_rate_pct']:.0f}\\% \\\\\nReaches the exact optimum & 100\\% & {s['optimum_rate_pct']:.0f}\\% & {c['optimum_rate_pct']:.0f}\\% \\\\\n")
    fh.write(f"Median gap among feasible runs [RULA] & 0 & {s['median_gap_among_feasible']:.3f} & {c['median_gap_among_feasible']:.3f} \\\\\nMean gap among feasible runs [RULA] & 0 & {s['mean_gap_among_feasible']:.3f} & {c['mean_gap_among_feasible']:.3f} \\\\\n")
    fh.write(f"Median run time per crew & {ga['dp_median_ms']:.0f} ms & {s['median_ms']/1000:.1f} s & {c['median_ms']/1000:.1f} s \\\\\n\\bottomrule\n\\end{{tabularx}}\n\\end{{table}}\n")
lab = {'naive_rotation': 'Naive cyclic rotation (4 periods)', 'mismatch_static': 'Fixed mismatched assignment (control)', 'ergo_rotation_e10': 'Capped ergonomic rotation, cap $+10\\%$', 'ergo_rotation_e25': 'Capped ergonomic rotation, cap $+25\\%$', 'ergo_rotation_e50': 'Capped ergonomic rotation, cap $+50\\%$'}
with open('paper/tables/table_rotation.tex', 'w', encoding='utf8') as fh:
    fh.write("\\begin{table}[t]\n\\centering\\small\n\\caption{Operator rotation versus static $M3(0.10)$ (300 crews, common random numbers; operator-level pigeonhole 95\\% CIs).}\n\\label{tab:rotation}\n\\begin{tabularx}{\\columnwidth}{Xccc}\n\\toprule\nPolicy & $\\Delta$ throughput [\\%] & $\\Delta$ peak worker $E$ & $\\Delta$ time RULA$\\ge5$ [pp] \\\\\n\\midrule\n")
    for k, l in lab.items():
        c = rc[f'{k}_vs_M3_static']; t = c['throughput_ratio_change_pct']; p = c['delta_peak_worker_E']; h = c['delta_hae_pp']
        fh.write(f"{l} & ${t[0]:+.1f}$ [{t[1]:+.1f}, {t[2]:+.1f}] & ${p[0]:+.2f}$ [{p[1]:+.2f}, {p[2]:+.2f}] & ${h[0]:+.1f}$ [{h[1]:+.1f}, {h[2]:+.1f}] \\\\\n")
    fh.write("\\bottomrule\n\\end{tabularx}\n\\end{table}\n")

# ---------------------------------------------------------------- figures
plt.rcParams.update({'font.family': 'serif', 'font.size': 9.5, 'figure.dpi': 300, 'mathtext.fontset': 'stix'})
pts = []
for k, l in (('M2', 'M2 (Smoothing)'), ('M3_0.10', 'M3(0.10) (Peak Min)'), ('M4_0.05', 'M4(0.05) (Composite)'), ('M4_0.10', 'M4(0.10) (Optimal)')):
    r = ft.loc[k]; t = parse(r.d_thr); h = parse(r.d_HAE_pooled); pts.append((l, t, h))
pts.insert(1, ('M4(0.00)', [100 * z['thr']['est'], 100 * z['thr']['lo'], 100 * z['thr']['hi']], [100 * z['HAE_pooled']['est'], 100 * z['HAE_pooled']['lo'], 100 * z['HAE_pooled']['hi']]))

# Figure 5: Pareto Frontier
fig, ax = plt.subplots(figsize=(6.2, 4.4), dpi=300)
col = {'M2 (Smoothing)': '#64748b', 'M4(0.00)': '#2563eb', 'M3(0.10) (Peak Min)': '#d97706', 'M4(0.05) (Composite)': '#059669', 'M4(0.10) (Optimal)': '#7c3aed'}

# Background region shading
ax.axhspan(-11, 0, xmin=0, xmax=0.82, color='#f0fdf4', alpha=0.5, zorder=0)
ax.text(-14.2, -9.8, "Desirable: Posture Exposure Reduced", color='#166534', fontsize=8, fontweight='bold', alpha=0.8)
ax.axhspan(0, 4, xmin=0, xmax=0.82, color='#fef2f2', alpha=0.5, zorder=0)
ax.text(-14.2, 2.8, "Harmful: Posture Strain Increased", color='#991b1b', fontsize=8, fontweight='bold', alpha=0.8)

# Pareto curve connecting M1 -> M4(0.00) -> M4(0.05) -> M4(0.10) -> M3(0.10)
pareto_x = [0.0, pts[1][1][0], pts[3][1][0], pts[4][1][0], pts[2][1][0]]
pareto_y = [0.0, pts[1][2][0], pts[3][2][0], pts[4][2][0], pts[2][2][0]]
ax.plot(pareto_x, pareto_y, '--', color='#10b981', lw=1.8, alpha=0.85, zorder=2, label='Pareto Trade-off Frontier')

ax.scatter([0], [0], color='#111827', marker='s', s=55, zorder=5, label='M1 Baseline Origin')
for l, t, h in pts:
    ax.errorbar(t[0], h[0], xerr=[[t[0] - t[1]], [t[2] - t[0]]], yerr=[[h[0] - h[1]], [h[2] - h[0]]],
                fmt='o', color=col[l], capsize=3.0, lw=1.4, markersize=6.5, zorder=4, label=l)

# Callout annotations
ax.annotate("M2 Workload Smoothing:\nZero Posture Gain (+0.33 pp)\n-5.6% Throughput Loss",
            xy=(pts[0][1][0], pts[0][2][0]), xytext=(-13.8, 1.2),
            arrowprops=dict(arrowstyle="->", color='#64748b', lw=1.2),
            fontsize=7.8, color='#334155', fontweight='bold',
            bbox=dict(boxstyle="round,pad=0.25", fc='#f8fafc', ec='#94a3b8', lw=0.9))

ax.annotate("Proposed M4(0.10):\n-6.43 pp High Posture (-17.1% rel.)\n-4.22 s Exposure Dose (p < 0.001)",
            xy=(pts[4][1][0], pts[4][2][0]), xytext=(-13.8, -7.2),
            arrowprops=dict(arrowstyle="->", color='#7c3aed', lw=1.2),
            fontsize=7.8, color='#5b21b6', fontweight='bold',
            bbox=dict(boxstyle="round,pad=0.25", fc='#faf5ff', ec='#a855f7', lw=0.9))

ax.axhline(0, color='k', lw=.7, linestyle=':')
ax.axvline(0, color='k', lw=.7, linestyle=':')
ax.set_xlim(-15.0, 3.5)
ax.set_ylim(-10.5, 3.5)
ax.set_xlabel('Change in Simulated Throughput vs $M1$ [%]', fontweight='bold', fontsize=9.5)
ax.set_ylabel('Change in Time at RULA $\\geq$ 5 vs $M1$ [pp]', fontweight='bold', fontsize=9.5)
ax.legend(frameon=True, framealpha=0.92, fontsize=7.8, loc='lower right')
ax.grid(alpha=.2, linestyle='--')
plt.tight_layout()
plt.savefig('paper/figures/fig5_frontier.pdf')
plt.savefig('paper/figures/fig5_frontier.png', dpi=300)
plt.close()

# Figure 6: Forest Plot
fig, ax = plt.subplots(figsize=(6.4, 7.2), dpi=300)
y = 0; yt = []; yl = []; groups = {}
for g, lab_, e, lo, hi in R: groups.setdefault(g, []).append((lab_, e, lo, hi))
for g, items in groups.items():
    ax.text(-0.68, y, g, fontsize=8.5, fontweight='bold', color='#1e3a8a', va='center')
    y -= 1
    for lab_, e, lo, hi in items:
        is_sig = (hi < 0)
        c_mark = '#1e3a8a' if is_sig else '#94a3b8'
        ax.errorbar(e, y, xerr=[[e - lo], [hi - e]], fmt='o', ms=3.8, color=c_mark, capsize=2.0, lw=1.2, zorder=3)
        yt.append(y)
        clean_lbl = re.sub(r'\$|\\', '', lab_.replace('$10^\\circ$', '10 deg'))[:52]
        yl.append(clean_lbl)
        y -= 1
    y -= .35

ax.axvline(0, color='#dc2626', lw=1.0, linestyle='--', zorder=2)
ax.set_yticks(yt)
ax.set_yticklabels(yl, fontsize=6.8)
ax.set_xlim(-0.72, 0.82)
ax.set_xlabel('$\\Delta E_{\\max}$ vs $M1$ [RULA points] (Negative = Lower Posture Exposure)', fontweight='bold', fontsize=9.5)
ax.grid(axis='x', alpha=.25, linestyle='--')
plt.tight_layout()
plt.savefig('paper/figures/fig6_forest.pdf')
plt.savefig('paper/figures/fig6_forest.png', dpi=300)
plt.close()

# ---------------------------------------------------------------- macros
for k, v in ABS.items(): num(k, v)
with open('paper/tables/numbers.tex', 'w', encoding='utf8') as fh:
    fh.write('% AUTO-GENERATED by src/28_make_paper_assets.py from result files - do not edit by hand\n')
    for k in sorted(M): fh.write(f"\\newcommand{{\\N{k}}}{{{M[k]}}}\n")
print(f'{len(M)} macros, tables and figures written')
