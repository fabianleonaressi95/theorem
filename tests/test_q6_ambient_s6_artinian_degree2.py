import unittest

from scripts.audits.q6_ambient_s6_artinian_degree2 import audit


class Q6AmbientS6ArtinianDegree2Tests(unittest.TestCase):
    def test_exact_degree_two_quotient_dimension(self):
        report = audit()
        self.assertEqual(report["status"], "EXACT_CERTIFICATE")
        self.assertEqual(report["degree_two_face_ring_basis_size"], 9826)
        self.assertEqual(report["parameter_relation_rank_mod_prime"], 3745)
        self.assertEqual(report["rational_relation_rank"], 3745)
        self.assertEqual(report["rational_quotient_dimension"], 6081)
        self.assertEqual(report["pivot_pairs_count"], 3745)

    def test_certificate_is_reproducible(self):
        self.assertEqual(
            audit()["pivot_pairs_sha256"],
            audit()["pivot_pairs_sha256"],
        )


if __name__ == "__main__":
    unittest.main()
