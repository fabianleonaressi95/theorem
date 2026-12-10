import unittest

from scripts.audits.q6_track_b_global_sdr import build_report


class TestQ6TrackBGlobalSDR(unittest.TestCase):
    def test_all_303_prefixes_are_induced_and_retraction_is_well_defined(self):
        report = build_report()
        self.assertEqual(report["status"],
                         "AUDIT_INPUT_ONLY_TRACK_B_DERIVED_SDR")
        self.assertEqual(report["prefixes_checked"], 303)
        self.assertEqual(report["star_separation"]["vertex_pairs_checked"], 46056)
        self.assertEqual(report["star_separation"]["adjacent_pairs"], 1152)
        self.assertEqual(report["star_separation"]["nonadjacent_pairs"], 44904)
        self.assertTrue(report["star_separation"]["nonadjacent_closed_stars_disjoint"])
        self.assertTrue(report["star_separation"]["all_pairwise_intersections_are_contained_in_tabula"])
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
