import unittest

from scripts.audit_vesica_jitterbug_frame_transport import audit


class VesicaJitterbugFrameTransportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # The Gray continuation is the expensive part; compute it once.
        cls.result = audit(ds=0.05)

    def test_six_cycle_contacts_are_actual_shared_point_joints(self):
        result = self.result
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(len(result["selected_contact_edges"]), 6)
        self.assertTrue(all(x["shared_joint_count"] == 1 for x in result["selected_contact_edges"]))
        self.assertLess(result["residuals"]["max_shared_joint_position"], 1e-8)
        self.assertLess(result["residuals"]["max_relative_rotation_orthogonality"], 1e-8)
        self.assertLess(result["residuals"]["max_relative_rotation_determinant_error"], 1e-8)

    def test_cycle_product_is_labelled_as_gauge_identity(self):
        result = self.result
        self.assertEqual(
            result["classification"]["cycle_product"],
            "FRAME_GAUGE_TELESCOPING_IDENTITY_NOT_PHYSICAL_HOLONOMY",
        )
        self.assertLess(result["residuals"]["max_cycle_product_minus_identity"], 1e-10)
        self.assertEqual(result["classification"]["physical_hinge_transport"],
                         "NOT_DEFINED: adjacent panels share a point joint, not a common edge")

    def test_omitted_panels_remain_connected(self):
        result = self.result
        self.assertEqual(
            [x["contacts_to_selected_cycle"] for x in result["omitted_antipodal_panels"]],
            [3, 3],
        )


if __name__ == "__main__":
    unittest.main()
