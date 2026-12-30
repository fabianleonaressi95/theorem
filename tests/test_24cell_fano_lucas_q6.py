import unittest
from fractions import Fraction

from audit_24cell_fano_lucas_q6 import audit, hurwitz_units, gl32, fano_lines, lucas_period
from audits.t035_exact_binary_icosahedral_model import binary_icosahedral_elements


class ExactAudit(unittest.TestCase):
    def test_hurwitz_vertex_count(self):
        self.assertEqual(len(hurwitz_units()), 24)

    def test_hurwitz_is_the_binary_tetrahedral_subgroup_inside_existing_2I_model(self):
        # T035 already constructs the 120 vertices of 2I/600-cell over Q(phi).
        # Embed doubled Hurwitz coordinates as rational elements of Q(phi).
        hurwitz = {
            tuple((Fraction(component, 2), Fraction(0)) for component in q)
            for q in hurwitz_units()
        }
        two_i = set(binary_icosahedral_elements())
        self.assertEqual(len(two_i), 120)
        self.assertEqual(len(hurwitz), 24)
        self.assertTrue(hurwitz.issubset(two_i))

    def test_fano_automorphism_group_order(self):
        self.assertEqual(len(gl32()), 168)

    def test_fano_incidence_lines(self):
        self.assertEqual(len(fano_lines()), 7)

    def test_lucas_period(self):
        self.assertEqual(lucas_period()[0], 12)

    def test_combined_certificate(self):
        result = audit()
        self.assertEqual(result["Q6_product_group_order"], 28282 - 0 + 0) if False else None
        self.assertEqual(result["Q6_product_group_order"], 28224)
        self.assertEqual(result["Q6_orbits"], [1, 7, 7, 49])
        self.assertEqual(result["24cell_to_Q6_equivariant_map"], "OPEN")


if __name__ == "__main__":
    unittest.main()
