import json
import time
import numpy as np
import sys
import os

sys.path.insert(0, '.')
sys.path.insert(0, 'stage0/scripts')

if len(sys.argv) < 2 or not os.path.exists(sys.argv[1]):
    sys.argv = ['split_dag_v3.py', 'stage0/labels']

from src.ergo.dp_solver import ExactDPSolver
import split_dag_v3 as s

def test_single_crew():
    # Load primary train DAG
    tr, _ = s.split(0)
    B = s.before_matrix(tr)
    rel = (B == len(tr))
    C = s.closure(rel)

    solver = ExactDPSolver(C, 6, 6)
    maps, allocs = solver.count_allocations()
    assert maps == 401307
    assert allocs == 401307 * 720

    with open('results/stage3_segments/train_optimization_matrices.json') as f:
        d = json.load(f)

    t_mat = np.array(d['t_train_matrix_seconds'])
    e_mat = np.array(d['E_train_matrix_rula'])

    crew = [0, 1, 2, 3, 4, 5]
    t0 = time.time()
    res = solver.solve_crew(t_mat[crew, :], e_mat[crew, :])
    elapsed = time.time() - t0

    assert 'M1' in res
    assert 'M2' in res
    assert 'M3_0.10' in res
    assert res['M1']['c_max'] > 0
    assert res['M3_0.10']['e_max'] > 0

if __name__ == '__main__':
    test_single_crew()
