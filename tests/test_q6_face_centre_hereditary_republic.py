import unittest

from scripts.audits.q6_face_centre_hereditary_republic import build_report


class Q6FaceCentreHereditaryRepublicTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = build_report()

    def test_simplicial_republic_and_induced_q6_core(self):
        r = self.report
        self.assertEqual(r["f_vector"], [304, 1152, 960])
        self.assertEqual(r["core"]["vertices"], 64)
        self.assertEqual(r["core"]["edges"], 192)
        self.assertIn("exactly Q6", r["core"]["induced_subcomplex"])

    def test_all_hereditary_link_cuts(self):
        r = self.report["hereditary_links"]
        self.assertEqual(r["links_checked"], 304)
        self.assertEqual(r["prefix_suffix_cuts_checked"], 2000)
        self.assertTrue(r["all_link_prefixes_connected"])
        self.assertTrue(r["all_link_suffixes_connected"])
        self.assertTrue(r["all_links_have_st_ordering"])

    def test_all_global_prefix_suffix_degree_one_gates(self):
        r = self.report["global_order"]
        self.assertEqual(r["global_prefix_suffix_cuts_checked"], 303)
        self.assertTrue(r["all_core_prefix_suffix_H1_zero_over_Q"])
        self.assertTrue(r["all_face_centre_fans_are_path_or_cycle_cones"])


if __name__ == "__main__":
    unittest.main()
