"""Self-test of the expert-validation analysis on SYNTHETIC ratings (no real rating exists yet): the code must recover known agreement/bias."""
import importlib.util, sys
import numpy as np, pandas as pd
sys.path.insert(0, '.')
spec = importlib.util.spec_from_file_location('val27', 'src/27_expert_validation_analysis.py'); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)


def make(n=100, seed=0):
    rng = np.random.default_rng(seed)
    key = pd.DataFrame({'item_id': [f'I{i:03d}' for i in range(n)], 'camera': rng.choice(['A', 'B'], n), 'kind': rng.choice(['worst', 'random'], n)})
    g = rng.integers(3, 8, n)
    for c in ['neck', 'trunk', 'ua_L', 'ua_R', 'la_L', 'la_R', 'wr_L', 'wr_R']: key['sk_' + c] = rng.integers(1, 4, n)
    key['sk_grand_L'] = g; key['sk_grand_R'] = np.clip(g + rng.integers(-1, 2, n), 1, 7)
    return key


def rater(key, bias=0, noise=0.0, seed=1):
    rng = np.random.default_rng(seed); r = pd.DataFrame({'item_id': key.item_id})
    for name, (c, s) in V.PAIRS.items(): r[c] = np.clip(np.rint(key[s] - bias + rng.normal(0, noise, len(key))), 1, 7)
    return r


def test_perfect_agreement_meets_all_criteria():
    key = make(); res = V.analyze(key, [rater(key, 0, 0.0, 1), rater(key, 0, 0.0, 2)])
    g = res['skeleton_vs_human']['grand_worst']
    assert g['within_1_pct'] == 100 and abs(g['bias_sk_minus_rater']) < 1e-9 and g['kappa_RULA_ge5'] > 0.99 and res['all_criteria_met']
    assert res['inter_rater']['grand_L']['qwk'] > 0.99 and res['inter_rater']['grand_L']['icc21'] > 0.99


def test_known_bias_is_detected_and_fails_c2():
    key = make(); res = V.analyze(key, [rater(key, bias=1, noise=0.0)])          # rater scores one point LOWER than skeleton
    g = res['skeleton_vs_human']['grand_worst']
    assert 0.7 < g['bias_sk_minus_rater'] < 1.3 and res['criteria']['C2_abs_bias_le_0.5'] is False and not res['all_criteria_met']


def test_noise_lowers_agreement_monotonically():
    key = make(); a = V.analyze(key, [rater(key, 0, 0.3)])['skeleton_vs_human']['grand_worst']['qwk_vs_rounded_rater']
    b = V.analyze(key, [rater(key, 0, 1.5)])['skeleton_vs_human']['grand_worst']['qwk_vs_rounded_rater']
    assert a > b


def test_kappa_and_icc_edge_cases():
    assert V.qwk([1, 2, 3, 4], [1, 2, 3, 4]) == 1.0
    assert abs(V.cohen_kappa([1, 1, 0, 0], [1, 1, 0, 0]) - 1.0) < 1e-12
    M = np.c_[np.arange(10.0), np.arange(10.0)]; assert V.icc21(M) > 0.999
