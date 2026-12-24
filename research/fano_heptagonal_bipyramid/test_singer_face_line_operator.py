import unittest

from singer_face_line_operator import (
    certificate,
    cyclic_permutation_matrix,
    face_singer_matrix,
    face_to_line_matrix,
    identity,
    kernel_basis_matrix,
    multiply,
    north_section_matrix,
    pole_swap_matrix,
    south_section_matrix,
    transpose,
)


class SingerFaceLineOperatorTests(unittest.TestCase):
    def test_operator_has_shape_seven_by_fourteen(self):
        p = face_to_line_matrix()
        self.assertEqual((len(p), len(p[0])), (7, 14))

    def test_each_line_has_two_face_preimages(self):
        p = face_to_line_matrix()
        self.assertEqual([sum(row) for row in p], [2] * 7)
        self.assertEqual([sum(row) for row in transpose(p)], [1] * 14)

    def test_operator_is_surjective_over_integers(self):
        p = face_to_line_matrix()
        self.assertEqual(multiply(p, north_section_matrix()), identity(7))
        self.assertEqual(multiply(p, south_section_matrix()), identity(7))

    def test_singer_equivariance(self):
        p = face_to_line_matrix()
        self.assertEqual(
            multiply(p, face_singer_matrix()),
            multiply(cyclic_permutation_matrix(7), p),
        )

    def test_pole_swap_is_invisible_to_the_quotient(self):
        p = face_to_line_matrix()
        self.assertEqual(multiply(p, pole_swap_matrix()), p)

    def test_integral_kernel_is_anti_diagonal(self):
        p = face_to_line_matrix()
        kernel = kernel_basis_matrix()
        self.assertEqual(multiply(p, kernel), [[0] * 7 for _ in range(7)])
        self.assertEqual(
            kernel,
            [[int(i == j) for j in range(7)] for i in range(7)]
            + [[-int(i == j) for j in range(7)] for i in range(7)],
        )

    def test_gram_identities(self):
        p = face_to_line_matrix()
        pt = transpose(p)
        self.assertEqual(
            multiply(p, pt),
            [[2 * int(i == j) for j in range(7)] for i in range(7)],
        )
        face_gram = multiply(pt, p)
        self.assertEqual(
            multiply(face_gram, face_gram),
            [[2 * value for value in row] for row in face_gram],
        )

    def test_certificate(self):
        result = certificate()
        self.assertEqual(result["operator_rank_over_Q"], 7)
        self.assertEqual(result["kernel_dimension_over_Q"], 7)
        self.assertEqual(result["integral_kernel_basis_rank"], 7)
        for key in (
            "kernel_basis_annihilated",
            "surjective_over_Z_via_north_section",
            "surjective_over_Z_via_south_section",
            "singer_equivariance",
            "pole_swap_invariance",
            "line_gram_is_twice_identity",
            "face_gram_scaled_projector",
        ):
            self.assertTrue(result[key], key)


if __name__ == "__main__":
    unittest.main()
