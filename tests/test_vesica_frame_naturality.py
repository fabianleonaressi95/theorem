"""Regression test for the exact T160 Vesica frame derivation."""
import subprocess
import sys
from pathlib import Path


def test_t160_vesica_frame_naturality():
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, str(root / "audits" / "vesica_frame_naturality.py")],
        cwd=root,
        text=True,
        capture_output=True,
        check=True,
    )
    assert "ALL T160 EXACT FRAME CHECKS PASSED" in result.stdout
