# v5 pre-declaration (written BEFORE running `src/18_v5_robust_objective.py`)

Goal: test whether noise-aware / smoother optimisation objectives give a larger and more reliable HELD-OUT gain than v3's min-max-of-means M3.
All variants keep the same cycle-time cap (1+0.10)*C_max(M1) computed on raw training durations, the same DAG construction, and are evaluated on held-out data only.

Variants (all reported, whatever the outcome):
- R0  min-max E (v3 M3(0.10)).
- R1  min-max of UCB exposure E + kappa*SE, kappa = 1.0 (SE = pooled within-operation SD / sqrt(n_cell)).  **Declared v5 primary.**
- R2  power-mean surrogate: minimise sum_s E_s^8 (smooth max over stations), raw E.
- R3  power-mean surrogate on UCB exposure, kappa = 1.0.
- R4  minimise total high-exposure dose per job = sum_s sum_{w in s} t*hae (seconds at RULA>=5 per job), raw.
- R5  as R4 on UCB hae (kappa = 1.0).
- Sensitivity only: R1 with kappa in {0.5, 1.5}.

Design: 10 repeated trial-level splits (seeds 0-9), 300 crews per split (sampled from that split's eligible operators), operator-level pigeonhole bootstrap over the 41 operator ids on the stacked crews (B=2000).

Primary v5 contrasts (declared): (a) R1 - M1 on held-out E_max; (b) R1 - R0 on held-out E_max (does noise-awareness improve on v3?).
Secondary: all other variants vs M1 and vs R0 on E_max; held-out dose (seconds at RULA>=5 per job); fraction of crews helped/harmed; held-out C_max.
Decision rule: a variant is called an improvement over R0 only if contrast (b)-type CI excludes 0 AND it is not worse on helped/harmed fractions. No kappa selection on held-out data.

## M4 addendum (declared before running `src/19_v5_m4.py`; no tuning on held-out data)
M4(eps): minimise sum_s [ (E_s/5)^8 + dose_s/5 ] subject to T_s <= (1+eps)*C_max(M1), raw training matrices, eps in {0.05, 0.10} (both reported).
Same 10 splits / 3,000 crews as v5. Comparators re-solved in the same script: M1, R0 (v3 M3(0.10)), R2, R4.
Outcomes: held-out E_max, dose (s at RULA>=5 per job), HAE pooled, CRN-simulated throughput (B=2, 5 reps/crew, shared uniforms across methods), fraction of crews helped/harmed. Operator pigeonhole CIs, B=2000.

## M4eff / ε=0 addendum (declared before running `src/20_v5_m4_eff.py`)
Throughput-aware cap: station effective time Teff = sum t + kappa*sqrt(sum (CV_w * t)^2), kappa = 1 (declared, not tuned), CV_w = pooled within-operation CV of TRAIN durations. M1eff = min over allocations of max Teff. M4eff(eps) = M4 composite objective s.t. Teff_s <= (1+eps)*C_eff(M1eff), eps in {0.05, 0.10}. Also M4(0.00) (raw cap, zero slack).
Same 10 splits / 3,000 crews / CRN throughput as `19_v5_m4.py`. Methods reported: M1, M1eff, M4_0.00, M4_0.05, M4eff_0.05, M4eff_0.10.
Questions: (1) does M1eff beat M1 on throughput? (2) vs M1 and vs M1eff, do M4eff variants keep exposure gains with a smaller throughput cost than M4? (3) how much exposure gain does zero slack give?

## v6 measurement-robustness addendum (declared before running `src/21_v6_rescore.py` / `22_v6_measurement_analysis.py`)
Goal: test whether the exposure result depends on scoring assumptions. Re-score all 217 trials from the raw skeletons (e:/ieom/data/skeleton_npz) with the SAME preprocessing, calibration (alpha_c per camera), scorability flags, split and eligibility as v3, changing ONLY the scoring variant:
 base (reproduction check), mu0 (muscle-use term 0), neck (SDK neck offset 10 deg removed), mean (instance exposure from mean of left/right RULA instead of max), core (central 60% of each segment only), best (mu0 + neck + mean).
For each variant: rebuild matrices, run M1, M3(0.10), M4(0.05), M4(0.10) on the 1,000 v3 crews (seed-0 split), held-out evaluation, operator pigeonhole CIs.
Declared criterion: the v3 conclusion is called "robust to scoring" if M3(0.10)-M1 held-out E_max is negative with CI excluding 0 in base, mu0, neck, mean and best. No variant is dropped from the report.

## M4s (scale-free M4) addendum (declared before running `src/23_v6_m4_scaled.py`)
M4s(eps): minimise sum_s [ (E_s/E1)^8 + dose_s/(D1/6) ], s.t. T_s <= (1+eps)*C_max(M1), where E1 = TRAIN E_max of the crew's M1 allocation and D1 = TRAIN total dose of that allocation (train matrices only, per crew). Nothing else changes. eps in {0.05, 0.10}.
Run on all six scoring variants of v6 (1,000 v3 crews, seed-0 split). Compare with unscaled M4 and M1. No tuning; all variants reported.
