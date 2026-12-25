import unittest
from fractions import Fraction

from scripts.audits.t379_jitterbug_jessen_affine_holonomy import (
    audit, compose, inverse, power,
)


class T379AffineHolonomyTests(unittest.TestCase):
    def test_exact_seven_step_holonomy(self):
        epsilon = Fraction(3, 5)
        edge = (1, epsilon / 7)
        self.assertEqual(power(edge, 7), (0, epsilon))

    def test_reverse_transport_is_inverse(self):
        edge = (1, Fraction(2, 9))
        self.assertEqual(compose(edge, inverse(edge)), (0, Fraction(0)))

    def test_face_defects_and_cap_burgers(self):
        result = audit()
        self.assertEqual(result["north_face_defect"], "3/35")
        self.assertEqual(result["south_face_defect"], "-3/35")
        self.assertEqual(result["north_cap_burgers"], "3/5")
        self.assertEqual(result["south_cap_burgers"], "-3/5")
        self.assertEqual(result["sum_over_closed_sphere"], "0")

    def test_zero_and_nonzero_epsilon(self):
        for epsilon in (Fraction(0), Fraction(1, 11), Fraction(-7, 3)):
            self.assertEqual(power((1, epsilon / 7), 7), (0, epsilon))

    def test_singer_equivariance_of_constant_edge_assignment(self):
        edge = (1, Fraction(5, 13))
        # In this axial subgroup, the C7 rotation fixes the translation axis.
        self.assertEqual(compose(compose(edge, edge), inverse(edge)), edge)

    def test_angle_values_are_not_identified(self):
        angles = audit()["angles_degrees"]
        self.assertAlmostEqual(angles["octagonal_half_step"], 22.5)
        self.assertAlmostEqual(angles["standard_uniform_snub_twist"], 16.46756040038636, places=10)
        self.assertAlmostEqual(angles["acos_sqrt_6_over_7"], 22.207654298596495, places=10)


if __name__ == "__main__":
    unittest.main()
