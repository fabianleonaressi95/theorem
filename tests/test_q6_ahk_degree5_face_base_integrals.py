import unittest
from fractions import Fraction

from scripts.q6_ahk_degree5_face_base_integrals import (
    audit, determinant, inverse, principal_matrix, symmetry_representatives,
)


class FaceBaseIntegralTests(unittest.TestCase):
    def test_exact_principal_matrix_algebra(self):
        matrix = principal_matrix((1, 3, 5))
        self.assertEqual(determinant(matrix), Fraction(2, 3))
        inv = inverse(matrix)
        for i in range(3):
            for j in range(3):
                value = sum(matrix[i][k] * inv[k][j] for k in range(3))
                self.assertEqual(value, Fraction(int(i == j)))

    def test_all_thirty_faces_and_reversal_orbits(self):
        result = audit()
        self.assertEqual(result["face_integral_count"], 30)
        self.assertEqual(result["reversal_orbit_count"], 18)
        self.assertEqual(result["faces_by_dimension"], {"1": 5, "2": 10, "3": 10, "4": 5})
        self.assertEqual(result["reversal_representatives_by_dimension"],
                         {"1": 3, "2": 6, "3": 6, "4": 3})
        self.assertEqual(len(symmetry_representatives()), 18)

    def test_four_dimensional_bases_are_not_falsely_claimed_closed(self):
        result = audit()
        self.assertEqual(result["open_dimension"], 4)
        four_faces = [r for r in result["records"] if r["dimension"] == 4]
        self.assertEqual(len(four_faces), 5)
        self.assertTrue(all("Phi_4" in r["orthant_probability"] for r in four_faces))


if __name__ == "__main__":
    unittest.main()
