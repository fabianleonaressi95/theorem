import unittest
import subprocess
import sys
from pathlib import Path


class ScalarTorsionMinisuperspaceAudit(unittest.TestCase):
    def test_exact_variation_audit(self):
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run(
            [sys.executable, str(root / "scripts/audit_psu_scalar_torsion_minisuperspace.py")],
            cwd=root, capture_output=True, text=True, check=True,
        )
        self.assertIn("PASS: exact reduced Euler–Lagrange equations", result.stdout)
        self.assertIn("full covariant tetrad/spin-connection equations remain unaudited", result.stdout)


if __name__ == "__main__":
    unittest.main()
