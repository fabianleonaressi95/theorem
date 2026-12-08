"""Reproducible command-line audit for Q6 graph signal processing."""
from __future__ import annotations

import json
import sys
from pathlib import Path

# Make the repository root importable when this file is executed by path.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.q6_gsp import run_q6_gsp_benchmark


def main() -> int:
    report = run_q6_gsp_benchmark(seed=20261208, n_null=20,
                                  accepted_switches=960)
    output = ROOT / "results/q6_gsp_benchmark.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n",
                      encoding="utf-8")
    print(json.dumps(report["audit"], indent=2, sort_keys=True))
    checks = [value for value in report["audit"].values()
              if isinstance(value, bool)]
    return 0 if checks and all(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
