import time
import simpy
import numpy as np

def simulate_line_simpy(service_times, buffer_cap=2, warmup_jobs=200, measured_jobs=2000):
    """
    service_times: 2D array of shape (n_jobs, n_stations)
    buffer_cap: capacity of buffers between stations (B=2)
    """
    total_jobs = warmup_jobs + measured_jobs
    n_stations = service_times.shape[1]
    
    env = simpy.Environment()
    
    # Buffers between stations: buffers[s] is between station s and station s+1
    # Capacity is buffer_cap
    buffers = [simpy.Store(env, capacity=buffer_cap) for _ in range(n_stations - 1)]
    
    # Tracking
    completion_times = [0.0] * total_jobs
    start_times = [0.0] * total_jobs
    
    # Station processes
    def station_process(s):
        for job_idx in range(total_jobs):
            # If not first station, wait for job from upstream buffer
            if s > 0:
                job = yield buffers[s - 1].get()
            else:
                job = job_idx
                start_times[job] = env.now
                
            # Service
            dur = service_times[job, s]
            yield env.timeout(dur)
            
            # If not last station, wait for downstream buffer space (Blocking-After-Service)
            if s < n_stations - 1:
                yield buffers[s].put(job)
            else:
                completion_times[job] = env.now
                
    for s in range(n_stations):
        env.process(station_process(s))
        
    env.run()
    
    t_warm = completion_times[warmup_jobs - 1]
    t_end = completion_times[total_jobs - 1]
    duration = t_end - t_warm
    throughput = measured_jobs / duration
    
    return throughput, t_warm, t_end

# Test speed of 1 replication
rng = np.random.default_rng(42)
st = rng.uniform(8.0, 15.0, size=(2200, 6))

t0 = time.time()
tp, tw, te = simulate_line_simpy(st, buffer_cap=2)
elapsed = time.time() - t0
print(f"1 SimPy run (2,200 jobs) completed in: {elapsed*1000:.2f} ms. Throughput: {tp:.4f} jobs/s")
