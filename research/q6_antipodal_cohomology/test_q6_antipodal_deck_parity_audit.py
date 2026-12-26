import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

BUNDLE = os.environ.get("Q6_RGS_PSU_BUNDLE")
if not BUNDLE:
    pytest.skip("set Q6_RGS_PSU_BUNDLE to archived A13 bundle",
                allow_module_level=True)


def test_exact_antipodal_deck_parity_homology(tmp_path):
    script = Path(__file__).with_name("q6_antipodal_deck_parity_audit.py")
    out = tmp_path / "deck_parity_report.json"
    subprocess.run(
        [sys.executable, str(script), "--bundle", BUNDLE, "--out", str(out)],
        check=True, capture_output=True, text=True,
    )
    report = json.loads(out.read_text())
    assert report["plus_sector"]["boundary_ranks_over_Q"] == [31, 65]
    assert report["minus_sector"]["boundary_ranks_over_Q"] == [32, 64]
    assert report["plus_sector"]["betti_over_Q"] == [1, 0, 55]
    assert report["minus_sector"]["betti_over_Q"] == [0, 0, 56]
    assert report["sum_of_sector_betti"] == [1, 0, 111]
    assert all(report["checks"].values())
