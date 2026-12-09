import unittest

from scripts.audits.q6_gray_prefix_suffix_h1 import build_report


class Q6GrayPrefixSuffixH1Tests(unittest.TestCase):
    def test_exact_h1_gate_on_all_prefixes_and_suffixes(self):
        report = build_report()
        self.assertEqual(report["prefixes_checked"], 63)
        self.assertEqual(report["suffixes_checked"], 63)
        self.assertEqual(report["total_induced_complexes_checked"], 126)
        self.assertTrue(report["all_connected"])
        self.assertTrue(report["all_first_betti_zero_over_Q"])
        self.assertTrue(all(
            row["prefix"]["beta1_over_Q"] == 0
            and row["suffix"]["beta1_over_Q"] == 0
            for row in report["rows"]
        ))

    def test_symmetric_middle_cut(self):
        middle = build_report()["rows"][31]
        self.assertEqual(middle["prefix"]["vertices"], 32)
        self.assertEqual(middle["suffix"]["vertices"], 32)
        self.assertEqual(middle["prefix"]["edges"], 80)
        self.assertEqual(middle["suffix"]["edges"], 80)
        self.assertEqual(middle["prefix"]["squares"], 80)
        self.assertEqual(middle["suffix"]["squares"], 80)


if __name__ == "__main__":
    unittest.main()
