import json
import unittest

from scripts.audit_t257_geo_extended_jitterbug import OUT_JSON, main


class T257GeoExtendedJitterbugTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        main()
        cls.report = json.loads(OUT_JSON.read_text())

    def test_audit_passes(self):
        self.assertEqual(self.report["verification"]["result"], "PASS")
        self.assertTrue(all(self.report["checks"].values()))

    def test_sequence_and_counts(self):
        self.assertEqual(self.report["source_sequence"], "O -> I -> C -> S -> RC (In2Infinity Extended Jitterbug; S = snub cube)")
        self.assertEqual(self.report["duals"]["cuboctahedron_dual_rhombic_dodecahedron"]["rhombic_dodecahedron"], {"V": 14, "E": 24, "F": 12, "Euler": 2})

    def test_angle_convention_is_not_overclaimed(self):
        angle = self.report["controls"]["angle_22_5_vs_standard"]
        self.assertAlmostEqual(angle["standard_snub_twist_deg"], 16.46756040038636, places=9)
        self.assertAlmostEqual(angle["difference_deg"], 6.03243959961364, places=9)
        self.assertEqual(angle["status"], "CONDITIONAL")

    def test_open_items_are_explicit(self):
        self.assertEqual(self.report["controls"]["rotation_axes"]["status"], "OPEN")
        self.assertEqual(self.report["q6_vesica_bridge"]["pass_3_antipodal_pair_selection_criterion"]["status"], "OPEN")


if __name__ == "__main__":
    unittest.main()
