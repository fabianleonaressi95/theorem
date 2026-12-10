import unittest

from scripts.audits.q6_track_b_global_sdr import build_report


class TestQ6TrackBGlobalSDR(unittest.TestCase):
    def test_all_303_prefixes_are_induced_and_retraction_is_well_defined(self):
        report = build_report()
        self.assertEqual(report["status"],
                         "EXACT_CERTIFICATE_TRACK_B_ALL_PREFIX_SDR_INPUT")
        self.assertEqual(report["prefixes_checked"], 303)
        self.assertTrue(report["full_prefix_included"])
        self.assertEqual(report["full_prefix"]["prefix_vertices"], 304)
        self.assertTrue(report["full_prefix"]["intersection_retraction_well_defined_on_republic_faces"])
        self.assertEqual(len(report["all_prefixes"]), 303)
        self.assertTrue(all(row["induced_subcomplex"]
                            for row in report["all_prefixes"]))
        self.assertTrue(all(
            row["intersection_retraction_well_defined_on_republic_faces"]
            for row in report["all_prefixes"]
        ))

    def test_prefix_hashes_are_unique_for_this_order(self):
        report = build_report()
        hashes = [row["prefix_hash_sha256"] for row in report["all_prefixes"]]
        self.assertEqual(len(hashes), len(set(hashes)))


if __name__ == "__main__":
    unittest.main()
