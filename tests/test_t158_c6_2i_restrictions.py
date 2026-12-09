"""Regression test for T158 WP1-WP2 exact subgroup and restriction audit."""
import subprocess
import sys
from pathlib import Path


def test_t158_c6_subgroups_and_restrictions():
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, str(root / "audits" / "t158_c6_2i_restrictions.py")],
        cwd=root,
        text=True,
        capture_output=True,
        check=True,
    )
    assert "ALL T158 WP1-WP2 EXACT CHECKS PASSED" in result.stdout
