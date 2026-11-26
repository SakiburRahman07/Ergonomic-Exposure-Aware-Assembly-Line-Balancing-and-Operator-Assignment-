"""Reproducible workstation timing benchmark for DP balancing models (M1-M3, M4, M2v).
Measures per-crew median and IQR runtimes (after Numba JIT warmup) across 35 crews
(crew_ids 0..34 from results/stage4_dp/crew_definitions.json) and writes a logged JSON artifact.

Output: results/experiments/dp_model_timings.json
Run:    python src/experiments/benchmark_dp_models.py
"""
import importlib.util
import json
import os
import platform
import sys
import time
import numpy as np
import numba

os.makedirs("results/experiments", exist_ok=True)
sys.path.insert(0, ".")
from src.ergo import v4tools as V
from src.ergo.dp_solver import ExactDPSolver

spec = importlib.util.spec_from_file_location("m19", "src/19_v5_m4.py")
m19 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m19)


def stats(arr):
    a = np.asarray(arr, dtype=float)
    return {
        "median_ms": round(float(np.median(a)), 3),
        "p25_ms": round(float(np.percentile(a, 25)), 3),
        "p75_ms": round(float(np.percentile(a, 75)), 3),
        "mean_ms": round(float(np.mean(a)), 3),
        "min_ms": round(float(np.min(a)), 3),
        "max_ms": round(float(np.max(a)), 3),
    }


def main():
    D = V.build(0)
    solver = ExactDPSolver(V.dag_closure(0))
    crews = [c["crew_indices"] for c in json.load(open("results/stage4_dp/crew_definitions.json"))][:35]

    # Numba JIT warmup on crew 0 (excluded from timing statistics)
    c0 = crews[0]
    t0, e0, h0 = D["t"][c0], D["e"][c0], D["h"][c0]
    solver.solve_crew(t0, e0, eps_sweep=[0.10])
    V.solve_m1_m3(solver, t0, e0, ())
    m19.solve_cost(solver, t0, e0, h0, 100.0, "m4")
    V.solve_m2_variance(solver, t0, e0)

    times_m1_m2_m3 = []
    times_m4_pass_with_tables = []
    times_m4_full_with_m1_cap = []
    times_single_dp_kernel = []
    times_m2v = []

    for cid, c in enumerate(crews):
        t, e, h = D["t"][c], D["e"][c], D["h"][c]

        s0 = time.perf_counter()
        solver.solve_crew(t, e, eps_sweep=[0.10])
        times_m1_m2_m3.append((time.perf_counter() - s0) * 1000.0)

        a0 = time.perf_counter()
        base = V.solve_m1_m3(solver, t, e, ())
        cm1 = base["M1"][2]
        a1 = time.perf_counter()
        m19.solve_cost(solver, t, e, h, 1.10 * cm1, "m4")
        a2 = time.perf_counter()
        times_m4_pass_with_tables.append((a2 - a1) * 1000.0)
        times_m4_full_with_m1_cap.append((a2 - a0) * 1000.0)

        TT, EE = V.tables(solver, t, e)
        k0 = time.perf_counter()
        solver.run_pass(TT, EE, obj_mode=0)
        times_single_dp_kernel.append((time.perf_counter() - k0) * 1000.0)

        v0 = time.perf_counter()
        V.solve_m2_variance(solver, t, e)
        times_m2v.append((time.perf_counter() - v0) * 1000.0)

    out = {
        "n_crews": len(crews),
        "crew_source": "results/stage4_dp/crew_definitions.json (crew_ids 0..34)",
        "warmup_excluded": True,
        "environment": {
            "platform": platform.platform(),
            "machine": platform.machine(),
            "processor": platform.processor(),
            "python_version": platform.python_version(),
            "numba_version": numba.__version__,
            "cpu_count": os.cpu_count(),
        },
        "models": {
            "M1_M2_M3_0.10_M3_inf_bundle": stats(times_m1_m2_m3),
            "M4_0.10_full_including_M1_cap": stats(times_m4_full_with_m1_cap),
            "M4_0.10_single_solve_with_tables": stats(times_m4_pass_with_tables),
            "single_numba_dp_kernel_pass": stats(times_single_dp_kernel),
            "M2v_variance_smoothing_grid": stats(times_m2v),
        },
    }
    out_path = "results/experiments/dp_model_timings.json"
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)
    print(json.dumps(out["models"], indent=2))


if __name__ == "__main__":
    main()
