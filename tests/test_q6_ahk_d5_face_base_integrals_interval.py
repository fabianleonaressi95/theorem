import unittest

from scripts.q6_ahk_d5_face_base_integrals_interval import compute


class IntervalFaceBaseTests(unittest.TestCase):
    def test_three_representatives_enclose_independent_high_precision_values(self):
        rows, summary = compute(subdivisions=512, dps=30)
        self.assertEqual(len(rows), 5)
        self.assertEqual(summary["symmetry_representative_count"], 3)
        self.assertTrue(summary["interval_certified"])
        expected = {
            "1,2,3,4": 0.4266189512981320,
            "1,2,3,5": 0.6426728397152977,
            "1,2,4,5": 0.7105257968551687,
            "1,3,4,5": 0.6426728397152977,
            "2,3,4,5": 0.4266189512981320,
        }
        for row in rows:
            value = expected[row["subset_1_based"]]
            self.assertLessEqual(float(row["base_integral_lower"]), value)
            self.assertGreaterEqual(float(row["base_integral_upper"]), value)
            self.assertEqual(row["status"], "INTERVAL_RANGE_ENCLOSURE")

    def test_reflection_identifications_are_exactly_reused(self):
        rows, _ = compute(subdivisions=128, dps=25)
        by_face = {row["subset_1_based"]: row for row in rows}
        self.assertEqual(
            by_face["1,3,4,5"]["base_integral_lower"],
            by_face["1,2,3,5"]["base_integral_lower"],
        )
        self.assertEqual(
            by_face["2,3,4,5"]["base_integral_upper"],
            by_face["1,2,3,4"]["base_integral_upper"],
        )


if __name__ == "__main__":
    unittest.main()
