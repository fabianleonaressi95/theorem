#!/usr/bin/env python3
"""Run the Q6 degree-one covariant cubical Weitzenboeck audit."""
from __future__ import annotations
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.q6_degree_one_cubical_weitzenboeck import audit_standard_connections

def main() -> None:
    report = audit_standard_connections()
    out = ROOT / "audits" / "Q6_DEGREE_ONE_CUBICAL_WEITZENBOECK.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
