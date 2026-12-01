"""Regression wrapper for the exact Vesica/Eisenstein/C6/kappa7 audit."""
from pathlib import Path
import runpy


def test_vesica_eisenstein_c6_kappa7_exact_audit(capsys):
    root = Path(__file__).resolve().parents[1]
    runpy.run_path(str(root / "audits" / "vesica_eisenstein_c6_kappa7_bridge.py"))
    output = capsys.readouterr().out
    assert "VESICA_EISENSTEIN_C6_KAPPA7_AUDIT=PASS" in output
    assert "Vesica_internal_compression=P_phi6*M_kappa*P_phi6=0" in output
