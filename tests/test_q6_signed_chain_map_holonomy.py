import unittest

from scripts.audit_q6_signed_chain_map_holonomy import build_signed_chain_data
from scripts.audit_q6_antipodal_isometry import edge_incidence_rows, face_boundary_rows, logical_operators, parity


class Q6SignedChainMapHolonomyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = build_signed_chain_data()
        cls.hx_rows = edge_incidence_rows()
        cls.hz_rows = face_boundary_rows()
        cls.logical_x, cls.logical_z = logical_operators()

    def test_certificate_and_target_cycle(self):
        self.assertEqual(self.data["certificate"], "q6_signed_chain_map_meridional_holonomy")
        target = self.data["target_cycle"]
        self.assertEqual(target["name"], "logical_Z_path")
        self.assertEqual(target["support_edge_indices"], [0, 112, 160, 180, 188, 191])
        self.assertTrue(target["in_ker_boundary1"])
        self.assertTrue(target["nontrivial_in_H1"])

    def test_sign_local_system_holonomy_minus_one(self):
        sign = self.data["sign_local_system"]
        self.assertTrue(sign["cocycle_verified_on_all_faces"])
        self.assertEqual(sign["meridional_holonomy"], -1)
        self.assertFalse(sign["holonomy_is_coboundary_trivial"])
        # Re-verify cocycle and evaluation directly.
        sigma = 0
        for i in sign["sigma_support_edge_indices"]:
            sigma |= 1 << i
        self.assertTrue(all(parity(face & sigma) == 0 for face in self.hz_rows))
        self.assertEqual(parity(self.logical_z & sigma), 1)

    def test_deck_exchange_and_invariant_sign(self):
        deck = self.data["deck_exchange"]
        self.assertEqual(deck["edge_pairs"], 96)
        self.assertTrue(deck["deck_is_involution_without_fixed_points"])
        self.assertEqual(deck["deck_transpositions_on_edges"], 96)
        self.assertEqual(deck["deck_invariant_sign_local_system"], "FOUND")
        self.assertEqual(self.data["chain_map_status"]["deck_exchange_preserved"], True)

    def test_four_control_audit_statuses(self):
        controls = self.data["four_control_audit"]
        self.assertEqual(controls["1_intertwining_VR_equals_Rcss_V"], "CERTIFIED_IN_PR_1591")
        self.assertEqual(controls["2_monodromy_deck_exchange"], "CERTIFIED_ON_EXPLICIT_24_SET")
        self.assertEqual(controls["3_sign_holonomy_minus_one"], "CERTIFIED_AS_SIGNED_COCYCLE_ON_LOGICAL_Z")
        self.assertEqual(controls["4_600cell_anti_twin_equivariance"], "OPEN_PENDING_PR_1552")
        self.assertEqual(self.data["verification"]["result"], "PASS")


if __name__ == "__main__":
    unittest.main()
