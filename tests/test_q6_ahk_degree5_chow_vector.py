import unittest
from math import factorial

from scripts.q6_ahk_degree5_chow_vector import (
    degree_five_monomial_count,
    degree_state,
    orbit_records,
    top_self_intersection,
)


class Q6AHKDegreeFiveChowVectorTests(unittest.TestCase):
    def test_exact_orbit_basis_and_monomial_count(self):
        rows = orbit_records()
        self.assertEqual(len(rows), 126)
        self.assertEqual(degree_five_monomial_count(rows), 19502)
        self.assertEqual(sum(row["orbit_size"] for row in rows), 19502)

    def test_exact_degree_coordinates_are_integral(self):
        rows = orbit_records()
        self.assertTrue(all(isinstance(row["degree_coordinate"], int) for row in rows))
        self.assertEqual(
            rows[-1]["degree_coordinate"],
            720,  # the 720 maximal cones, each of multiplicity one
        )

    def test_linear_relation_reduction_is_choice_independent(self):
        for row in orbit_records():
            state = row["state"]
            self.assertEqual(
                degree_state(state, False),
                degree_state(state, True),
                msg=f"choice dependence for {row['exponents']} / {row['block_sizes']}",
            )

    def test_permutohedron_top_intersection(self):
        rows = orbit_records()
        self.assertEqual(top_self_intersection(rows), factorial(5) * 6**4)
        self.assertEqual(top_self_intersection(rows), 155520)


if __name__ == "__main__":
    unittest.main()
