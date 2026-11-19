#!/usr/bin/env python3
"""
Unified Stage Dispatcher for Google Colab Autonomous Execution.
Reads state/RESEARCH_STATE.json and runs the requested stage script with
UTF-8 isolation, structured JSON logging, and Drive checkpoint awareness.
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

STAGE_SCRIPTS = {
    "S1_COLAB_BOOTSTRAP": ["colab/bootstrap_colab.py"],
    "S2_CALIBRATION_SCORING": ["src/04_score_all_trials.py"],
    "S3_SEGMENTATION_SPLIT": ["src/05_segment_and_split.py"],
    "S4_EXACT_DP": ["src/06_optimize_crews.py"],
    "S5_SIMPY_DES": ["src/07_run_simpy.py"],
    "S6_BOOTSTRAP_SENSITIVITIES": [
        "src/08_validate_bootstrap_g7.py",
        "src/09_analyze_results.py",
        "src/10_run_sensitivities.py",
    ],
    "S7_FIGURES_TABLES_PAPER": [
        "src/11_make_figures.py",
        "src/12_make_tables.py",
    ],
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Run an IEOM 2026 research stage.")
    parser.add_argument("--stage", required=True, choices=list(STAGE_SCRIPTS.keys()))
    args = parser.parse_args()

    scripts = STAGE_SCRIPTS[args.stage]
    results = []
    for script in scripts:
        p = Path(script)
        if not p.exists():
            print(json.dumps({"stage": args.stage, "status": "MISSING_SCRIPT", "script": script}))
            return 2
        t0 = time.time()
        proc = subprocess.run([sys.executable, "-I", "-X", "utf8", str(p)], check=False)
        elapsed = round(time.time() - t0, 2)
        results.append({"script": script, "returncode": proc.returncode, "elapsed_s": elapsed})
        if proc.returncode != 0:
            print(json.dumps({"stage": args.stage, "status": "FAILED", "runs": results}, indent=2))
            return proc.returncode

    print(json.dumps({"stage": args.stage, "status": "COMPLETED", "runs": results}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
