"""Tests for the Q6 cubical boundary/Whitney decomposition audit."""
import math
import unittest
from collections import Counter

from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cartan_boundary_whitney_decomposition as audit


class Q6BoundaryWhitneyDecompositionTests(unittest.TestCase):
    def test_exact_action_chain_boundary_distribution(self):
        coeffs = audit.boundary_coefficients()
        self.assertEqual(len(coeffs), 160)
        self.assertEqual(Counter(coeffs.values()), Counter({3: 20, -3: 20, 1: 60, -1: 60}))
        self.assertTrue(all(value != 0 for value in coeffs.values()))

    def test_closed_incidence_formula_matches_boundary_operator(self):
        coeffs = audit.boundary_coefficients()
        self.assertTrue(all(
            coeffs[key] == audit.expected_boundary_coefficient(*key)
            for key in coeffs
        ))

    def test_boundary_and_bulk_pairings_are_finite_on_flat_background(self):
        flat = {(u, v): q.I2 for u, v, _ in q.q6_edges()}
        result = audit.audit_background(flat, "flat_test", max_links=1, generator_indices=(0,))
        self.assertEqual(result["directions_tested"], 1)
        for row in result["rows"]:
            for name in (
                "action_total", "action_coframe_sector",
                "action_curvature_sector", "boundary_pairing",
                "bulk_DA_B_pairing", "boundary_minus_bulk",
                "unexplained_quadrature_assembly_difference",
            ):
                self.assertTrue(math.isfinite(row[name]), (name, row[name]))

    def test_boundary_and_bulk_pairings_are_finite_on_nonflat_background(self):
        result = audit.audit_background(q.LINKS, "nonflat_test", max_links=1, generator_indices=(0,))
        self.assertEqual(result["directions_tested"], 1)
        for row in result["rows"]:
            self.assertTrue(math.isfinite(row["boundary_pairing"]))
            self.assertTrue(math.isfinite(row["bulk_DA_B_pairing"]))
            self.assertTrue(math.isfinite(
                row["unexplained_quadrature_assembly_difference"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
