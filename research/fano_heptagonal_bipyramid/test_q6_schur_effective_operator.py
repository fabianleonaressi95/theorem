import unittest
from fractions import Fraction
from q6_schur_effective_operator import (
    audit_schur_complement, schur_complement, VERTICES, hamming
)

class SchurEffectiveOperatorTests(unittest.TestCase):
    def test_exact_schur_certificate(self):
        result = audit_schur_complement()
        self.assertTrue(result["all_exact_checks_pass"])
        self.assertEqual(result["retained_vertices"], 8)
        self.assertEqual(result["eliminated_vertices"], 56)

    def test_effective_operator_has_long_range_couplings(self):
        s = schur_complement()
        for distance in (1, 2, 3):
            values = {s[i][j] for i, x in enumerate(VERTICES)
                      for j, y in enumerate(VERTICES)
                      if hamming(x, y) == distance}
            self.assertEqual(len(values), 1)
            self.assertLess(next(iter(values)), 0)

    def test_exact_spectrum_and_not_scalar_cube_laplacian(self):
        result = audit_schur_complement()
        self.assertEqual(
            result["walsh_eigenvalues_by_character_weight"],
            {0: "0", 1: "64/15", 2: "320/49", 3: "320/37"}
        )
        self.assertFalse(result["is_scalar_multiple_of_Q3_laplacian"])

if __name__ == "__main__":
    unittest.main()
