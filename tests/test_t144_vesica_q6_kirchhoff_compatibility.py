"""Regression tests for the T144 Vesica/Q6 commutator-energy identity."""
import unittest
from scripts.audit_t144_vesica_q6_kirchhoff_compatibility import (
    FREE, build_fields, commutator_frobenius_sq, energy, pinned_lower_bound, run_audit,
)

class T144Tests(unittest.TestCase):
    def test_antitwin_and_unit_circle(self):
        a, b = build_fields(tuple(0.19*(k+1) for k in range(29)))
        self.assertEqual(len(FREE), 29)
        for g in range(64):
            self.assertAlmostEqual(a[g ^ 7], -a[g], places=12)
            self.assertAlmostEqual(b[g ^ 7], -b[g], places=12)
            self.assertAlmostEqual(a[g]**2+b[g]**2, 1.0, places=12)

    def test_commutator_norm_equals_dirichlet_energy(self):
        a, b = build_fields(tuple(0.11*(k+1) for k in range(29)))
        self.assertAlmostEqual(commutator_frobenius_sq(a), energy(a), places=10)
        self.assertAlmostEqual(commutator_frobenius_sq(b), energy(b), places=10)

    def test_pinned_edges_force_positive_energy(self):
        self.assertAlmostEqual(pinned_lower_bound(), 4.0, places=12)
        self.assertGreaterEqual(run_audit()["combined_energy"], 4.0-1e-10)

    def test_full_audit(self):
        self.assertEqual(run_audit()["status"], "PASS")

if __name__ == "__main__":
    unittest.main()
