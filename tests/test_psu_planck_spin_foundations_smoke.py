"""Additional smoke checks for the PSU Planck-scale foundations audit."""
import subprocess
import sys
from pathlib import Path


def test_audit_script_reports_expected_planck_ratios():
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, str(root / "audits" / "psu_planck_spin_foundations.py")],
        check=True, capture_output=True, text=True,
    )
    assert "r_s(m_P)/ell_P = 2.000000000000000" in result.stdout
    assert "r_s(m_P/2)/ell_P = 1.000000000000000" in result.stdout
