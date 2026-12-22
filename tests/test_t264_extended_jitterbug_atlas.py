import math
import unittest

from scripts.audits.t264_extended_jitterbug_atlas import audit


class T264ExtendedJitterbugAtlasTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()
        cls.configs = cls.result["configurations"]

    def test_status_and_euler(self):
        self.assertEqual(self.result["status"], "PASS_ATLAS_COUNTS_DEBTS_OPEN_MAPS")
        for name in ("octahedron", "icosahedron", "cuboctahedron",
                     "snub_cube", "rhombicuboctahedron", "jessen_icosahedron"):
            self.assertEqual(self.configs[name]["euler"], 2, name)

    def test_constructed_defects_satisfy_gauss_bonnet(self):
        for name in ("octahedron", "icosahedron", "cuboctahedron"):
            c = self.configs[name]
            self.assertAlmostEqual(c["total_frank_charge_sr"], 4.0 * math.pi, places=9)
            self.assertLess(c["gauss_bonnet_residual"], 1e-9)

    def test_expected_counts(self):
        self.assertEqual((self.configs["octahedron"]["V"], self.configs["octahedron"]["F"]), (6, 8))
        self.assertEqual((self.configs["icosahedron"]["V"], self.configs["icosahedron"]["F"]), (12, 20))
        self.assertEqual((self.configs["cuboctahedron"]["V"], self.configs["cuboctahedron"]["F"]), (12, 14))
        self.assertEqual((self.configs["snub_cube"]["V"], self.configs["snub_cube"]["E"], self.configs["snub_cube"]["F"]), (24, 60, 38))
        self.assertEqual((self.configs["rhombicuboctahedron"]["V"], self.configs["rhombicuboctahedron"]["E"], self.configs["rhombicuboctahedron"]["F"]), (24, 48, 26))

    def test_defect_distribution(self):
        self.assertTrue(all(abs(d - 2 * math.pi / 3) < 1e-9 for d in self.configs["octahedron"]["defects_per_vertex_sr"]))
        self.assertTrue(all(abs(d - math.pi / 3) < 1e-9 for d in self.configs["icosahedron"]["defects_per_vertex_sr"]))
        self.assertTrue(all(abs(d - math.pi / 3) < 1e-9 for d in self.configs["cuboctahedron"]["defects_per_vertex_sr"]))

    def test_open_items_not_promoted(self):
        ep = self.result["epistemic_status"]
        self.assertEqual(ep["continuous_extended_jitterbug_motion"], "OPEN")
        self.assertEqual(ep["inter_configuration_maps"], "OPEN")
        self.assertEqual(ep["frank_defects_SC_RCO_Jessen"], "OPEN")
        self.assertEqual(ep["chiral_branch_transport"], "OPEN")
        self.assertEqual(ep["jessen_monodromy"], "OPEN")
        self.assertEqual(self.configs["snub_cube"]["chiralities"], 2)
        self.assertIn("classic", self.configs["jessen_icosahedron"]["branch"])


if __name__ == "__main__":
    unittest.main()
