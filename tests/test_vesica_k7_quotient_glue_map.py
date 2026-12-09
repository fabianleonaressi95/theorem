"""Regression test for the exact Vesica quotient-to-K7 glue map."""
import subprocess
import sys
from pathlib import Path


def test_vesica_quotient_to_k7_glue_audit():
    root = Path(__file__).resolve().parents[1]
    script = root / "audits" / "vesica_k7_quotient_glue_map.py"
    result = subprocess.run(
        [sys.executable, str(script)],
        cwd=root,
        text=True,
        capture_output=True,
        check=True,
    )
    assert "ALL T159 QUOTIENT-TO-GLUE CHECKS PASSED" in result.stdout
    assert "chord pi maps to glue vector 3st in O_K7 and to 0 in A(L0)" in result.stdout
