import json
import os
import subprocess
import sys
from pathlib import Path
import pytest

BUNDLE = os.environ.get("Q6_RGS_PSU_BUNDLE")
if not BUNDLE:
    pytest.skip("set Q6_RGS_PSU_BUNDLE to archived A13 bundle", allow_module_level=True)

def test_exact_integral_h2_lattice_gluing(tmp_path):
    script = Path(__file__).with_name("q6_antipodal_h2_lattice_gluing.py")
    out = tmp_path / "h2_lattice_gluing.json"
    subprocess.run([sys.executable, str(script), "--bundle", BUNDLE, "--out", str(out)],
                   check=True, capture_output=True, text=True)
    report = json.loads(out.read_text())
    assert report["ranks"]["rank_H2_plus"] == 55
    assert report["ranks"]["rank_H2_minus"] == 56
    assert report["ranks"]["rank_H2_full"] == 111
    assert report["inclusion"]["smith_invariant_factors"] == {"1": 56, "2": 55}
    assert report["inclusion"]["index"] == str(2**55)
    assert report["inclusion"]["quotient"] == "(Z/2Z)^55"
    assert all(report["checks"].values())
