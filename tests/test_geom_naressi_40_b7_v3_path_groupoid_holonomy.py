import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/audits/geom_naressi_40_b7_v3_path_groupoid_holonomy.py"
OUT = ROOT / "audits/GEOM_NARESSI_40_B7_V3_PATH_GROUPOID_HOLONOMY.json"


def test_v3_two_path_transport_and_groupoid_holonomy():
    subprocess.run([sys.executable, str(SCRIPT)], cwd=ROOT, check=True)
    d = json.loads(OUT.read_text(encoding="utf-8"))
    assert d["path_1"] == ["L3", "L2", "U2"]
    assert d["path_2"] == ["L3", "U3", "U2"]
    assert math.isclose(d["edge_angles_radians"]["e2"], -math.pi, abs_tol=1e-8)
    assert math.isclose(d["edge_angles_radians"]["e3"], math.pi, abs_tol=1e-8)
    assert math.isclose(d["edge_angles_radians"]["a3"],
                        d["edge_angles_radians"]["b3"], abs_tol=1e-8)
    assert abs(d["path_transport_relative_holonomy_angle_wrapped"]) > 1.0
    assert d["path_transport_matrix_frobenius_difference"] > 1.0
    assert len(d["relative_holonomy_matrix"]) == 2
