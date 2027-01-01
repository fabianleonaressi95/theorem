import unittest

from scripts.audit_q6_singlet_pair_code import audit_singlet_pair_code


class Q6SingletPairCodeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit_singlet_pair_code()

    def test_hodge_compatible_su3_so3_singlets(self):
        r = self.result
        self.assertTrue(r["all_eight_SU3_generators_annihilate_both_singlets"])
        self.assertTrue(r["all_three_observer_SO3_generators_annihilate_both_singlets"])
        self.assertTrue(r["Hodge_Spin_lift_preserves_pair"])
        self.assertEqual(r["singlet_projector_ranks"], [1, 1])
        self.assertLess(r["singlet_projector_residual_max"], 1e-12)

    def test_fixed_parity_rank_two_no_go(self):
        self.assertTrue(self.result["no_rank2_invariant_subspace_in_one_fixed_parity_sector"])
        for sector in self.result["fixed_parity_decomposition"]:
            self.assertEqual((sector["dimension"], sector["triplet_rank"], sector["singlet_rank"]), (4, 3, 1))

    def test_physical_stabilizer_code_and_logical_pair(self):
        code = self.result["CSS_isometry_image"]
        self.assertEqual(code["image_code_stabilizers"]["unselected_X_checks"], 57)
        self.assertEqual(code["image_code_stabilizers"]["Z_face_checks"], 129)
        self.assertEqual(code["image_code_stabilizers"]["spectator_checks"], 3)
        self.assertEqual(code["image_code_stabilizers"]["Hodge_pair_stabilizers"], 2)
        self.assertEqual(code["total_stabilizer_rank"], 191)
        self.assertEqual(code["pure_X_stabilizer_rank"] + code["pure_Z_stabilizer_rank"], 190)
        self.assertTrue(code["mixed_generator_X_component_independent"])
        self.assertTrue(code["mixed_generator_Z_component_independent"])
        self.assertFalse(code["CSS_in_displayed_frame"])
        self.assertEqual(self.result["logical_pair"]["symplectic_product"], 1)

    def test_distance_is_not_overclaimed(self):
        self.assertTrue(self.result["distance"].startswith("OPEN; explicit logical representative gives d_new <="))


if __name__ == "__main__":
    unittest.main()
