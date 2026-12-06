"""Exact regression tests for the algebraic Euclidean Cl(6) 4+2 module."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "audits"))

from q6_clifford_4plus2_exact import run_audit  # noqa: E402


class Q6CliffordFourPlusTwoExactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run_audit()

    def test_all_clifford_anticommutators_are_exact(self):
        checks = self.result["checks"]
        self.assertTrue(all(v for k, v in checks.items() if k.startswith(("cl4_", "cl6_"))))

    def test_hermiticity_and_chirality_are_exact(self):
        checks = self.result["checks"]
        self.assertTrue(all(v for k, v in checks.items()
                            if "hermitian" in k or "Gamma_star" in k
                            or "chirality" in k or "rank_four" in k))

    def test_full_exact_audit(self):
        self.assertEqual(self.result["check_count"], 64)
        self.assertTrue(self.result["pass"], self.result["checks"])


if __name__ == "__main__":
    unittest.main()
