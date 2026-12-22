import unittest

from scripts.audits.t272_c60_transport_holonomy import audit


class T272TransportHolonomyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_status(self):
        self.assertEqual(self.result["status"], "PASS_C60_TRANSPORT_HOLONOMY")

    def test_vertex_holonomy(self):
        v = self.result["vertex_circuits"]
        self.assertEqual(v["count"], 60)
        self.assertLess(v["max_angle_error_rad"], 1e-9)
        self.assertTrue(v["z2_signs_all_positive"])
        for s in v["sample"]:
            self.assertAlmostEqual(s["holonomy_deg"], 12.0, places=6)
            self.assertEqual(s["crossings"], 3)

    def test_pentagon_holonomy(self):
        p = self.result["pentagon_circuits"]
        self.assertEqual(p["count"], 12)
        self.assertLess(p["max_angle_error_rad"], 1e-9)
        self.assertTrue(p["z2_signs_all_positive"])
        self.assertAlmostEqual(p["enclosed_curvature_deg"], 60.0)
        for s in p["sample"]:
            self.assertAlmostEqual(s["holonomy_deg"], 60.0, places=6)
            self.assertAlmostEqual(s["su2_rotation_deg"], 60.0, places=6)
            self.assertEqual(s["su2_sign"], 1.0)
            self.assertEqual(s["crossings"], 5)

    def test_epistemic(self):
        ep = self.result["epistemic_status"]
        self.assertEqual(ep["intrinsic_mobius_structure"], "REFUTED")
        self.assertTrue(ep["z2_monodromy_absent_locally"].startswith("NUMERIC"))
        self.assertEqual(ep["burgers_circuits"], "OPEN (T273+)")

        self.assertIn("no nontrivial Z2", ep["intrinsic_mobius_structure"])
        self.assertTrue(ep["z2_monodromy_absent_locally"].startswith("NUMERIC"))
        self.assertEqual(ep["burgers_circuits"], "OPEN (T273+)")

    def test_t272r_spinor_identities(self):
        s = self.result["t272r_revision"]["spinor_identities"]
        self.assertTrue(s["q_2pi_is_minus_identity"])
        self.assertTrue(s["q_4pi_is_identity"])

    def test_t272r_gauge_and_inverse(self):
        r = self.result["t272r_revision"]
        self.assertEqual(r["gauge_covariance"]["max_angle_drift_under_basepoint_shift"], 0.0)
        self.assertEqual(r["gauge_covariance"]["max_z2_sign_drift"], 0.0)
        self.assertLess(r["inverse_circuit"]["so3_inverse_err"], 1e-9)
        self.assertLess(r["inverse_circuit"]["su2_inverse_err"], 1e-9)


if __name__ == "__main__":
    unittest.main()
