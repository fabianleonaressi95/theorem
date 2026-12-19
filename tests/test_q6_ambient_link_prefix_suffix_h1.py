import unittest

from scripts.audits.q6_ambient_link_prefix_suffix_h1 import audit_all_ambient_links


class Q6AmbientLinkPrefixSuffixH1Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit_all_ambient_links()

    def test_ambient_six_sphere_and_republic_sizes(self):
        r = self.report
        self.assertEqual(r["ambient_vertices"], 538)
        self.assertEqual(r["ambient_6_simplices"], 46080)
        self.assertEqual(r["republic_vertices"], 304)
        self.assertTrue(r["republic_is_full_subcomplex"])
        self.assertEqual(r["distinct_republic_triangles_seen"], 960)
        self.assertEqual(r["ambient_facets_per_republic_triangle"], {"48": 960})
        self.assertEqual(r["minimum_facets_per_republic_triangle"], 48)
        self.assertEqual(r["maximum_facets_per_republic_triangle"], 48)
        self.assertEqual(r["external_ambient_vertices"], 234)

    def test_all_external_link_prefix_suffix_cuts(self):
        r = self.report
        self.assertEqual(r["prefix_suffix_cuts_checked"], 111990)
        self.assertTrue(r["all_nonempty_external_link_prefixes_connected"])
        self.assertTrue(r["all_nonempty_external_link_suffixes_connected"])
        self.assertTrue(r["all_external_link_prefixes_H1_F2_zero"])
        self.assertTrue(r["all_external_link_suffixes_H1_F2_zero"])

    def test_external_vertex_types(self):
        self.assertEqual(
            self.report["external_vertex_types"],
            {
                "3-face-centre": 160,
                "4-face-centre": 60,
                "5-face-centre": 12,
                "suspension-apex": 2,
            },
        )


if __name__ == "__main__":
    unittest.main()
