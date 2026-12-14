import sys
import unittest
from pathlib import Path
import sympy as sp
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit_ec_dirac_effective_throat as m

class TestECDiracEffectiveThroat(unittest.TestCase):
    def test_interaction_stress_is_metric_times_lagrangian(self):
        self.assertTrue(all(sp.simplify(
            m.T_int[i,j] - m.eta[i,j]*m.L_int
        ) == 0 for i in range(4) for j in range(4)))

    def test_interaction_saturates_radial_null_energy(self):
        self.assertEqual(sp.simplify(m.Tkk), 0)
        self.assertEqual(sp.simplify(m.Tkk_radial), 0)

    def test_radial_axial_texture_is_spacelike(self):
        self.assertEqual(sp.simplify(m.A2_scalar.subs(m.A_radial)-m.rho_spin**2),0)

    def test_throat_requires_negative_total_radial_source(self):
        self.assertEqual(sp.simplify(
            m.Tkk_required + 2*m.r2/(m.kappa*m.r0)
        ),0)

if __name__ == "__main__":
    unittest.main()
