import time
import simpy
import numpy as np
import numba

def simpy_line(service_times, B=2):
    n_jobs, n_stations = service_times.shape
    env = simpy.Environment()
    buffers = [simpy.Store(env, capacity=B) for _ in range(n_stations - 1)]
    
    start_times = np.zeros((n_jobs, n_stations), dtype=np.float64)
    completion_times = np.zeros((n_jobs, n_stations), dtype=np.float64)
    departure_times = np.zeros((n_jobs, n_stations), dtype=np.float64)
    
    def station_proc(s):
        for j in range(n_jobs):
            if s > 0:
                yield buffers[s - 1].get()
            start_times[j, s] = env.now
            dur = service_times[j, s]
            yield env.timeout(dur)
            completion_times[j, s] = env.now
            if s < n_stations - 1:
                yield buffers[s].put(j)
            departure_times[j, s] = env.now
            
    for s in range(n_stations):
        env.process(station_proc(s))
    env.run()
    return start_times, completion_times, departure_times

@numba.njit
def fast_line_recursion(service_times, B=2):
    n_jobs, n_stations = service_times.shape
    S = np.zeros((n_jobs, n_stations), dtype=np.float64)
    C = np.zeros((n_jobs, n_stations), dtype=np.float64)
    D = np.zeros((n_jobs, n_stations), dtype=np.float64)
    
    for j in range(n_jobs):
        for s in range(n_stations):
            # Start time at station s
            if s == 0:
                s_prev = D[j - 1, 0] if j > 0 else 0.0
                S[j, 0] = s_prev
            else:
                s_prev = D[j - 1, s] if j > 0 else 0.0
                j_avail = D[j, s - 1] # job finished upstream
                S[j, s] = s_prev if s_prev > j_avail else j_avail
                
            # Service completion
            C[j, s] = S[j, s] + service_times[j, s]
            
            # Departure time (when buffer frees)
            # In SimPy BAS: buffers[s].put(j) unblocks when station s+1 starts job j - B
            if s == n_stations - 1:
                D[j, s] = C[j, s]
            else:
                if j < B:
                    D[j, s] = C[j, s]
                else:
                    buf_free = S[j - B, s + 1]
                    D[j, s] = C[j, s] if C[j, s] > buf_free else buf_free
                    
    return S, C, D

# Test comparison on random service times
rng = np.random.default_rng(42)
st = rng.uniform(5.0, 20.0, size=(500, 6))

t0 = time.time()
s_sim, c_sim, d_sim = simpy_line(st, B=2)
t_simpy = time.time() - t0

# Warmup JIT
fast_line_recursion(st[:10], B=2)

t0 = time.perf_counter()
for _ in range(100):
    s_fast, c_fast, d_fast = fast_line_recursion(st, B=2)
t_fast = (time.perf_counter() - t0) / 100.0

max_diff_S = np.max(np.abs(s_sim - s_fast))
max_diff_C = np.max(np.abs(c_sim - c_fast))
max_diff_D = np.max(np.abs(d_sim - d_fast))

print(f"SimPy time: {t_simpy*1000:.2f} ms")
print(f"Fast recursion time: {t_fast*1000:.4f} ms ({t_simpy / t_fast:.0f}x speedup)")
print(f"Max difference in Start times:      {max_diff_S}")
print(f"Max difference in Completion times: {max_diff_C}")
print(f"Max difference in Departure times:  {max_diff_D}")
