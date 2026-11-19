import itertools
import numpy as np

def generate_random_dag(n=8, edge_prob=0.3, rng=None):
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

def get_order_ideals(closure):
    n = closure.shape[0]
    pm = [sum(1 << i for i in range(n) if closure[i, j]) for j in range(n)]
    allm = np.arange(1 << n, dtype=np.int64)
    ok = np.ones(1 << n, bool)
    for j in range(n):
        ok &= (((allm >> j) & 1) == 0) | ((allm & pm[j]) == pm[j])
    return sorted([int(x) for x in allm[ok]])

def solve_brute_force(closure, t_mat, e_mat, n_stations=3, eps=0.10):
    n_ops = t_mat.shape[1]
    n_workers = t_mat.shape[0]
    
    valid_allocations = []
    
    for x in itertools.product(range(n_stations), repeat=n_ops):
        if len(set(x)) < n_stations:
            continue
        prec_ok = True
        for i in range(n_ops):
            for j in range(n_ops):
                if closure[i, j] and x[i] > x[j]:
                    prec_ok = False
                    break
            if not prec_ok:
                break
        if not prec_ok:
            continue
            
        station_ops = [tuple(a for a in range(n_ops) if x[a] == s) for s in range(n_stations)]
        
        for y in itertools.permutations(range(n_workers)):
            T = []
            E = []
            for s in range(n_stations):
                w = y[s]
                ops = station_ops[s]
                tot_t = sum(t_mat[w, a] for a in ops)
                tot_te = sum(t_mat[w, a] * e_mat[w, a] for a in ops)
                T.append(tot_t)
                E.append(tot_te / tot_t)
            c_max = max(T)
            sum_t2 = sum(t * t for t in T)
            e_max = max(E)
            valid_allocations.append({
                'x': tuple(x),
                'y': tuple(y),
                'c_max': c_max,
                'sum_t2': sum_t2,
                'e_max': e_max,
                'T': tuple(T),
                'E': tuple(E)
            })
            
    best_m1 = min(valid_allocations, key=lambda a: (round(a['c_max'], 9), round(a['sum_t2'], 9), a['x'], a['y']))
    best_m2 = min(valid_allocations, key=lambda a: (round(a['sum_t2'], 9), round(a['c_max'], 9), a['x'], a['y']))
    
    c_m1 = best_m1['c_max']
    cap = (1.0 + eps) * c_m1 + 1e-9
    m3_valid = [a for a in valid_allocations if all(t <= cap for t in a['T'])]
    best_m3 = min(m3_valid, key=lambda a: (round(a['e_max'], 9), round(a['c_max'], 9), round(a['sum_t2'], 9), a['x'], a['y']))
    best_m3_inf = min(valid_allocations, key=lambda a: (round(a['e_max'], 9), round(a['c_max'], 9), round(a['sum_t2'], 9), a['x'], a['y']))

    return best_m1, best_m2, best_m3, best_m3_inf

class ExactDPSolver:
    def __init__(self, closure, n_stations=6, n_workers=6):
        self.closure = closure
        self.n_ops = closure.shape[0]
        self.n_stations = n_stations
        self.n_workers = n_workers
        self.ideals = get_order_ideals(closure)
        self.ideal_to_idx = {d: i for i, d in enumerate(self.ideals)}
        self.n_ideals = len(self.ideals)
        self.full_ideal_idx = self.ideal_to_idx[(1 << self.n_ops) - 1]
        
        # Precompute transitions: list of (from_idx, to_idx, op_mask, op_indices)
        self.transitions = []
        self.outgoing = [[] for _ in range(self.n_ideals)]
        for i, di in enumerate(self.ideals):
            for j, dj in enumerate(self.ideals):
                if di != dj and (di & dj) == di:
                    diff = dj ^ di
                    op_indices = [a for a in range(self.n_ops) if (diff >> a) & 1]
                    trans_idx = len(self.transitions)
                    t_info = (i, j, diff, tuple(op_indices))
                    self.transitions.append(t_info)
                    self.outgoing[i].append((trans_idx, j, diff, tuple(op_indices)))
                    
    def precompute_station_tables(self, t_mat, e_mat):
        n_trans = len(self.transitions)
        T_table = np.zeros((n_trans, self.n_workers), dtype=np.float64)
        E_table = np.zeros((n_trans, self.n_workers), dtype=np.float64)
        for tr_idx, (i, j, diff, ops) in enumerate(self.transitions):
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

    def run_additive_dp(self, T_table, E_table, max_T=np.inf, max_E=np.inf, obj_mode="sum_t2"):
        """
        Runs layered DP.
        obj_mode: "sum_t2" (minimizes sum T_s^2) or "c_max" (minimizes c_max then sum_t2).
        Returns best end state allocation or None.
        """
        # Layer 0:
        # State: (di_idx, mask) -> (cost1, cost2, x_partial, y_partial)
        current_layer = {(0, 0): (0.0, 0.0, (), ())}
        
        for s in range(self.n_stations):
            next_layer = {}
            for (di_idx, mask), (c1, c2, x_so_far, y_so_far) in current_layer.items():
                for trans_idx, dj_idx, diff, ops in self.outgoing[di_idx]:
                    for w in range(self.n_workers):
                        if not ((mask >> w) & 1):
                            t_val = T_table[trans_idx, w]
                            e_val = E_table[trans_idx, w]
                            if t_val > max_T + 1e-9 or e_val > max_E + 1e-9:
                                continue
                            new_mask = mask | (1 << w)
                            
                            if obj_mode == "sum_t2":
                                nc1 = c1 + t_val * t_val
                                nc2 = max(c2, t_val)
                            elif obj_mode == "c_max":
                                nc1 = max(c1, t_val)
                                nc2 = c2 + t_val * t_val
                            else:
                                raise ValueError(obj_mode)
                                
                            new_x = x_so_far + tuple((a, s) for a in ops)
                            new_y = y_so_far + (w,)
                            
                            key = (dj_idx, new_mask)
                            # Comparison key:
                            # Primary cost, Secondary cost, full x reconstructed, y
                            # To sort x correctly in lexicographical order:
                            # x is an array of size n_ops
                            # Let's build full x prefix array or compare x_tuples
                            x_arr = [-1] * self.n_ops
                            for a, st in new_x:
                                x_arr[a] = st
                            x_key = tuple(x_arr)
                            
                            cand = (round(nc1, 9), round(nc2, 9), x_key, new_y, nc1, nc2, new_x)
                            if key not in next_layer:
                                next_layer[key] = cand
                            else:
                                if cand[:4] < next_layer[key][:4]:
                                    next_layer[key] = cand
                                    
            current_layer = {k: (v[4], v[5], v[6], v[3]) for k, v in next_layer.items()}
            if not current_layer:
                return None
                
        target_key = (self.full_ideal_idx, (1 << self.n_workers) - 1)
        if target_key not in current_layer:
            return None
            
        c1, c2, x_tuples, y_tuple = current_layer[target_key]
        x = [0] * self.n_ops
        for a, st in x_tuples:
            x[a] = st
        x = tuple(x)
        y = tuple(y_tuple)
        
        return {
            'x': x,
            'y': y,
            'c1': c1,
            'c2': c2
        }

    def solve(self, t_mat, e_mat, eps=0.10):
        T_table, E_table = self.precompute_station_tables(t_mat, e_mat)
        
        # 1. Solve M1 via binary search on candidate T values
        cand_T = sorted(list(set(T_table.flatten())))
        low, high = 0, len(cand_T) - 1
        best_T_idx = -1
        while low <= high:
            mid = (low + high) // 2
            cap = cand_T[mid]
            res = self.run_additive_dp(T_table, E_table, max_T=cap, obj_mode="sum_t2")
            if res is not None:
                best_T_idx = mid
                high = mid - 1
            else:
                low = mid + 1
        c_max_m1_cap = cand_T[best_T_idx]
        res_m1 = self.run_additive_dp(T_table, E_table, max_T=c_max_m1_cap, obj_mode="sum_t2")
        
        # 2. Solve M2 directly (min sum_t2, tie: c_max)
        res_m2 = self.run_additive_dp(T_table, E_table, obj_mode="sum_t2")
        
        # 3. Solve M3(eps):
        # Compute exact C_max(M1)
        T_m1 = [sum(t_mat[res_m1['y'][s], a] for a in range(self.n_ops) if res_m1['x'][a] == s) for s in range(self.n_stations)]
        c_m1_exact = max(T_m1)
        m3_T_cap = (1.0 + eps) * c_m1_exact
        
        valid_E = []
        for tr in range(len(self.transitions)):
            for w in range(self.n_workers):
                if T_table[tr, w] <= m3_T_cap + 1e-9:
                    valid_E.append(E_table[tr, w])
        cand_E = sorted(list(set(valid_E)))
        
        low, high = 0, len(cand_E) - 1
        best_E_idx = -1
        while low <= high:
            mid = (low + high) // 2
            e_cap = cand_E[mid]
            res = self.run_additive_dp(T_table, E_table, max_T=m3_T_cap, max_E=e_cap, obj_mode="c_max")
            if res is not None:
                best_E_idx = mid
                high = mid - 1
            else:
                low = mid + 1
        best_E_cap = cand_E[best_E_idx]
        
        # Second pass: minimize C_max subject to E <= best_E_cap and T <= m3_T_cap
        cand_T_m3 = sorted(list(set([t for t in cand_T if t <= m3_T_cap + 1e-9])))
        low, high = 0, len(cand_T_m3) - 1
        best_T_m3_idx = -1
        while low <= high:
            mid = (low + high) // 2
            t_cap = cand_T_m3[mid]
            res = self.run_additive_dp(T_table, E_table, max_T=t_cap, max_E=best_E_cap, obj_mode="sum_t2")
            if res is not None:
                best_T_m3_idx = mid
                high = mid - 1
            else:
                low = mid + 1
        best_T_m3_cap = cand_T_m3[best_T_m3_idx]
        res_m3 = self.run_additive_dp(T_table, E_table, max_T=best_T_m3_cap, max_E=best_E_cap, obj_mode="sum_t2")
        
        # 4. Solve M3(eps=inf):
        all_E = sorted(list(set(E_table.flatten())))
        low, high = 0, len(all_E) - 1
        best_E_inf_idx = -1
        while low <= high:
            mid = (low + high) // 2
            e_cap = all_E[mid]
            res = self.run_additive_dp(T_table, E_table, max_E=e_cap, obj_mode="c_max")
            if res is not None:
                best_E_inf_idx = mid
                high = mid - 1
            else:
                low = mid + 1
        best_E_inf_cap = all_E[best_E_inf_idx]
        
        # Second pass for inf
        low, high = 0, len(cand_T) - 1
        best_T_inf_idx = -1
        while low <= high:
            mid = (low + high) // 2
            t_cap = cand_T[mid]
            res = self.run_additive_dp(T_table, E_table, max_T=t_cap, max_E=best_E_inf_cap, obj_mode="sum_t2")
            if res is not None:
                best_T_inf_idx = mid
                high = mid - 1
            else:
                low = mid + 1
        best_T_inf_cap = cand_T[best_T_inf_idx]
        res_m3_inf = self.run_additive_dp(T_table, E_table, max_T=best_T_inf_cap, max_E=best_E_inf_cap, obj_mode="sum_t2")

        return res_m1, res_m2, res_m3, res_m3_inf

def run_test(num_instances=10):
    rng = np.random.default_rng(42)
    for it in range(num_instances):
        closure = generate_random_dag(n=8, edge_prob=0.25, rng=rng)
        solver = ExactDPSolver(closure, n_stations=3, n_workers=3)
        t_mat = rng.uniform(2.0, 15.0, size=(3, 8))
        e_mat = rng.uniform(1.0, 7.0, size=(3, 8))
        
        bf_m1, bf_m2, bf_m3, bf_m3_inf = solve_brute_force(closure, t_mat, e_mat, n_stations=3, eps=0.10)
        dp_m1, dp_m2, dp_m3, dp_m3_inf = solver.solve(t_mat, e_mat, eps=0.10)
        
        assert dp_m1['x'] == bf_m1['x'] and dp_m1['y'] == bf_m1['y'], f"M1 mismatch at {it}: DP={dp_m1['x'], dp_m1['y']} BF={bf_m1['x'], bf_m1['y']}"
        assert dp_m2['x'] == bf_m2['x'] and dp_m2['y'] == bf_m2['y'], f"M2 mismatch at {it}: DP={dp_m2['x'], dp_m2['y']} BF={bf_m2['x'], bf_m2['y']}"
        assert dp_m3['x'] == bf_m3['x'] and dp_m3['y'] == bf_m3['y'], f"M3 mismatch at {it}: DP={dp_m3['x'], dp_m3['y']} BF={bf_m3['x'], bf_m3['y']}"
        assert dp_m3_inf['x'] == bf_m3_inf['x'] and dp_m3_inf['y'] == bf_m3_inf['y'], f"M3_inf mismatch at {it}: DP={dp_m3_inf['x'], dp_m3_inf['y']} BF={bf_m3_inf['x'], bf_m3_inf['y']}"
        print(f"Instance {it+1}/{num_instances} PASS 100% exact match across M1, M2, M3, M3_inf")

if __name__ == "__main__":
    run_test(10)
