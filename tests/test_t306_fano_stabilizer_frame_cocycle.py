import unittest

from scripts.audit_t306_fano_stabilizer_frame_cocycle import (
    audit, gl32, E1, act, I3
)


class T306FanoStabilizerCocycleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_group_and_orbit_sizes(self):
        self.assertEqual(len(gl32()), 168)
        self.assertEqual(self.result["exact"]["nonzero_F2_3_points"], 7)
        self.assertEqual(self.result["exact"]["all_F2_3_points_including_origin"], 8)

    def test_local_stabilizer_is_s4_and_rotates_properly(self):
        exact = self.result["exact"]
        self.assertEqual(exact["point_stabilizer_order"], 24)
        self.assertEqual(exact["local_SO3_image_order"], 24)
        self.assertTrue(exact["local_SO3_image_is_proper"])

    def test_induced_cocycle_exhaustive_identity(self):
        self.assertEqual(self.result["exact"]["cocycle_identity_checks"],
                         168 * 168 * 8)

    def test_two_channel_swap_is_equivariant(self):
        self.assertEqual(
            self.result["construction"]["channel_swap_equivariance_checks"],
            168 * 168 * 8 * 8
        )

    def test_complementary_half_turn_is_compatible(self):
        self.assertTrue(
            self.result["exact"]["local_SO3_image_contains_complementary_half_turn"]
        )
        self.assertGreater(
            self.result["exact"]["complementary_frame_equivariance_checks"], 0
        )

    def test_continuous_jitterbug_remains_open(self):
        self.assertEqual(
            self.result["epistemic_boundary"]["continuous_Jitterbug_panel_realization"],
            "OPEN"
        )


if __name__ == "__main__":
    unittest.main()
