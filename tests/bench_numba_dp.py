import time
import numpy as np
import numba

@numba.njit
def run_dp_numba_core(
    n_stations, n_workers, n_ideals, full_ideal_idx,
    outgoing_offsets, outgoing_counts, trans_to_ideal,
    T_table, E_table, max_T, max_E, obj_mode
):
    # cost array: shape (n_stations + 1, n_ideals, 1 << n_workers)
    n_masks = 1 << n_workers
    cost = np.full((n_stations + 1, n_ideals, n_masks), 1e30, dtype=np.float64)
    sec_cost = np.full((n_stations + 1, n_ideals, n_masks), 1e30, dtype=np.float64)
    p_ideal = np.full((n_stations + 1, n_ideals, n_masks), -1, dtype=np.int32)
    p_mask = np.full((n_stations + 1, n_ideals, n_masks), -1, dtype=np.int32)
    p_worker = np.full((n_stations + 1, n_ideals, n_masks), -1, dtype=np.int32)
    p_trans = np.full((n_stations + 1, n_ideals, n_masks), -1, dtype=np.int32)
    
    # Base state: layer 0, ideal 0, mask 0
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
                            
                            if obj_mode == 0:  # sum_t2
                                nc1 = c1 + t_val * t_val
                                nc2 = c2 if c2 > t_val else t_val
                            else:  # c_max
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
                                    
                            if update:
                                cost[s + 1, dj, new_m] = nc1
                                sec_cost[s + 1, dj, new_m] = nc2
                                p_ideal[s + 1, dj, new_m] = di
                                p_mask[s + 1, dj, new_m] = m
                                p_worker[s + 1, dj, new_m] = w
                                p_trans[s + 1, dj, new_m] = idx

    final_cost = cost[n_stations, full_ideal_idx, n_masks - 1]
    final_sec = sec_cost[n_stations, full_ideal_idx, n_masks - 1]
    return final_cost, final_sec, p_ideal, p_mask, p_worker, p_trans

print("Numba core defined successfully")
