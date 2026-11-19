# Research Progress Dashboard — IEOM 2026 Paper 1

| Stage | Status | Gate(s) | Key Verified Output |
|---|---|---|---|
| S0: Data & Train DAG | COMPLETED | G1', G2', G3', G5'(RULA) | 217 trials, 642,268 frames, 75 order ideals, 18/18 unit tests |
| S1: Colab & Drive Bootstrap | COMPLETED | G1' (Drive verify), G5'(RULA) | 217/217 .npz verified on Drive; 18/18 pytest passed on Colab |
| S2: Calibration & Posture Scoring | COMPLETED | G4'(25/41), G5', G8' policy | 217 trials scored, 3,176 scorable ops, G4' PASS (25 eligible ops >= 12) |
| S3: Segmentation & Split | COMPLETED | Zero-leakage check | 144 train / 73 held-out matrices (25x17, 0 NaNs), mixed model beta=-0.0577 |
| S4: Exact DP Optimization | COMPLETED | G6' (PASS) | 1,000 crews solved (M1, M2, M3 sweep), G6' 100% brute-force verified, 401,307 maps |
| S5: SimPy DES | COMPLETED | 30-crew benchmark (PASS) | 1,000 crews x 10 reps (60,000 runs), M1 X=0.0530 vs M3(0.10) X=0.0511, E_max=4.929 |
| S6: Bootstrap & Sensitivities | COMPLETED | G7' (PASS) | Owen pigeonhole coverage 94.4% (vs 10.7% naive); Delta_E = -0.207 [-0.434, -0.041], Delta_HAE = -8.33% [-19.8%, +0.4%]; 18-variant sensitivity matrix |
| S7: Figures, Tables & Paper | COMPLETED | Scientific Audit (PASS 42/42) | Fig 1–4 (300 DPI PNG & PDF), Table 1–3 + Appendix, compiled camera-ready PDF, 0 number mismatches |
