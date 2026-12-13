import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_kerr_opposite_spin_throat import J, induced_and_K


class TestOppositeSpinKerrThroat(unittest.TestCase):
    def test_induced_metric_matches_under_phi_reversal(self):
        for a in (0.3, 0.5, 0.7, 0.9):
            for theta in np.linspace(0.1, np.pi-0.1, 13):
                hp, _ = induced_and_K(3.0, theta, +a, 1e-5)
                hm, _ = induced_and_K(3.0, np.pi-theta, -a, 1e-5)
                np.testing.assert_allclose(hp, J.T @ hm @ J, rtol=0, atol=1e-13)

    def test_throat_is_outside_horizon(self):
        for a in (0.3, 0.5, 0.7, 0.9):
            rplus = 1 + np.sqrt(1-a*a)
            self.assertGreater(3.0, rplus)


if __name__ == "__main__":
    unittest.main()
