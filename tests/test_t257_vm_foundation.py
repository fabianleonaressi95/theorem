import json
import unittest

from scripts.audit_t257_vm_foundation import OUT, main


class T257VMFoundationTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        main()
        cls.report = json.loads(OUT.read_text())

    def test_audit_passes(self):
        self.assertEqual(self.report["verification"]["result"], "PASS")
        self.assertTrue(all(self.report["checks"].values()))

    def test_minkowski_and_compression_identities(self):
        self.assertTrue(self.report["A_minkowski_vesica"]["checks"]["null_cone_A"])
        comp = self.report["A_minkowski_vesica"]["compression"]["checks"]
        self.assertTrue(comp["C_Ct_equals_I3"])
        self.assertTrue(comp["C_P8_equals_D_C"])
        self.assertTrue(comp["K_orthonormal_rows"])
        self.assertTrue(comp["K_rank_9_kernel_55"])
        self.assertTrue(comp["distinct_64_feature_vectors"])

    def test_parity_is_not_metric(self):
        self.assertTrue(self.report["A_minkowski_vesica"]["compression"]["checks"]["parity_D_is_channel_reflection_not_metric_eta"])
        self.assertEqual(self.report["A_minkowski_vesica"]["parity_vs_metric"]["D"], "diag(1,1,-1) on three-channel reflection-adapted basis")

    def test_bridges_are_not_overclaimed(self):
        self.assertEqual(self.report["B_tetrad_bridge"]["status"], "CONDITIONAL")
        self.assertEqual(self.report["C_quaternionic_bridge"]["status"], "CONDITIONAL")
        self.assertTrue(self.report["D_geo_open_reopening"]["antipodal_vesica_gray_jitterbug"].startswith("OPEN"))


if __name__ == "__main__":
    unittest.main()
