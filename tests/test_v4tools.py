"""Tests for the v4 toolkit: reproduces frozen v3 inputs/allocations, analytic evaluator == DES posture metric,
variance-smoothing baseline dominates other methods on its own objective, bootstrap sanity."""
import json, sys
import numpy as np, pandas as pd
import pytest
sys.path.insert(0, '.')
from src.ergo import v4tools as V
from src.ergo.dp_solver import ExactDPSolver

@pytest.fixture(scope='module')
def ctx():
    D = V.build(0)
    return D, ExactDPSolver(V.dag_closure(0)), json.load(open('results/stage4_dp/crew_definitions.json'))

def test_matrices_match_v3(ctx):
    D, _, _ = ctx
    m = json.load(open('results/stage3_segments/train_optimization_matrices.json'))
    assert D['elig'] == m['eligible_operators']
    assert np.abs(D['t'] - np.array(m['t_train_matrix_seconds'])).max() < 2e-3
    assert np.abs(D['e'] - np.array(m['E_train_matrix_rula'])).max() < 2e-3

def test_allocations_match_v3_and_analytic_equals_des(ctx):
    D, solver, crews = ctx
    a = pd.read_parquet('results/stage4_dp/dp_allocations_1000crews.parquet'); a = a[a.dag == 'primary_train_seed0_100']
    s = pd.read_parquet('results/stage5_simpy/simpy_1000crews_summary.parquet')
    for cid in (0, 17, 333, 999):
        crew = crews[cid]['crew_indices']
        R = V.solve_m1_m3(solver, D['t'][crew], D['e'][crew], (0.10,))
        for m in ('M1', 'M3_0.10'):
            r = a[(a.crew_id == cid) & (a.method == m)].iloc[0]
            assert list(R[m][0]) == list(r.x_station_of_op) and [D['elig'][crew[j]] for j in R[m][1]] == list(r.y_operator_id)
            ev = V.evaluate(R[m][0], [crew[j] for j in R[m][1]], D)
            assert abs(ev['E_max'] - s[(s.crew_id == cid) & (s.method == m)].heldout_E_max.iloc[0]) < 0.02

def test_variance_baseline_minimises_variance(ctx):
    D, solver, crews = ctx
    for cid in (1, 2, 3, 4, 5):
        crew = crews[cid]['crew_indices']; t, e = D['t'][crew], D['e'][crew]
        def var(x, y):
            T = np.array([sum(t[y[s], a] for a in range(17) if x[a] == s) for s in range(6)]); return ((T - T.mean()) ** 2).sum()
        R = V.solve_m1_m3(solver, t, e, (0.10,)); xv, yv, _ = V.solve_m2_variance(solver, t, e)
        assert var(xv, yv) <= var(*R['M1'][:2]) + 1e-9
        assert var(xv, yv) <= var(*R['M3_0.10'][:2]) + 1e-9

def test_opmatch_keeps_partition_and_cap(ctx):
    D, solver, crews = ctx
    crew = crews[7]['crew_indices']; t, e = D['t'][crew], D['e'][crew]
    R = V.solve_m1_m3(solver, t, e, (0.10,)); x1, y1, cm1 = R['M1']
    x, perm = V.opmatch_only(t, e, x1, cm1, 0.10)
    assert list(x) == list(x1) and sorted(perm) == list(range(6))
    T = [sum(t[perm[s], a] for a in range(17) if x[a] == s) for s in range(6)]
    assert max(T) <= 1.1 * cm1 + 1e-9

def test_pigeonhole_recovers_known_mean_and_ratio():
    rng = np.random.default_rng(0); n = 25
    crews = np.array([rng.choice(n, 6, replace=False) for _ in range(500)])
    a = rng.normal(0, .1, n); d = -0.3 + a[crews].sum(1) + rng.normal(0, .05, 500)
    r = V.pigeonhole(crews, n, d, B=500)
    assert r['ci'][0] < -0.3 < r['ci'][1] + 0.2 and abs(r['point'] - d.mean()) < 1e-12
    r2 = V.pigeonhole(crews, n, np.full(500, 0.1), den=np.full(500, 1.0), B=200)
    assert abs(r2['ci'][0] - 0.1) < 1e-9

def test_holm_monotone():
    adj = V.holm({'a': .01, 'b': .02, 'c': .5})
    assert adj['a'] == pytest.approx(.03) and adj['b'] == pytest.approx(.04) and adj['c'] == pytest.approx(.5)
