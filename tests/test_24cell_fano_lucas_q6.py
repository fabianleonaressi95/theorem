import unittest
from fractions import Fraction

from audit_24cell_fano_lucas_q6 import (audit, hurwitz_vertices_doubled, gl32, fano_lines, lucas_period, q6_product_orbits)
from audits.t035_exact_binary_icosahedral_model import binary_icosahedral_elements


class ExactAudit(unittest.TestCase):
    def test_hurwitz_vertex_count(self):
        self.assertEqual(len(hurwitz_vertices_doubled()), 24)

    def test_hurwitz_is_binary_tetrahedral_subgroup_of_existing_2I_model(self):
        hurwitz = {
            tuple((Fraction(component, 2), Fraction(0)) for component in q)
            for q in hurwitz_vertices_doubled()
        }
        two_i = set(binary_icosahedral_elements())
        self.assertEqual(len(two_i), 120)
        self.assertEqual(len(hurwitz), 24)
        self.assertEqual(len(hurwitz & two_i), 24)
        self.assertTrue(hurwitz.issubset(two_i))

    def test_fano_automorphism_group_order(self):
        self.assertEqual(len(gl32()), 168)

    def test_fano_incidence_lines(self):
        self.assertEqual(len(fano_lines()), 7)

    def test_lucas_period(self):
        period, cycle = lucas_period()
        self.assertEqual(period, 12)
        self.assertEqual(cycle, [2, 1, 3, 4, 7, 1, 8, 9, 7, 6, 3, 9])

    def test_q6_orbits_are_computed_and_partition_all_64_states(self):
        orbits = q6_product_orbits(gl32())
        self.assertEqual(sorted(map(len, orbits)), [1, 7, 7, 49])
        flattened = set().union(*orbits)
        self.assertEqual(len(flattened), 64)
        self.assertEqual(sum(map(len, orbits)), 64)

    def test_combined_certificate(self):
        result = audit()
        self.assertEqual(result["Q6_product_group_order"], 28224)
        self.assertEqual(result["Q6_orbits"], [1, 7, 7, 49])
        self.assertEqual(result["24cell_to_Q6_equivariant_map"], "OPEN")


if __name__ == "__main__":
    unittest.main()
