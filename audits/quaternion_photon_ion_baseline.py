"""Run the deterministic quaternion/Jones photon-link baseline audit."""
from __future__ import annotations

import json

from models.quaternion_photon_ion import run_baseline


if __name__ == "__main__":
    result = run_baseline()
    print(json.dumps(result, indent=2, sort_keys=True))
    if result["status"] != "PASS":
        raise SystemExit("baseline audit failed")
