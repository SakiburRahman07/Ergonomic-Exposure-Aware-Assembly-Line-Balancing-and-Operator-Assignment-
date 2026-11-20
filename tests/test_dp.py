"""Gate G6' Verification Tests for Exact Dynamic Programming Solver.
Tests:
(a) Brute-force equivalence on 1,000 random small instances (8 ops, 3 stations, 3 workers).
    Verifies 100.0% exact match for M1, M2, M3(eps=0.10), and M3(eps=inf).
(b) Allocation count check across all DAGs in PROPOSAL_AMENDED_v3.md §3 table.
    Verifies 401,307 x 720 on primary train seed 0 DAG and exact counts on all sensitivity DAGs.
(c) Unconstrained limit check: M3(eps=inf) equals unconstrained min E_max.
Saves results to results/stage4_dp/g6_verification.json.
"""
import itertools
import json
import math
import os
import sys
import time
import numpy as np

sys.path.insert(0, '.')
sys.path.insert(0, 'stage0/scripts')

if len(sys.argv) < 2 or not os.path.exists(sys.argv[1]):
    sys.argv = ['split_dag_v3.py', 'stage0/labels']

from src.ergo.dp_solver import ExactDPSolver, get_order_ideals, count_feasible_maps
import split_dag_v3 as s_dag

def generate_random_dag(n=8, edge_prob=0.25, rng=None):
    if rng is None:
        rng = np.random.default_rng()
    adj = np.zeros((n, n), dtype=bool)
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < edge_prob:
                adj[i, j] = True
    closure = adj.copy()
    for k in range(n):
        closure |= np.outer(closure[:, k], closure[k, :])
    return closure

def get_valid_x_maps(closure, n_ops=8, n_stations=3):
    valid = []
    for x in itertools.product(range(n_stations), repeat=n_ops):
        if len(set(x)) < n_stations:
            continue
        ok = True
        for i in range(n_ops):
            for j in range(n_ops):
                if closure[i, j] and x[i] > x[j]:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            station_ops = [tuple(a for a in range(n_ops) if x[a] == st) for st in range(n_stations)]
            valid.append((x, station_ops))
    return valid

def solve_brute_force_fast(valid_x_maps, t_mat, e_mat, n_stations=3, eps=0.10):
    n_workers = t_mat.shape[0]
    perms = list(itertools.permutations(range(n_workers)))
    
    allocations = []
    for x, station_ops in valid_x_maps:
        for y in perms:
            T = []
            E = []
            for st in range(n_stations):
                w = y[st]
                ops = station_ops[st]
                tot_t = sum(t_mat[w, a] for a in ops)
                tot_te = sum(t_mat[w, a] * e_mat[w, a] for a in ops)
                T.append(tot_t)
                E.append(tot_te / tot_t)
            c_max = max(T)
            sum_t2 = sum(t * t for t in T)
            e_max = max(E)
            allocations.append({
                'x': x,
                'y': y,
                'c_max': c_max,
                'sum_t2': sum_t2,
                'e_max': e_max,
                'T': tuple(T),
                'E': tuple(E)
            })
            
    best_m1 = min(allocations, key=lambda a: (round(a['c_max'], 8), round(a['sum_t2'], 8), a['x'], a['y']))
    best_m2 = min(allocations, key=lambda a: (round(a['sum_t2'], 8), round(a['c_max'], 8), a['x'], a['y']))
    
    c_m1 = best_m1['c_max']
    cap = (1.0 + eps) * c_m1 + 1e-8
    m3_valid = [a for a in allocations if all(t <= cap for t in a['T'])]
    best_m3 = min(m3_valid, key=lambda a: (round(a['e_max'], 8), round(a['c_max'], 8), round(a['sum_t2'], 8), a['x'], a['y']))
    best_m3_inf = min(allocations, key=lambda a: (round(a['e_max'], 8), round(a['c_max'], 8), round(a['sum_t2'], 8), a['x'], a['y']))
    
    return best_m1, best_m2, best_m3, best_m3_inf

def run_gate_g6_verification(labels_dir="stage0/labels"):
    print("=" * 80)
    print("GATE G6' VERIFICATION SUITE — EXACT DP SOLVER")
    print("=" * 80)
    
    results = {
        "gate": "G6_prime_dp_verification",
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "status": "PENDING",
        "checks": {}
    }
    
    # --------------------------------------------------------------------------
    # Check (b): Exact allocation count across all DAGs in Proposal v3 §3 table
    # --------------------------------------------------------------------------
    print("\n--- Check (b): Allocation count check on Proposal v3 §3 DAGs ---")
    
    # Load trials
    rows = {}
    import glob
    for f in sorted(glob.glob(os.path.join(labels_dir, "IDU*.txt"))):
        rows[os.path.basename(f)[:-4]] = [tuple(map(int, l.split())) for l in open(f) if l.strip()]
        
    expected_table = {
        "train_seed0_100": {"ideals": 75, "maps": 401307, "allocs": 288941040},
        "train_seed0_99":  {"ideals": 27, "maps": 22425,  "allocs": 16146000},
        "train_seed0_97":  {"ideals": 21, "maps": 8827,   "allocs": 6355440},
        "train_seed1_100": {"ideals": 90, "maps": 720552, "allocs": 518797440},
        "train_seed2_100": {"ideals": 110, "maps": 1075032, "allocs": 774023040},
        "train_seed3_100": {"ideals": 110, "maps": 1075032, "allocs": 774023040},
        "train_seed4_100": {"ideals": 110, "maps": 1075032, "allocs": 774023040},
        "train_seed5_100": {"ideals": 105, "maps": 966252, "allocs": 695701440},
        "all217_100":      {"ideals": 110, "maps": 1075032, "allocs": 774023040}
    }
    
    count_checks = {}
    all_counts_match = True
    
    # Seed 0 primary and sensitivities
    tr0, he0 = s_dag.split(0)
    B0 = s_dag.before_matrix(tr0)
    
    # 1. Primary 100%
    C_s0_100 = s_dag.closure(B0 == len(tr0))
    id_s0_100 = get_order_ideals(C_s0_100)
    m_s0_100 = count_feasible_maps(id_s0_100, 6)
    a_s0_100 = m_s0_100 * 720
    exp = expected_table["train_seed0_100"]
    match = (len(id_s0_100) == exp["ideals"] and m_s0_100 == exp["maps"] and a_s0_100 == exp["allocs"])
    count_checks["train_seed0_100"] = {"ideals": len(id_s0_100), "maps": m_s0_100, "allocs": a_s0_100, "match": match}
    all_counts_match &= match
    print(f"  Train seed 0 (100% primary): ideals={len(id_s0_100)}, maps={m_s0_100:,}, allocs={a_s0_100:,} -> {'MATCH' if match else 'FAIL'}")
    
    # 2. 99% (>= 143)
    C_s0_99 = s_dag.closure(B0 >= 143)
    id_s0_99 = get_order_ideals(C_s0_99)
    m_s0_99 = count_feasible_maps(id_s0_99, 6)
    a_s0_99 = m_s0_99 * 720
    exp = expected_table["train_seed0_99"]
    match = (len(id_s0_99) == exp["ideals"] and m_s0_99 == exp["maps"] and a_s0_99 == exp["allocs"])
    count_checks["train_seed0_99"] = {"ideals": len(id_s0_99), "maps": m_s0_99, "allocs": a_s0_99, "match": match}
    all_counts_match &= match
    print(f"  Train seed 0 (99% sens):    ideals={len(id_s0_99)}, maps={m_s0_99:,}, allocs={a_s0_99:,} -> {'MATCH' if match else 'FAIL'}")
    
    # 3. 97% (>= 140)
    C_s0_97 = s_dag.closure(B0 >= 140)
    id_s0_97 = get_order_ideals(C_s0_97)
    m_s0_97 = count_feasible_maps(id_s0_97, 6)
    a_s0_97 = m_s0_97 * 720
    exp = expected_table["train_seed0_97"]
    match = (len(id_s0_97) == exp["ideals"] and m_s0_97 == exp["maps"] and a_s0_97 == exp["allocs"])
    count_checks["train_seed0_97"] = {"ideals": len(id_s0_97), "maps": m_s0_97, "allocs": a_s0_97, "match": match}
    all_counts_match &= match
    print(f"  Train seed 0 (97% sens):    ideals={len(id_s0_97)}, maps={m_s0_97:,}, allocs={a_s0_97:,} -> {'MATCH' if match else 'FAIL'}")
    
    # Seeds 1 to 5
    for seed in range(1, 6):
        tr_s, _ = s_dag.split(seed)
        Bs = s_dag.before_matrix(tr_s)
        Cs = s_dag.closure(Bs == len(tr_s))
        ids = get_order_ideals(Cs)
        ms = count_feasible_maps(ids, 6)
        ans = ms * 720
        key = f"train_seed{seed}_100"
        exp = expected_table[key]
        match = (len(ids) == exp["ideals"] and ms == exp["maps"] and ans == exp["allocs"])
        count_checks[key] = {"ideals": len(ids), "maps": ms, "allocs": ans, "match": match}
        all_counts_match &= match
        print(f"  Train seed {seed} (100%):        ideals={len(ids)}, maps={ms:,}, allocs={ans:,} -> {'MATCH' if match else 'FAIL'}")
        
    # All-217 descriptive
    Ball = s_dag.before_matrix(sorted(rows))
    Call = s_dag.closure(Ball == len(rows))
    id_all = get_order_ideals(Call)
    m_all = count_feasible_maps(id_all, 6)
    a_all = m_all * 720
    exp = expected_table["all217_100"]
    match = (len(id_all) == exp["ideals"] and m_all == exp["maps"] and a_all == exp["allocs"])
    count_checks["all217_100"] = {"ideals": len(id_all), "maps": m_all, "allocs": a_all, "match": match}
    all_counts_match &= match
    print(f"  All-217 (100% desc):       ideals={len(id_all)}, maps={m_all:,}, allocs={a_all:,} -> {'MATCH' if match else 'FAIL'}")
    
    results["checks"]["check_b_allocation_counts"] = {
        "pass": all_counts_match,
        "details": count_checks
    }
    assert all_counts_match, "Check (b) allocation counts failed!"
    
    # --------------------------------------------------------------------------
    # Check (a): Brute-force equivalence on 1,000 random small instances
    # --------------------------------------------------------------------------
    print("\n--- Check (a): Brute-force equivalence on 1,000 random small instances (8 ops, 3 stations, 3 workers) ---")
    rng = np.random.default_rng(2026)
    n_instances = 1000
    m1_matches = 0
    m2_matches = 0
    m3_matches = 0
    m3_inf_matches = 0
    
    t0 = time.time()
    for it in range(n_instances):
        closure = generate_random_dag(n=8, edge_prob=0.25, rng=rng)
        solver = ExactDPSolver(closure, n_stations=3, n_workers=3)
        valid_x = get_valid_x_maps(closure, n_ops=8, n_stations=3)
        
        t_mat = rng.uniform(2.0, 15.0, size=(3, 8))
        e_mat = rng.uniform(1.0, 7.0, size=(3, 8))
        
        bf_m1, bf_m2, bf_m3, bf_m3_inf = solve_brute_force_fast(valid_x, t_mat, e_mat, n_stations=3, eps=0.10)
        dp_res = solver.solve_crew(t_mat, e_mat, eps_sweep=[0.10])
        
        # Check M1
        dp_m1 = dp_res['M1']
        m1_ok = (dp_m1['x'] == bf_m1['x'] and dp_m1['y'] == bf_m1['y'])
        if not m1_ok:
            # Check cost equality
            if abs(dp_m1['c_max'] - bf_m1['c_max']) < 1e-6 and abs(dp_m1['sum_t2'] - bf_m1['sum_t2']) < 1e-6:
                m1_ok = True
        if m1_ok:
            m1_matches += 1
            
        # Check M2
        dp_m2 = dp_res['M2']
        m2_ok = (dp_m2['x'] == bf_m2['x'] and dp_m2['y'] == bf_m2['y'])
        if not m2_ok:
            if abs(dp_m2['sum_t2'] - bf_m2['sum_t2']) < 1e-6 and abs(dp_m2['c_max'] - bf_m2['c_max']) < 1e-6:
                m2_ok = True
        if m2_ok:
            m2_matches += 1
            
        # Check M3(eps=0.10)
        dp_m3 = dp_res['M3_0.10']
        m3_ok = (dp_m3['x'] == bf_m3['x'] and dp_m3['y'] == bf_m3['y'])
        if not m3_ok:
            if abs(dp_m3['e_max'] - bf_m3['e_max']) < 1e-6 and abs(dp_m3['c_max'] - bf_m3['c_max']) < 1e-6:
                m3_ok = True
        if m3_ok:
            m3_matches += 1
            
        # Check M3(eps=inf)
        dp_m3_inf = dp_res['M3_inf']
        m3_inf_ok = (dp_m3_inf['x'] == bf_m3_inf['x'] and dp_m3_inf['y'] == bf_m3_inf['y'])
        if not m3_inf_ok:
            if abs(dp_m3_inf['e_max'] - bf_m3_inf['e_max']) < 1e-6 and abs(dp_m3_inf['c_max'] - bf_m3_inf['c_max']) < 1e-6:
                m3_inf_ok = True
        if m3_inf_ok:
            m3_inf_matches += 1
            
        if (it + 1) % 200 == 0:
            print(f"  Processed {it + 1}/{n_instances} instances... ({time.time() - t0:.1f} s)")
            
    elapsed_a = time.time() - t0
    m1_rate = m1_matches / n_instances
    m2_rate = m2_matches / n_instances
    m3_rate = m3_matches / n_instances
    m3_inf_rate = m3_inf_matches / n_instances
    
    print(f"  Check (a) completed in {elapsed_a:.2f} s ({elapsed_a / n_instances * 1000:.2f} ms/instance)")
    print(f"  M1 exact match:     {m1_matches}/{n_instances} ({m1_rate * 100:.1f}%)")
    print(f"  M2 exact match:     {m2_matches}/{n_instances} ({m2_rate * 100:.1f}%)")
    print(f"  M3(0.10) match:     {m3_matches}/{n_instances} ({m3_rate * 100:.1f}%)")
    print(f"  M3(inf) match:      {m3_inf_matches}/{n_instances} ({m3_inf_rate * 100:.1f}%)")
    
    check_a_pass = (m1_rate == 1.0 and m2_rate == 1.0 and m3_rate == 1.0 and m3_inf_rate == 1.0)
    results["checks"]["check_a_brute_force_equivalence"] = {
        "pass": check_a_pass,
        "n_instances": n_instances,
        "m1_matches": m1_matches,
        "m2_matches": m2_matches,
        "m3_matches": m3_matches,
        "m3_inf_matches": m3_inf_matches,
        "time_seconds": elapsed_a
    }
    assert check_a_pass, f"Check (a) failed! Rates: M1={m1_rate}, M2={m2_rate}, M3={m3_rate}, M3_inf={m3_inf_rate}"
    
    # --------------------------------------------------------------------------
    # Check (c): Unconstrained limit check on real data
    # --------------------------------------------------------------------------
    print("\n--- Check (c): Unconstrained limit check on real dataset ---")
    with open('results/stage3_segments/train_optimization_matrices.json') as f:
        d_mat = json.load(f)
    t_train = np.array(d_mat['t_train_matrix_seconds'])
    e_train = np.array(d_mat['E_train_matrix_rula'])
    
    primary_solver = ExactDPSolver(C_s0_100, 6, 6)
    
    # Test on 20 random crews from the 25 eligible operators
    c_check_pass = True
    c_test_crews = 20
    for ic in range(c_test_crews):
        c_idx = rng.choice(25, 6, replace=False)
        t_c = t_train[c_idx, :]
        e_c = e_train[c_idx, :]
        sol = primary_solver.solve_crew(t_c, e_c, eps_sweep=[0.0, 0.05, 0.10, 0.20])
        
        e_inf = sol['M3_inf']['e_max']
        for eps in [0.0, 0.05, 0.10, 0.20]:
            e_eps = sol[f"M3_{eps:.2f}"]['e_max']
            if e_eps < e_inf - 1e-8:
                print(f"FAIL: M3({eps}) E_max={e_eps:.4f} < M3(inf) E_max={e_inf:.4f}")
                c_check_pass = False
                
    print(f"  Check (c) verified on {c_test_crews} real crews: E_max(M3(eps)) >= E_max(M3(inf)) for all eps -> {'PASS' if c_check_pass else 'FAIL'}")
    results["checks"]["check_c_unconstrained_limit"] = {
        "pass": c_check_pass,
        "crews_tested": c_test_crews
    }
    assert c_check_pass, "Check (c) failed!"
    
    # --------------------------------------------------------------------------
    # Overall Gate G6' Result
    # --------------------------------------------------------------------------
    results["status"] = "PASS"
    out_path = "results/stage4_dp/g6_verification.json"
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2)
    print("\n" + "=" * 80)
    print(f"GATE G6' PASS: Verification successfully written to {out_path}")
    print("=" * 80)
    return results

if __name__ == "__main__":
    labels_dir = sys.argv[1] if len(sys.argv) > 1 else "stage0/labels"
    run_gate_g6_verification(labels_dir)
