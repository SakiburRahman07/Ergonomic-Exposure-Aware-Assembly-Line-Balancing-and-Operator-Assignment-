import time
import numpy as np

total_jobs = 2200
warmup_jobs = 200
measured_jobs = 2000
n_stations = 6

# Dummy station pools: 3 operations per station
pools = []
for s in range(n_stations):
    st_p = []
    for _ in range(3):
        durs = np.random.uniform(2, 10, 10)
        rulas = np.random.uniform(2, 6, 10)
        haes = np.random.uniform(0, 1, 10)
        st_p.append((durs, rulas, haes, len(durs)))
    pools.append(st_p)

rng = np.random.default_rng(42)

def vectorized_sample(pools, rng):
    service_times = np.zeros((total_jobs, n_stations), dtype=np.float64)
    station_tot_t = np.zeros(n_stations, dtype=np.float64)
    station_tot_te = np.zeros(n_stations, dtype=np.float64)
    station_tot_thae = np.zeros(n_stations, dtype=np.float64)
    al_times = np.zeros(4, dtype=np.float64)
    
    for s in range(n_stations):
        dur_sum = np.zeros(total_jobs, dtype=np.float64)
        te_sum = np.zeros(total_jobs, dtype=np.float64)
        thae_sum = np.zeros(total_jobs, dtype=np.float64)
        
        for durs, rulas, haes, n_inst in pools[s]:
            idx = rng.integers(0, n_inst, size=total_jobs)
            d = durs[idx]
            r = rulas[idx]
            h = haes[idx]
            
            dur_sum += d
            te_sum += d * r
            thae_sum += d * h
            
            # Action levels in measured window
            d_meas = d[warmup_jobs:]
            r_meas = r[warmup_jobs:]
            al_times[0] += np.sum(d_meas[r_meas <= 2.5])
            al_times[1] += np.sum(d_meas[(r_meas > 2.5) & (r_meas <= 4.5)])
            al_times[2] += np.sum(d_meas[(r_meas > 4.5) & (r_meas <= 6.5)])
            al_times[3] += np.sum(d_meas[r_meas > 6.5])
            
        service_times[:, s] = dur_sum
        station_tot_t[s] = np.sum(dur_sum[warmup_jobs:])
        station_tot_te[s] = np.sum(te_sum[warmup_jobs:])
        station_tot_thae[s] = np.sum(thae_sum[warmup_jobs:])
        
    return service_times, station_tot_t, station_tot_te, station_tot_thae, al_times

t0 = time.perf_counter()
for _ in range(100):
    vectorized_sample(pools, rng)
elapsed = (time.perf_counter() - t0) / 100.0

print(f"1 vectorized sample call took: {elapsed*1000:.3f} ms!")
print(f"3,000 simulations (1 batch) will take: {3000 * elapsed:.2f} seconds!")
print(f"60,000 simulations (all 20 batches) will take: {60000 * elapsed:.2f} seconds!")
