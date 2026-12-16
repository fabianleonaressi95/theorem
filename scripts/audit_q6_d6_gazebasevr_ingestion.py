#!/usr/bin/env python3
"""Audit local GazeBaseVR VRG files; never downloads data automatically."""
import argparse
import json
from pathlib import Path
from src.q6_gazebasevr import audit_directory

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", required=True, help="directory containing GazeBaseVR CSV files")
    parser.add_argument("--output", default="audits/Q6_D6_GAZEBASEVR_INGESTION.json")
    args = parser.parse_args()
    report = audit_directory(args.data_dir)
    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
