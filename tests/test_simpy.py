"""Unit tests for SimPy discrete-event simulation line model.
Verifies:
1. Deterministic line throughput equals theoretical 1 / C_max.
2. Zero buffer blocking when all station service times are identical.
3. Little's Law (WIP = Throughput x FlowTime) consistency.
4. Correct accumulation of held-out exposure and RULA action levels.
"""
import sys
sys.path.insert(0, '.')
import pytest
import numpy as np
from src.ergo.des_simpy import SerialLineSim

def test_deterministic_throughput():
    # 6 stations with constant durations: [10, 12, 15, 11, 14, 13] -> C_max = 15
    # Theoretical throughput = 1 / 15 = 0.066667
    station_ops = [["op0"], ["op1"], ["op2"], ["op3"], ["op4"], ["op5"]]
    station_workers = [1, 2, 3, 4, 5, 6]
    
    durations = [10.0, 12.0, 15.0, 11.0, 14.0, 13.0]
    heldout_pools = {}
    for s, w in enumerate(station_workers):
        heldout_pools[str(w)] = {
            f"op{s}": {
                "durations_s": [durations[s]],
                "rula_scores": [4.0],
                "hae_fractions": [0.2]
            }
        }
        
    sim = SerialLineSim(
        station_ops,
        station_workers,
        heldout_pools,
        buffer_cap=2,
        warmup_jobs=50,
        measured_jobs=500,
        seed=123
    )
    res = sim.run()
    
    theoretical_tp = 1.0 / 15.0
    assert abs(res["throughput"] - theoretical_tp) < 1e-4, f"Throughput {res['throughput']} != {theoretical_tp}"
    assert res["bottleneck_station"] == 2 # station 2 has duration 15
    assert abs(res["station_utilization"][2] - 1.0) < 1e-3 # bottleneck utilization ~ 100%

def test_balanced_line_zero_blocking():
    # All 6 stations have identical constant duration 10.0 s
    station_ops = [["op0"], ["op1"], ["op2"], ["op3"], ["op4"], ["op5"]]
    station_workers = [1, 2, 3, 4, 5, 6]
    
    heldout_pools = {}
    for s, w in enumerate(station_workers):
        heldout_pools[str(w)] = {
            f"op{s}": {
                "durations_s": [10.0],
                "rula_scores": [3.5],
                "hae_fractions": [0.1]
            }
        }
        
    sim = SerialLineSim(
        station_ops,
        station_workers,
        heldout_pools,
        buffer_cap=2,
        warmup_jobs=50,
        measured_jobs=500,
        seed=123
    )
    res = sim.run()
    
    theoretical_tp = 1.0 / 10.0
    assert abs(res["throughput"] - theoretical_tp) < 1e-4
    for u in res["station_utilization"]:
        assert abs(u - 1.0) < 1e-3

def test_littles_law_and_exposures():
    # Variable durations and exposures
    station_ops = [["op0"], ["op1"], ["op2"], ["op3"], ["op4"], ["op5"]]
    station_workers = [1, 2, 3, 4, 5, 6]
    
    heldout_pools = {}
    for s, w in enumerate(station_workers):
        heldout_pools[str(w)] = {
            f"op{s}": {
                "durations_s": [8.0, 10.0, 12.0],
                "rula_scores": [3.0, 4.0, 5.0],
                "hae_fractions": [0.0, 0.5, 1.0]
            }
        }
        
    sim = SerialLineSim(
        station_ops,
        station_workers,
        heldout_pools,
        buffer_cap=2,
        warmup_jobs=100,
        measured_jobs=1000,
        seed=2026
    )
    res = sim.run()
    
    # Check Little's Law consistency: WIP = Throughput x FlowTime
    wip = res["mean_wip"]
    expected_wip = res["throughput"] * res["mean_flow_time"]
    assert abs(wip - expected_wip) < 1e-6
    
    # Check posture exposures
    assert 1.0 <= res["heldout_E_max"] <= 7.0
    assert 0.0 <= res["heldout_HAE"] <= 1.0
    als = res["rula_action_levels"]
    tot_al = sum(als.values())
    assert abs(tot_al - 1.0) < 1e-5

if __name__ == "__main__":
    test_deterministic_throughput()
    test_balanced_line_zero_blocking()
    test_littles_law_and_exposures()
    print("All SimPy unit tests passed successfully!")
