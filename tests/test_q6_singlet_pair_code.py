import unittest

from scripts.audit_q6_singlet_pair_code import audit_singlet_pair_code


class Q6SingletPairCodeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit_singlet_pair_code()

    def test_su3_so3_and_hodge_invariance(self):
        r = self.result
        self.assertTrue(r["SU3_all_eight_generators_annihilate_both_singlets"])
        self.assertTrue(r["SO3_all_three_generators_annihilate_both_singlets"])
        self.assertTrue(r["Hodge_Spin_lift_preserves_subspace"])
        self.assertLess(r["SU3_projector_commutator_max"], 1e-12)
        self.assertLess(r["SO3_projector_commutator_max"], 1e-12)

    def test_no_fixed_parity_rank_two_invariant_fiber(self):
        self.assertTrue(self.result["no_rank2_invariant_subspace_within_one_fixed_parity_sector"])
        for sector in self.result["fixed_parity_decomposition"]:
            self.assertEqual((sector["dimension"], sector["triplet_rank"], sector["singlet_rank"]), (4, 3, 1))

    def test_new_stabilizer_code_and_logical_pair(self):
        code = self.result["new_code_stabilizers"]
        self.assertEqual(code["common_X_check_rank"], 61)
        self.assertEqual(code["Z_check_rank"], 129)
        self.assertEqual(code["total_independent_stabilizer_rank"], 191)
        self.assertFalse(code["CSS"])
        self.assertEqual(self.result["new_logical_pair"]["symplectic_product"], 1)

    def test_distance_is_not_overclaimed(self):
        self.assertEqual(self.result["distance"], "OPEN; no error-correction or protection claim")


if __name__ == "__main__":
    unittest.main()
