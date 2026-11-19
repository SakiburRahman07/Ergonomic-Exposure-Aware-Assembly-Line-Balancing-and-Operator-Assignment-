#!/usr/bin/env python3
"""
Colab Bootstrap & Google Drive Data Verifier (Stage S1).
Resolves the user's Google Drive skeleton dataset from config/drive_data.yaml,
creates persistent Drive output/checkpoint folders, and verifies Gate G1' (217 npz files).
"""
import json
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml


def main() -> int:
    cfg_path = Path("config/drive_data.yaml")
    if not cfg_path.exists():
        print(json.dumps({"status": "ERROR", "reason": "Missing config/drive_data.yaml"}))
        return 1

    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    gd = cfg.get("google_drive", {})
    mount_path = Path(gd.get("drive_mount_path", ""))
    folder_url = (gd.get("drive_folder_url") or "").strip()
    output_dir = Path(gd.get("drive_output_dir", "/content/drive/MyDrive/IEOM_2026_HA4M/outputs"))
    work_dir = Path(cfg.get("colab_runtime", {}).get("work_dir", "/content/ieom2026_work"))

    resolved_data_dir = None

    # Ensure Google Drive is mounted if running in Colab
    if not os.path.ismount("/content/drive"):
        try:
            from google.colab import drive
            drive.mount("/content/drive")
        except Exception:
            pass

    # 1. Check direct Google Drive mount path first (fastest, zero duplicate download)
    if str(mount_path) and mount_path.exists():
        npz_files = sorted(mount_path.rglob("*.npz"))
        if len(npz_files) >= 217:
            resolved_data_dir = npz_files[0].parent
    # 2. Fallback: download from Google Drive share link via gdown
    if resolved_data_dir is None and folder_url and "PASTE_YOUR_GOOGLE_DRIVE_LINK" not in folder_url:
        local_data = work_dir / "data_from_drive_link"
        local_data.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, "-m", "gdown", "--folder", folder_url, "-O", str(local_data), "--remaining-ok"]
        subprocess.run(cmd, check=False)
        npz_files = sorted(local_data.rglob("*.npz"))
        if npz_files:
            resolved_data_dir = npz_files[0].parent

    if resolved_data_dir is None:
        report = {
            "status": "BLOCKED",
            "reason": "Could not locate 217 .npz skeleton files in drive_mount_path or drive_folder_url.",
            "checked_mount_path": str(mount_path),
            "folder_url_configured": bool(folder_url and "PASTE_YOUR_GOOGLE_DRIVE_LINK" not in folder_url),
        }
        print(json.dumps(report, indent=2))
        return 2

    npz_files = sorted(resolved_data_dir.glob("*.npz"))
    output_dir.mkdir(parents=True, exist_ok=True)
    for sub in [
        "logs",
        "stage2_scoring",
        "stage3_segments",
        "stage4_dp",
        "stage5_simpy/checkpoints",
        "stage6_bootstrap/checkpoints",
        "stage7_figures",
        "stage7_tables",
        "paper",
    ]:
        (output_dir / sub).mkdir(parents=True, exist_ok=True)

    report = {
        "status": "PASS" if len(npz_files) == 217 else "WARN",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(),
        "cpu_count": os.cpu_count(),
        "resolved_data_dir": str(resolved_data_dir),
        "npz_count": len(npz_files),
        "drive_output_dir": str(output_dir),
        "sample_trials": [p.name for p in npz_files[:5]],
    }

    out_json = output_dir / "colab_bootstrap_status.json"
    out_json.write_text(json.dumps(report, indent=2), encoding="utf-8")
    Path("results").mkdir(exist_ok=True)
    Path("results/colab_bootstrap_status.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0 if len(npz_files) == 217 else 3


if __name__ == "__main__":
    raise SystemExit(main())
