import subprocess
import sys
import unittest
from pathlib import Path


class FullScalarTorsionComponentAudit(unittest.TestCase):
    def test_all_symmetric_tetrad_components(self):
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run(
            [sys.executable, str(root / "scripts/audit_psu_scalar_torsion_full_components.py")],
            cwd=root, capture_output=True, text=True, check=True,
        )
        self.assertIn("all six off-diagonal symmetric tetrad equations vanish", result.stdout)
        self.assertIn("radial Hamiltonian constraint", result.stdout)
        self.assertIn("radial Bianchi identity", result.stdout)
        self.assertIn("smooth-even nondegenerate throat no-go", result.stdout)
        self.assertIn("degenerate C0=0 branch with V_phi(phi0)!=0", result.stdout)
        self.assertIn("higher-order/global analysis", result.stdout)


if __name__ == "__main__":
    unittest.main()
