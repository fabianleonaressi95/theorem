import unittest
import numpy as np

from scripts.audits.q6_t245_orbit_representation import (
    certify_orbit_matrix, det_mod, rank_mod_p_witness
)


class T245ModularCertificateTests(unittest.TestCase):
    def test_full_rank_minor_mod_prime_is_nonzero(self):
        A = np.array([[1, 2], [3, 5]], dtype=object)
        rank, rows, cols = rank_mod_p_witness(A, 101)
        self.assertEqual(rank, 2)
        minor = [[A[i, j] for j in cols] for i in rows]
        self.assertNotEqual(det_mod(minor, 101), 0)

    def test_modular_deficiency_is_only_a_lower_bound(self):
        A = np.array([[1, 2, 3], [2, 4, 6]], dtype=object)
        rank, _, _ = rank_mod_p_witness(A, 101)
        self.assertEqual(rank, 1)
        self.assertLess(rank, A.shape[1])

    def test_certificate_marks_full_column_rank_exact(self):
        A = np.array([[1, 2], [3, 5], [7, 11]], dtype=object)
        result = certify_orbit_matrix(A)
        self.assertEqual(result["exact_rank"], 2)
        self.assertEqual(result["status"], "EXACT_CERTIFICATE_FULL_COLUMN_RANK")
        self.assertNotEqual(result["full_rank_minor_witness"]["determinant_mod_p"], 0)

    def test_certificate_does_not_overclaim_deficient_modular_rank(self):
        A = np.array([[1, 2, 3], [2, 4, 6]], dtype=object)
        result = certify_orbit_matrix(A)
        self.assertIsNone(result["exact_rank"])
        self.assertEqual(result["status"], "OPEN_RANK_BRACKET")
        self.assertEqual(result["rank_upper_bound"], 3)


if __name__ == "__main__":
    unittest.main()
