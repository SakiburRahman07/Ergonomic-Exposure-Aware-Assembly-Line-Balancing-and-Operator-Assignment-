import json
import time
import numpy as np
import sys

sys.path.insert(0, '.')
sys.path.insert(0, 'stage0/scripts')

from src.ergo.dp_solver import ExactDPSolver
import split_dag_v3 as s

# Load primary train DAG
tr, _ = s.split(0)
B = s.before_matrix(tr)
rel = (B == len(tr))
C = s.closure(rel)

solver = ExactDPSolver(C, 6, 6)
maps, allocs = solver.count_allocations()
print(f"Maps: {maps:,} Allocations: {allocs:,}")

with open('results/stage3_segments/train_optimization_matrices.json') as f:
    d = json.load(f)

t_mat = np.array(d['t_train_matrix_seconds'])
e_mat = np.array(d['E_train_matrix_rula'])

crew = [0, 1, 2, 3, 4, 5]
t0 = time.time()
res = solver.solve_crew(t_mat[crew, :], e_mat[crew, :])
elapsed = time.time() - t0

print(f"Crew solved in: {elapsed:.3f} s")
print(f"LB1: {res['lb1']:.2f} s, LB2: {res['lb2']:.2f} s, Op9 binding: {res['is_op9_binding']}")
print(f"M1: C_max = {res['M1']['c_max']:.2f} s, E_max = {res['M1']['e_max']:.3f}, eff = {res['M1']['eff_ratio']:.2f}, op9 isolated = {res['M1']['op9_station_isolated']}")
print(f"M2: C_max = {res['M2']['c_max']:.2f} s, E_max = {res['M2']['e_max']:.3f}, sum_T2 = {res['M2']['sum_t2']:.1f}")
for eps in [0.0, 0.05, 0.10, 0.20]:
    key = f"M3_{eps:.2f}"
    print(f"{key}: C_max = {res[key]['c_max']:.2f} s (cap <= {(1+eps)*res['M1']['c_max']:.2f}), E_max = {res[key]['e_max']:.3f}")
print(f"M3_inf: C_max = {res['M3_inf']['c_max']:.2f} s, E_max = {res['M3_inf']['e_max']:.3f}")
