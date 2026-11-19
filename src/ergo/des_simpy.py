"""Discrete-Event Simulation of 6-Station Assembly Line using SimPy.
Implements PROPOSAL_AMENDED_v3.md §7:
- 6 serial stations with finite inter-station buffer B = 2 (Blocking-After-Service, BAS).
- Service times sampled with replacement from operator's HELD-OUT durations per operation.
- Warm-up = 200 jobs; measurement window = 2,000 jobs.
- Evaluates held-out line throughput, WIP, flow time, station utilizations,
  and held-out posture metrics: E_max, HAE (fraction scorable time RULA >= 5),
  and RULA action-level fractions (AL 1-4).
"""
import simpy
import numpy as np

class SerialLineSim:
    def __init__(
        self,
        station_ops,          # list of lists: station_ops[s] = [op_name_1, op_name_2, ...]
        station_workers,      # list of operator IDs: [op_id_0, ..., op_id_5]
        heldout_pools,        # dict: heldout_pools[str(op_id)][op_name] -> {'durations_s': [...], 'rula_scores': [...], 'hae_fractions': [...]}
        buffer_cap=2,
        warmup_jobs=200,
        measured_jobs=2000,
        seed=42000
    ):
        self.station_ops = station_ops
        self.station_workers = [str(w) for w in station_workers]
        self.heldout_pools = heldout_pools
        self.buffer_cap = buffer_cap
        self.warmup_jobs = warmup_jobs
        self.measured_jobs = measured_jobs
        self.total_jobs = warmup_jobs + measured_jobs
        self.n_stations = len(station_ops)
        self.rng = np.random.default_rng(seed)
        
        # Pre-extract pools for fast array lookup
        # per station: list of operation pools
        self.pools = []
        for s in range(self.n_stations):
            w = self.station_workers[s]
            st_p = []
            for op in self.station_ops[s]:
                p = self.heldout_pools[w][op]
                durs = np.array(p["durations_s"], dtype=np.float64)
                rulas = np.array(p["rula_scores"], dtype=np.float64)
                haes = np.array(p["hae_fractions"], dtype=np.float64)
                st_p.append((durs, rulas, haes, len(durs)))
            self.pools.append(st_p)

    def run(self):
        env = simpy.Environment()
        total_jobs = self.total_jobs
        n_stations = self.n_stations
        
        # Buffers between stations
        buffers = [simpy.Store(env, capacity=self.buffer_cap) for _ in range(n_stations - 1)]
        
        # Metrics tracking
        enter_time = np.zeros(total_jobs, dtype=np.float64)
        exit_time = np.zeros(total_jobs, dtype=np.float64)
        
        # Station time tracking
        busy_time = np.zeros(n_stations, dtype=np.float64)
        blocked_time = np.zeros(n_stations, dtype=np.float64)
        starved_time = np.zeros(n_stations, dtype=np.float64)
        
        # Exposure tracking per station over measured window
        station_tot_t = np.zeros(n_stations, dtype=np.float64)
        station_tot_te = np.zeros(n_stations, dtype=np.float64)
        station_tot_thae = np.zeros(n_stations, dtype=np.float64)
        
        # Global action-level time tracking
        al_times = np.zeros(4, dtype=np.float64) # AL 1, 2, 3, 4
        
        def station_process(s):
            last_event_time = 0.0
            st_pools = self.pools[s]
            
            for job in range(total_jobs):
                # 1. Wait for item from upstream buffer (or start immediately if station 0)
                if s > 0:
                    t_before_wait = env.now
                    yield buffers[s - 1].get()
                    wait_dur = env.now - t_before_wait
                    starved_time[s] += wait_dur
                else:
                    enter_time[job] = env.now
                    
                # 2. Service job
                # Sample durations and exposures for all tasks at station s
                job_dur = 0.0
                job_te = 0.0
                job_thae = 0.0
                job_als = np.zeros(4, dtype=np.float64)
                
                for durs, rulas, haes, n_inst in st_pools:
                    idx = self.rng.integers(0, n_inst)
                    d = durs[idx]
                    r = rulas[idx]
                    h = haes[idx]
                    
                    job_dur += d
                    job_te += d * r
                    job_thae += d * h
                    
                    # Action level: 1-2 -> AL1, 3-4 -> AL2, 5-6 -> AL3, 7 -> AL4
                    if r <= 2.5:
                        job_als[0] += d
                    elif r <= 4.5:
                        job_als[1] += d
                    elif r <= 6.5:
                        job_als[2] += d
                    else:
                        job_als[3] += d
                        
                t_service_start = env.now
                yield env.timeout(job_dur)
                busy_time[s] += job_dur
                
                # Accumulate measured window exposures
                if job >= self.warmup_jobs:
                    station_tot_t[s] += job_dur
                    station_tot_te[s] += job_te
                    station_tot_thae[s] += job_thae
                    al_times[:] += job_als
                    
                # 3. Blocking-After-Service: wait to put into downstream buffer
                if s < n_stations - 1:
                    t_before_put = env.now
                    yield buffers[s].put(job)
                    block_dur = env.now - t_before_put
                    blocked_time[s] += block_dur
                else:
                    exit_time[job] = env.now
                    
        for s in range(n_stations):
            env.process(station_process(s))
            
        env.run()
        
        # Measurement window metrics
        t_start = exit_time[self.warmup_jobs - 1]
        t_end = exit_time[total_jobs - 1]
        measured_duration = t_end - t_start
        
        throughput = self.measured_jobs / measured_duration
        
        # Flow time & WIP
        flow_times = exit_time[self.warmup_jobs:total_jobs] - enter_time[self.warmup_jobs:total_jobs]
        mean_flow_time = float(np.mean(flow_times))
        mean_wip = float(throughput * mean_flow_time) # Little's Law
        
        # Utilizations
        # Approximate active busy fraction during measured window
        station_util = [float(station_tot_t[s] / measured_duration) for s in range(n_stations)]
        
        # Posture exposure metrics
        station_E = [float(station_tot_te[s] / station_tot_t[s]) for s in range(n_stations)]
        heldout_E_max = float(max(station_E))
        
        station_HAE = [float(station_tot_thae[s] / station_tot_t[s]) for s in range(n_stations)]
        heldout_HAE = float(max(station_HAE)) # worst station HAE
        
        tot_al_time = float(np.sum(al_times))
        al_fractions = {
            "AL1": float(al_times[0] / tot_al_time),
            "AL2": float(al_times[1] / tot_al_time),
            "AL3": float(al_times[2] / tot_al_time),
            "AL4": float(al_times[3] / tot_al_time)
        }
        
        bottleneck_station = int(np.argmax(station_util))
        
        return {
            "throughput": float(throughput),
            "mean_wip": mean_wip,
            "mean_flow_time": mean_flow_time,
            "station_utilization": station_util,
            "bottleneck_station": bottleneck_station,
            "heldout_E_max": heldout_E_max,
            "heldout_station_E": station_E,
            "heldout_HAE": heldout_HAE,
            "heldout_station_HAE": station_HAE,
            "rula_action_levels": al_fractions,
            "measured_duration": float(measured_duration)
        }
