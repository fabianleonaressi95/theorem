import unittest

from bipyramid_fano_operator import (
    EDGES, boundary_matrices, certificate, difference_operator,
    edge_contrast_map, face_pairing, matmul, rank_q, transpose,
)


class BipyramidFanoOperatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = certificate()

    def test_chain_boundary_squared_zero(self):
        d1, d2 = boundary_matrices()
        self.assertEqual(matmul(d1, d2), [[0] * 14 for _ in range(9)])

    def test_face_pairing_sums_north_and_south_faces(self):
        p = face_pairing()
        self.assertEqual(len(p), 7)
        self.assertTrue(all(sum(row) == 2 for row in p))
        self.assertTrue(all(sum(p[i][j] for i in range(7)) == 1
                            for j in range(14)))

    def test_operator_factorization(self):
        _d1, d2 = boundary_matrices()
        t = matmul(face_pairing(), transpose(d2))
        dc = matmul(difference_operator(), edge_contrast_map())
        self.assertEqual(t, dc)
        self.assertTrue(self.result["operator_equals_P_delta1"])
        self.assertTrue(self.result["factorization_T_equals_D_times_C"])

    def test_exact_ranks_and_nullity(self):
        self.assertEqual(rank_q(difference_operator()), 6)
        self.assertEqual(rank_q(edge_contrast_map()), 7)
        self.assertEqual(self.result["rank_T_over_Q"], 6)
        self.assertEqual(self.result["kernel_dimension"], 15)
        self.assertEqual(self.result["image_dimension"], 6)

    def test_image_is_augmentation_subspace(self):
        self.assertTrue(self.result["every_output_has_coordinate_sum_zero"])
        self.assertTrue(self.result["all_column_sums_zero"])
        # The rank is 6, so containment in the 6-dimensional sum-zero
        # hyperplane is equality.
        self.assertEqual(self.result["rank_T_over_Q"], 6)

    def test_kernel_has_explicit_coordinate_description(self):
        t = matmul(face_pairing(), transpose(boundary_matrices()[1]))
        for i in range(7):
            self.assertEqual(sum(t[i][j] for j in range(7)), 0)
        # Each spoke contrast is constrained to be constant around C7.
        # Equatorial-edge columns vanish identically.
        self.assertTrue(all(t[i][j] == 0 for i in range(7) for j in range(7)))
        self.assertEqual(len(EDGES), 21)

    def test_certificate_scope(self):
        self.assertIn("not the 7x7 Fano", self.result["scope"])
        self.assertTrue(self.result["boundary_squared_zero"])
        self.assertTrue(self.result["face_pairing_has_two_preimages_per_line"])


if __name__ == "__main__":
    unittest.main()
