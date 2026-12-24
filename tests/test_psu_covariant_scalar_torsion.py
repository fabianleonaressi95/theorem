import subprocess
import sys
import unittest
from pathlib import Path


class CovariantScalarTorsionAudit(unittest.TestCase):
    def test_torsion_scalar_and_connection_constraint(self):
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run(
            [sys.executable, str(root / "scripts/audit_psu_covariant_scalar_torsion.py")],
            cwd=root, capture_output=True, text=True, check=True,
        )
        self.assertIn("T=-2(ab+A(a+b))", result.stdout)
        self.assertIn("all six radial flat-spin-connection/antisymmetric constraints vanish", result.stdout)


if __name__ == "__main__":
    unittest.main()
