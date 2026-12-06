"""Regression tests for scripts/audit_unified_maxwell_bochner_tetrad.py."""
import unittest

from scripts.audit_unified_maxwell_bochner_tetrad import run_audit


class TestUnifiedAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = run_audit()

    def test_q3_maxwell_splits(self):
        m = self.r["maxwell_dynamics"][3]
        self.assertEqual(m["cells"], {0: 8, 1: 12, 2: 6, 3: 1})
        self.assertEqual(m["boundary_ranks"], [7, 5, 1])
        self.assertEqual(m["closed_sector_dim"], 7)
        self.assertEqual(m["propagating_sector_dim"], 5)
        self.assertTrue(m["el_verified"])

    def test_q2_maxwell_splits(self):
        m = self.r["maxwell_dynamics"][2]
        self.assertEqual(m["closed_sector_dim"], 3)
        self.assertEqual(m["propagating_sector_dim"], 1)

    def test_hodge_laplacian(self):
        b = self.r["bochner_weitzenbock"]
        self.assertTrue(b["complex_property"])
        self.assertTrue(b["delta1_symmetric"])
        self.assertTrue(b["harmonic_kernel_exact"])

    def test_flat_tetrad(self):
        t = self.r["flat_lorentzian_tetrad"]
        self.assertTrue(t["clifford_relations"])
        self.assertTrue(t["tetrad_postulate_g=eta"])
        self.assertTrue(t["covariance_constant_S"])

    def test_de_aquino(self):
        d = self.r["de_aquino"]
        self.assertEqual(d["threshold"], "|xi*| = sqrt(5)/2")
        self.assertTrue(d["verified_at_+sqrt5/2"])
        self.assertTrue(d["verified_at_-sqrt5/2"])


if __name__ == "__main__":
    unittest.main()
