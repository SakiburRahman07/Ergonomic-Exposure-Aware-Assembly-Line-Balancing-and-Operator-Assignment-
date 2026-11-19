"""Exact Dynamic Programming Solver for Assembly Line Balancing and Worker Assignment.
Enforces PROPOSAL_AMENDED_v3.md §4 formulation:
- 17 operations, 6 stations, 6 workers.
- Exact DP over order ideals of precedence DAG.
- M1: minimize C_max, tie: min sum T_s^2, tie: lexicographical (x, y).
- M2: minimize sum T_s^2, tie: min C_max, tie: lexicographical (x, y).
- M3(eps): minimize E_max s.t. T_s <= (1 + eps) * C_max(M1); tie: min C_max, tie: min sum T_s^2, tie: (x, y).
- M3(eps=inf): unconstrained min E_max.
- Fast Numba core with flat arrays for millisecond execution.
"""
import itertools
import math
import numpy as np
import numba

def transitive_closure(adj):
    """Computes transitive closure of an adjacency matrix."""
    n = adj.shape[0]
    C = adj.copy().astype(bool)
    for k in range(n):
        C |= np.outer(C[:, k], C[k, :])
    return C

def transitive_reduction(closure):
    """Computes transitive reduction (Hasse diagram) of a strict order closure."""
    n = closure.shape[0]
    red = closure.copy()
    for i in range(n):
        for j in range(n):
            if closure[i, j]:
                for k in range(n):
                    if closure[i, k] and closure[k, j]:
                        red[i, j] = False
                        break
    return red

def get_order_ideals(closure):
    """
    Computes all down-closed sets (order ideals) given strict closure C[i, j] (i must precede j).
    Returns sorted list of integer bitmasks.
    """
    n = closure.shape[0]
    pm = [sum(1 << i for i in range(n) if closure[i, j]) for j in range(n)]
    allm = np.arange(1 << n, dtype=np.int64)
    ok = np.ones(1 << n, bool)
    for j in range(n):
        ok &= (((allm >> j) & 1) == 0) | ((allm & pm[j]) == pm[j])
    return sorted([int(x) for x in allm[ok]])

def count_feasible_maps(ideals, n_stations=6):
    """
    Counts chains of order ideals empty = D0 < D1 < ... < D_K = full.
    This equals the number of feasible surjective task-station maps.
    """
    n_ops = int(round(math.log2(max(ideals) + 1)))
    full = (1 << n_ops) - 1
    idx = {d: i for i, d in enumerate(ideals)}
    arr = np.array(ideals, dtype=np.int64)
    f = [0] * len(ideals)
    f[idx[0]] = 1
    for _ in range(n_stations):
        g = [0] * len(ideals)
        for ip, dp in enumerate(ideals):
            m = ((arr & dp) == arr) & (arr != dp)
            g[ip] = sum(f[i] for i in np.nonzero(m)[0])
        f = g
    return f[idx[full]]

@numba.njit
def _run_dp_numba_core(
    n_stations, n_workers, n_ideals, full_ideal_idx,
    outgoing_offsets, outgoing_counts, trans_to_ideal,
    T_table, E_table, max_T, max_E, obj_mode
):
    """
    Numba JIT core for layered additive DP.
    obj_mode: 0 for sum_t2 primary (M1 check / M2), 1 for c_max primary.
    Returns:
    (final_c1, final_c2, p_ideal, p_mask, p_worker, p_trans)
    """
    n_masks = 1 << n_workers
    cost = np.full((n_stations + 1, n_ideals, n_masks), 1e30, dtype=np.float64)
    sec_cost = np.full((n_stations + 1, n_ideals, n_masks), 1e30, dtype=np.float64)
    p_ideal = np.full((n_stations + 1, n_ideals, n_masks), -1, dtype=np.int32)
    p_mask = np.full((n_stations + 1, n_ideals, n_masks), -1, dtype=np.int32)
    p_worker = np.full((n_stations + 1, n_ideals, n_masks), -1, dtype=np.int32)
    p_trans = np.full((n_stations + 1, n_ideals, n_masks), -1, dtype=np.int32)
    
    cost[0, 0, 0] = 0.0
    sec_cost[0, 0, 0] = 0.0
    
    for s in range(n_stations):
        for di in range(n_ideals):
            offset = outgoing_offsets[di]
            count = outgoing_counts[di]
            if count == 0:
                continue
            for m in range(n_masks):
                c1 = cost[s, di, m]
                if c1 >= 1e29:
                    continue
                c2 = sec_cost[s, di, m]
                
                for idx in range(offset, offset + count):
                    dj = trans_to_ideal[idx]
                    for w in range(n_workers):
                        if not ((m >> w) & 1):
                            t_val = T_table[idx, w]
                            e_val = E_table[idx, w]
                            if t_val > max_T + 1e-9 or e_val > max_E + 1e-9:
                                continue
                            new_m = m | (1 << w)
                            
                            if obj_mode == 0:  # sum_t2 primary
                                nc1 = c1 + t_val * t_val
                                nc2 = c2 if c2 > t_val else t_val
                            else:  # c_max primary
                                nc1 = c1 if c1 > t_val else t_val
                                nc2 = c2 + t_val * t_val
                                
                            cur_c1 = cost[s + 1, dj, new_m]
                            cur_c2 = sec_cost[s + 1, dj, new_m]
                            
                            update = False
                            if nc1 < cur_c1 - 1e-9:
                                update = True
                            elif abs(nc1 - cur_c1) <= 1e-9:
                                if nc2 < cur_c2 - 1e-9:
                                    update = True
                                elif abs(nc2 - cur_c2) <= 1e-9:
                                    # Deterministic tie-break: smaller worker, then smaller trans
                                    cur_w = p_worker[s + 1, dj, new_m]
                                    if w < cur_w:
                                        update = True
                                    elif w == cur_w:
                                        if idx < p_trans[s + 1, dj, new_m]:
                                            update = True
                                            
                            if update:
                                cost[s + 1, dj, new_m] = nc1
                                sec_cost[s + 1, dj, new_m] = nc2
                                p_ideal[s + 1, dj, new_m] = di
                                p_mask[s + 1, dj, new_m] = m
                                p_worker[s + 1, dj, new_m] = w
                                p_trans[s + 1, dj, new_m] = idx

    final_c1 = cost[n_stations, full_ideal_idx, n_masks - 1]
    final_c2 = sec_cost[n_stations, full_ideal_idx, n_masks - 1]
    return final_c1, final_c2, p_ideal, p_mask, p_worker, p_trans

class ExactDPSolver:
    def __init__(self, closure, n_stations=6, n_workers=6):
        self.closure = closure.astype(bool)
        self.n_ops = closure.shape[0]
        self.n_stations = n_stations
        self.n_workers = n_workers
        self.ideals = get_order_ideals(self.closure)
        self.n_ideals = len(self.ideals)
        self.ideal_to_idx = {d: i for i, d in enumerate(self.ideals)}
        self.full_mask = (1 << self.n_ops) - 1
        self.full_ideal_idx = self.ideal_to_idx[self.full_mask]
        
        # Build transitions
        self.transitions = []
        outgoing_counts = [0] * self.n_ideals
        for i, di in enumerate(self.ideals):
            cnt = 0
            for j, dj in enumerate(self.ideals):
                if di != dj and (di & dj) == di:
                    diff = dj ^ di
                    op_indices = [a for a in range(self.n_ops) if (diff >> a) & 1]
                    self.transitions.append((i, j, diff, tuple(op_indices)))
                    cnt += 1
            outgoing_counts[i] = cnt
            
        self.n_transitions = len(self.transitions)
        self.outgoing_offsets = np.zeros(self.n_ideals, dtype=np.int32)
        self.outgoing_counts = np.array(outgoing_counts, dtype=np.int32)
        cur_off = 0
        for i in range(self.n_ideals):
            self.outgoing_offsets[i] = cur_off
            cur_off += self.outgoing_counts[i]
            
        self.trans_to_ideal = np.array([t[1] for t in self.transitions], dtype=np.int32)
        self.trans_ops = [t[3] for t in self.transitions]
        
        # Pre-warm JIT
        dummy_T = np.ones((self.n_transitions, self.n_workers), dtype=np.float64)
        dummy_E = np.ones((self.n_transitions, self.n_workers), dtype=np.float64)
        _run_dp_numba_core(
            self.n_stations, self.n_workers, self.n_ideals, self.full_ideal_idx,
            self.outgoing_offsets, self.outgoing_counts, self.trans_to_ideal,
            dummy_T, dummy_E, 1e9, 1e9, 0
        )

    def count_allocations(self):
        maps = count_feasible_maps(self.ideals, self.n_stations)
        perms = math.factorial(self.n_workers)
        return maps, maps * perms

    def precompute_station_tables(self, t_mat, e_mat):
        T_table = np.zeros((self.n_transitions, self.n_workers), dtype=np.float64)
        E_table = np.zeros((self.n_transitions, self.n_workers), dtype=np.float64)
        for tr_idx, ops in enumerate(self.trans_ops):
            for w in range(self.n_workers):
                tot_t = 0.0
                tot_te = 0.0
                for a in ops:
                    dur = t_mat[w, a]
                    tot_t += dur
                    tot_te += dur * e_mat[w, a]
                T_table[tr_idx, w] = tot_t
                E_table[tr_idx, w] = tot_te / tot_t
        return T_table, E_table

    def reconstruct_allocation(self, p_ideal, p_mask, p_worker, p_trans):
        """Reconstructs (x, y) allocation from backpointers."""
        cur_d = self.full_ideal_idx
        cur_m = (1 << self.n_workers) - 1
        x = [-1] * self.n_ops
        y = [-1] * self.n_stations
        
        for s in range(self.n_stations, 0, -1):
            prev_d = p_ideal[s, cur_d, cur_m]
            prev_m = p_mask[s, cur_d, cur_m]
            w = p_worker[s, cur_d, cur_m]
            tr = p_trans[s, cur_d, cur_m]
            st_idx = s - 1
            y[st_idx] = int(w)
            for a in self.trans_ops[tr]:
                x[a] = st_idx
            cur_d = prev_d
            cur_m = prev_m
            
        assert -1 not in x, "Reconstruction incomplete for x"
        assert -1 not in y, "Reconstruction incomplete for y"
        return tuple(x), tuple(y)

    def run_pass(self, T_table, E_table, max_T=np.inf, max_E=np.inf, obj_mode=0):
        c1, c2, pi, pm, pw, pt = _run_dp_numba_core(
            self.n_stations, self.n_workers, self.n_ideals, self.full_ideal_idx,
            self.outgoing_offsets, self.outgoing_counts, self.trans_to_ideal,
            T_table, E_table, max_T, max_E, obj_mode
        )
        if c1 >= 1e29:
            return None
        return c1, c2, pi, pm, pw, pt

    def solve_crew(self, t_mat, e_mat, eps_sweep=(0.0, 0.05, 0.10, 0.20)):
        """
        Solves M1, M2, M3(eps) across eps_sweep, and M3(inf) for a single crew.
        Computes LB1, LB2, binding operation, and returns complete dictionary of results.
        """
        T_table, E_table = self.precompute_station_tables(t_mat, e_mat)
        
        # 1. Lower bounds
        t_min = t_mat.min(axis=0)
        lb1 = float(t_min.max())
        lb2 = float(t_min.sum() / self.n_stations)
        binding_op_idx = int(t_min.argmax())
        
        # 2. Candidate values
        cand_T = np.unique(T_table)
        cand_E = np.unique(E_table)
        
        # 3. Solve M1 (binary search on candidate T values)
        low, high = 0, len(cand_T) - 1
        best_T_idx = -1
        while low <= high:
            mid = (low + high) // 2
            cap = cand_T[mid]
            res = self.run_pass(T_table, E_table, max_T=cap, obj_mode=0)
            if res is not None:
                best_T_idx = mid
                high = mid - 1
            else:
                low = mid + 1
        c_max_m1_cap = cand_T[best_T_idx]
        m1_pass = self.run_pass(T_table, E_table, max_T=c_max_m1_cap, obj_mode=0)
        x_m1, y_m1 = self.reconstruct_allocation(m1_pass[2], m1_pass[3], m1_pass[4], m1_pass[5])
        
        # Compute exact station metrics for M1
        T_m1 = [sum(t_mat[y_m1[s], a] for a in range(self.n_ops) if x_m1[a] == s) for s in range(self.n_stations)]
        E_m1 = [sum(t_mat[y_m1[s], a] * e_mat[y_m1[s], a] for a in range(self.n_ops) if x_m1[a] == s) / T_m1[s] for s in range(self.n_stations)]
        c_max_m1 = max(T_m1)
        sum_t2_m1 = sum(t * t for t in T_m1)
        e_max_m1 = max(E_m1)
        
        # 4. Solve M2 directly (min sum_t2)
        m2_pass = self.run_pass(T_table, E_table, obj_mode=0)
        x_m2, y_m2 = self.reconstruct_allocation(m2_pass[2], m2_pass[3], m2_pass[4], m2_pass[5])
        T_m2 = [sum(t_mat[y_m2[s], a] for a in range(self.n_ops) if x_m2[a] == s) for s in range(self.n_stations)]
        E_m2 = [sum(t_mat[y_m2[s], a] * e_mat[y_m2[s], a] for a in range(self.n_ops) if x_m2[a] == s) / T_m2[s] for s in range(self.n_stations)]
        c_max_m2 = max(T_m2)
        sum_t2_m2 = sum(t * t for t in T_m2)
        e_max_m2 = max(E_m2)
        
        results = {
            'lb1': lb1,
            'lb2': lb2,
            'binding_op_idx': binding_op_idx,
            'is_op9_binding': (binding_op_idx == 12) if self.n_ops >= 13 else False,
            'M1': {
                'x': x_m1, 'y': y_m1,
                'c_max': c_max_m1, 'sum_t2': sum_t2_m1, 'e_max': e_max_m1,
                'T': T_m1, 'E': E_m1,
                'eff_ratio': c_max_m1 / max(lb1, lb2),
                'op9_station_isolated': (len([a for a in range(self.n_ops) if x_m1[a] == x_m1[12]]) == 1) if self.n_ops >= 13 else False
            },
            'M2': {
                'x': x_m2, 'y': y_m2,
                'c_max': c_max_m2, 'sum_t2': sum_t2_m2, 'e_max': e_max_m2,
                'T': T_m2, 'E': E_m2,
                'eff_ratio': c_max_m2 / max(lb1, lb2)
            }
        }
        
        # 5. Solve M3(eps) for each eps
        for eps in eps_sweep:
            m3_T_cap = (1.0 + eps) * c_max_m1
            # Filter candidate E values
            valid_E = cand_E[cand_E <= np.inf]
            
            # Binary search for min E_max
            low, high = 0, len(cand_E) - 1
            best_E_idx = -1
            while low <= high:
                mid = (low + high) // 2
                e_cap = cand_E[mid]
                res = self.run_pass(T_table, E_table, max_T=m3_T_cap, max_E=e_cap, obj_mode=1)
                if res is not None:
                    best_E_idx = mid
                    high = mid - 1
                else:
                    low = mid + 1
            best_E_cap = cand_E[best_E_idx]
            
            # Second pass: minimize C_max subject to E <= best_E_cap and T <= m3_T_cap
            cand_T_m3 = cand_T[cand_T <= m3_T_cap + 1e-9]
            low, high = 0, len(cand_T_m3) - 1
            best_T_m3_idx = -1
            while low <= high:
                mid = (low + high) // 2
                t_cap = cand_T_m3[mid]
                res = self.run_pass(T_table, E_table, max_T=t_cap, max_E=best_E_cap, obj_mode=0)
                if res is not None:
                    best_T_m3_idx = mid
                    high = mid - 1
                else:
                    low = mid + 1
            best_T_m3_cap = cand_T_m3[best_T_m3_idx]
            m3_pass = self.run_pass(T_table, E_table, max_T=best_T_m3_cap, max_E=best_E_cap, obj_mode=0)
            x_m3, y_m3 = self.reconstruct_allocation(m3_pass[2], m3_pass[3], m3_pass[4], m3_pass[5])
            
            T_m3 = [sum(t_mat[y_m3[s], a] for a in range(self.n_ops) if x_m3[a] == s) for s in range(self.n_stations)]
            E_m3 = [sum(t_mat[y_m3[s], a] * e_mat[y_m3[s], a] for a in range(self.n_ops) if x_m3[a] == s) / T_m3[s] for s in range(self.n_stations)]
            c_max_m3 = max(T_m3)
            sum_t2_m3 = sum(t * t for t in T_m3)
            e_max_m3 = max(E_m3)
            
            key = f"M3_{eps:.2f}"
            results[key] = {
                'eps': eps,
                'x': x_m3, 'y': y_m3,
                'c_max': c_max_m3, 'sum_t2': sum_t2_m3, 'e_max': e_max_m3,
                'T': T_m3, 'E': E_m3,
                'eff_ratio': c_max_m3 / max(lb1, lb2)
            }
            
        # 6. Solve M3(eps=inf): unconstrained min E_max
        low, high = 0, len(cand_E) - 1
        best_E_inf_idx = -1
        while low <= high:
            mid = (low + high) // 2
            e_cap = cand_E[mid]
            res = self.run_pass(T_table, E_table, max_E=e_cap, obj_mode=1)
            if res is not None:
                best_E_inf_idx = mid
                high = mid - 1
            else:
                low = mid + 1
        best_E_inf_cap = cand_E[best_E_inf_idx]
        
        low, high = 0, len(cand_T) - 1
        best_T_inf_idx = -1
        while low <= high:
            mid = (low + high) // 2
            t_cap = cand_T[mid]
            res = self.run_pass(T_table, E_table, max_T=t_cap, max_E=best_E_inf_cap, obj_mode=0)
            if res is not None:
                best_T_inf_idx = mid
                high = mid - 1
            else:
                low = mid + 1
        best_T_inf_cap = cand_T[best_T_inf_idx]
        m3_inf_pass = self.run_pass(T_table, E_table, max_T=best_T_inf_cap, max_E=best_E_inf_cap, obj_mode=0)
        x_m3_inf, y_m3_inf = self.reconstruct_allocation(m3_inf_pass[2], m3_inf_pass[3], m3_inf_pass[4], m3_inf_pass[5])
        
        T_m3_inf = [sum(t_mat[y_m3_inf[s], a] for a in range(self.n_ops) if x_m3_inf[a] == s) for s in range(self.n_stations)]
        E_m3_inf = [sum(t_mat[y_m3_inf[s], a] * e_mat[y_m3_inf[s], a] for a in range(self.n_ops) if x_m3_inf[a] == s) / T_m3_inf[s] for s in range(self.n_stations)]
        c_max_m3_inf = max(T_m3_inf)
        sum_t2_m3_inf = sum(t * t for t in T_m3_inf)
        e_max_m3_inf = max(E_m3_inf)
        
        results['M3_inf'] = {
            'x': x_m3_inf, 'y': y_m3_inf,
            'c_max': c_max_m3_inf, 'sum_t2': sum_t2_m3_inf, 'e_max': e_max_m3_inf,
            'T': T_m3_inf, 'E': E_m3_inf,
            'eff_ratio': c_max_m3_inf / max(lb1, lb2)
        }
        
        return results
