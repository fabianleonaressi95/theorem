import unittest
from scripts.audits.q6_ambient_s6_artinian_degree2 import audit

class Q6AmbientS6ArtinianDegree2Tests(unittest.TestCase):
    def test_exact_degree_two_quotient_dimension(self):
        report = audit()
        self.assertEqual(report["status"], "EXACT_CERTIFICATE")
        self.assertEqual(report["degree_two_face_ring_basis_size"], 9826)
        self.assertEqual(report["modular_rank_lower_bound"], 3745)
        self.assertEqual(report["rational_parameter_relation_rank"], 3745)
        self.assertEqual(report["rational_quotient_dimension"], 6081)
        self.assertEqual(report["pivot_pairs_count"], 3745)
        self.assertEqual(report["pivot_pairs_sha256"], "277ca6be5fed947fa968dadca20d1c6cfedfc812640932ef05af41b90de11fae")
        self.assertEqual(report["quotient_basis_count"], 6081)
        self.assertEqual(report["quotient_basis_sha256"], "0eda94363500e206a2bacd0dfaf927db075d2bc668acdabc56cb6a933e051a80")

    def test_pinned_pivot_certificate(self):
        self.assertEqual(
            audit()["pivot_pairs_sha256"],
            "277ca6be5fed947fa968dadca20d1c6cfedfc812640932ef05af41b90de11fae",
        )

if __name__ == "__main__":
    unittest.main()
