"""Regression test for the exact T158 Molien--Green spectral pairing."""
import subprocess
import sys
from pathlib import Path


def test_t158_molien_green_pairing():
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, str(root / "audits" / "t158_molien_green_pairing.py")],
        cwd=root,
        text=True,
        capture_output=True,
        check=True,
    )
    assert "ALL T158 WP5 MOLIEN-GREEN CHECKS PASSED" in result.stdout
