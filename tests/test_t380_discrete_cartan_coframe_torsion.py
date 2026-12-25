import unittest
from fractions import Fraction

from scripts.audits.t380_discrete_cartan_coframe_torsion import audit


class T380DiscreteCartanTorsionTests(unittest.TestCase):
    def test_exact_face_torsion(self):
        result = audit()
        self.assertEqual(result["north_face_torsion_each"], "3/35")
        self.assertEqual(result["south_face_torsion_each"], "-3/35")

    def test_burgers_vectors_and_closed_sphere_cancellation(self):
        result = audit()
        self.assertEqual(result["north_cap_burgers"], "3/5")
        self.assertEqual(result["south_cap_burgers"], "-3/5")
        self.assertEqual(result["equatorial_burgers"], "3/5")
        self.assertEqual(result["closed_sphere_total"], "0")

    def test_zero_and_nonzero_parameter(self):
        for epsilon in (Fraction(0), Fraction(1, 5), Fraction(-2, 3)):
            result = audit(epsilon)
            self.assertTrue(result["burgers_nonzero_iff_epsilon_nonzero"])
            self.assertEqual(result["burgers_vector_nonzero"], epsilon != 0)

    def test_rotational_curvature_zero(self):
        result = audit()
        self.assertEqual(result["rotational_connection"], "zero")
        self.assertEqual(result["rotational_curvature"], "zero")


if __name__ == "__main__":
    unittest.main()
