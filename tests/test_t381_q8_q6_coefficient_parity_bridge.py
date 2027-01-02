import unittest
from fractions import Fraction

from scripts.audits.t381_q8_q6_coefficient_parity_bridge import (
    audit, reduce_axial_lattice
)


class T381Q8Q6CoefficientParityBridgeTests(unittest.TestCase):
    def test_axial_lattice_reduction(self):
        for eps in (Fraction(3, 5), Fraction(1, 7), Fraction(-5, 3)):
            self.assertEqual(reduce_axial_lattice(eps / 7, eps), 1)
            self.assertEqual(reduce_axial_lattice(-eps / 7, eps), 1)
            self.assertEqual(reduce_axial_lattice(3 * eps / 7, eps), 1)
            self.assertEqual(reduce_axial_lattice(-3 * eps / 7, eps), 1)
            self.assertEqual(reduce_axial_lattice(2 * eps, eps), 0)

    def test_global_b7_q6_pairing_and_integral_obstruction(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["T380_T381_coefficient_reduction"]["north_south_cap_total_mod2"], 0)
        q6 = result["Q8_Q6_comparison"]
        self.assertTrue(q6["all_pairings_zero"])
        self.assertEqual(q6["normalized_sections"], 8)
        no_go = result["integral_chain_lift_obstruction"]
        self.assertTrue(no_go["integer_a_gives_only_even_coefficients"])
        self.assertEqual(no_go["primitive_z_requires_a"], "1/2")
        self.assertEqual(no_go["this_specific_rational_representative_reduces_mod2"], "NO; an alternative integral representative is constructed in GEOM-BB-30")
        self.assertEqual(no_go["status"], "RESTRICTED_NO_GO_FOR_THE_SINGLE_LINE_ANSATZ_ONLY")
        self.assertIn("EXISTS in the full Q6 chain group", result["epistemic"]["integral_exchange_equivariant_chain_map_to_primitive_z"])

    def test_zero_epsilon_is_not_normalized(self):
        with self.assertRaises(ValueError):
            reduce_axial_lattice(Fraction(0), Fraction(0))


if __name__ == "__main__":
    unittest.main()
