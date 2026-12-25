import unittest
from fractions import Fraction

from scripts.audits.t382_metric_singer_connection import audit, cayley_z, mm, tr, eye, rank, madd, mscale, mpow


class T382MetricSingerConnectionTests(unittest.TestCase):
    def test_exact_so3_connection(self):
        c = cayley_z(Fraction(1))
        self.assertEqual(mm(tr(c), c), eye(3))
        self.assertEqual(rank(madd(c, mscale(-1, eye(3)))), 2)
        self.assertEqual(c[2], [Fraction(0), Fraction(0), Fraction(1)])

    def test_opposite_face_holonomies(self):
        c = cayley_z(Fraction(1))
        self.assertEqual(mpow(c, 1), c)
        self.assertEqual(mpow(tr(c), 1), tr(c))

    def test_covariant_laplacian_and_kernel(self):
        result = audit()
        self.assertEqual(result["edge_count"], 21)
        self.assertEqual(result["covariant_gradient_shape"], [63, 27])
        self.assertEqual(result["covariant_laplacian_shape"], [27, 27])
        self.assertEqual(result["covariant_laplacian_rank_at_epsilon_1"], 26)
        self.assertEqual(result["parallel_section_kernel_dimension_at_epsilon_1"], 1)
        self.assertTrue(result["axial_parallel_section_verified"])

    def test_equivariance_and_scope(self):
        result = audit()
        self.assertTrue(result["singer_equivariance"])
        self.assertEqual(result["torsion_from_solder_form"], "OPEN")
        self.assertEqual(result["torsionful_bochner_identity"], "OPEN")


if __name__ == "__main__":
    unittest.main()
