import csv
from hashlib import sha256
import unittest
from pathlib import Path

from scripts.audits.q6_ambient_s6_artinian_degree2 import audit

class Q6AmbientS6ArtinianDegree2Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit()

    def test_exact_degree_two_quotient_dimension(self):
        report = self.report
        self.assertEqual(report["status"], "EXACT_CERTIFICATE")
        self.assertEqual(report["degree_two_face_ring_basis_size"], 9826)
        self.assertEqual(report["modular_rank_lower_bound"], 3745)
        self.assertEqual(report["rational_parameter_relation_rank"], 3745)
        self.assertEqual(report["rational_quotient_dimension"], 6081)
        self.assertEqual(report["pivot_pairs_count"], 3745)
        self.assertEqual(report["pivot_pairs_sha256"], "277ca6be5fed947fa968dadca20d1c6cfedfc812640932ef05af41b90de11fae")
        self.assertEqual(report["quotient_basis_count"], 6081)
        self.assertEqual(report["quotient_basis_sha256"], "0eda94363500e206a2bacd0dfaf927db075d2bc668acdabc56cb6a933e051a80")
        basis_path = Path(__file__).resolve().parents[1] / "data" / "q6_s6_artinian_A2_basis.csv"
        with basis_path.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(len(rows), 6081)
        self.assertEqual([int(row["basis_index"]) for row in rows], list(range(6081)))
        basis = [(int(row["monomial_u"]), int(row["monomial_v"])) for row in rows]
        self.assertEqual(len(set(basis)), 6081)
        self.assertTrue(all(u < v for u, v in basis))
        basis_csv_digest = sha256(
            ("\n".join(f"{u},{v}" for u, v in basis) + "\n").encode()
        ).hexdigest()
        self.assertEqual(
            basis_csv_digest,
            "b833b5912af571acf31be353c7f34a08ceab55901e9803f6b03fefea41cbd8e0",
        )
        self.assertEqual(report["quotient_basis_csv_sha256"], basis_csv_digest)

    def test_pinned_pivot_certificate(self):
        self.assertEqual(
            self.report["pivot_pairs_sha256"],
            "277ca6be5fed947fa968dadca20d1c6cfedfc812640932ef05af41b90de11fae",
        )

if __name__ == "__main__":
    unittest.main()
