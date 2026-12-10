import unittest

from scripts.audits.q6_ambient_s6_f_vector import (
    EXPECTED_F, EXPECTED_H, audit, h_vector,
)


class Q6AmbientS6FVectorTests(unittest.TestCase):
    def test_exact_f_and_h_vectors(self):
        report = audit()
        self.assertEqual(tuple(report["f_vector"]), EXPECTED_F)
        self.assertEqual(tuple(report["h_vector"]), EXPECTED_H)
        self.assertEqual(report["status"], "EXACT_CERTIFICATE")

    def test_h_vector_transform(self):
        self.assertEqual(
            h_vector(EXPECTED_F),
            EXPECTED_H,
        )

    def test_codimension_one_incidence_and_euler(self):
        report = audit()
        self.assertEqual(report["codimension_one_faces"], 161280)
        self.assertEqual(
            report["codimension_one_incidence_histogram"], {"2": 161280}
        )
        self.assertEqual(report["euler_characteristic"], 2)


if __name__ == "__main__":
    unittest.main()
