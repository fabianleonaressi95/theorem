import unittest

from scripts.audits.q6_ambient_link_h2_caps import audit_all_local_h2


class Q6AmbientLinkH2CapTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit_all_local_h2()

    def test_complete_local_homology_and_cap_kernel(self):
        r = self.report
        self.assertEqual(r["prefix_suffix_complexes_checked"], 111990)
        self.assertTrue(r["all_connected"])
        self.assertTrue(r["all_H1_F2_zero"])
        self.assertTrue(r["all_H2_matches_complete_cap_kernel"])

    def test_local_h2_maxima(self):
        self.assertEqual(
            self.report["maximum_beta2_by_type"],
            {
                "3-face-centre": 1,
                "4-face-centre": 7,
                "5-face-centre": 31,
                "suspension-apex": 101,
            },
        )

    def test_beta2_histogram_total(self):
        self.assertEqual(sum(self.report["beta2_histogram"].values()), 111990)
        self.assertEqual(self.report["beta2_histogram"].get(0), 60412)
        self.assertEqual(self.report["beta2_histogram"].get(1), 33980)
        self.assertEqual(self.report["beta2_histogram"].get(7), 7035)
        self.assertEqual(self.report["beta2_histogram"].get(101), 4)


if __name__ == "__main__":
    unittest.main()
