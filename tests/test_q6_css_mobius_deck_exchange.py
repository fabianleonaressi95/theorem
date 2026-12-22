import unittest

from scripts.audit_q6_css_mobius_deck_exchange import (
    CYCLE12,
    build_deck_data,
    complement_bits,
    hamming,
    is_edge,
)


class Q6CssMobiusDeckExchangeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = build_deck_data()

    def test_cycle12_is_valid_6cube_cycle(self):
        self.assertEqual(len(CYCLE12), 12)
        self.assertEqual(len(set(CYCLE12)), 12)
        for i, a in enumerate(CYCLE12):
            self.assertTrue(is_edge(a, CYCLE12[(i + 1) % 12]))

    def test_deck_exchange_is_shift_by_12(self):
        q6 = self.data["q6_construction"]
        self.assertTrue(q6["deck_matches_tau_j_plus_12"])
        self.assertEqual(q6["deck_transpositions"], 12)
        self.assertEqual(q6["deck_eigenvalue_multiplicities_on_24"], {"+1": 12, "-1": 12})
        self.assertEqual(q6["quotient_orbits"], 12)
        self.assertTrue(q6["quotient_is_C12"])

    def test_complement_translate_disjoint_and_css_link(self):
        q6 = self.data["q6_construction"]
        css = self.data["css_isometry_link"]
        self.assertTrue(q6["complement_translate_disjoint"])
        self.assertEqual(q6["total_vertices"], 24)
        self.assertTrue(css["complement_equals_permutation_p_on_all_24"])
        self.assertEqual(css["restricted_R_transpositions"], 12)

    def test_holonomy_minus_one_remains_open_with_reason(self):
        hol = self.data["mobius_holonomy_minus_one"]
        self.assertEqual(hol["status"], "OPEN")
        self.assertEqual(hol["coordinate_induced_sign_holonomy"], "+1 (all coordinate counts even)")
        self.assertTrue(all(c % 2 == 0 for c in hol["coordinate_flip_counts_on_base_cycle"]))
        self.assertIn("chain map", hol["reason"])

    def test_four_control_audit_statuses(self):
        controls = self.data["four_control_audit"]
        self.assertEqual(controls["1_intertwining_VR_equals_Rcss_V"], "CERTIFIED_IN_PR_1591")
        self.assertEqual(controls["2_monodromy_deck_exchange"], "CERTIFIED_ON_EXPLICIT_24_SET")
        self.assertEqual(controls["3_sign_holonomy_minus_one"], "OPEN_NEEDS_SIGNED_TRANSPORT")
        self.assertEqual(controls["4_600cell_anti_twin_equivariance"], "OPEN_PENDING_PR_1552")
        self.assertEqual(self.data["verification"]["result"], "PASS_CERTIFIED_PARTS_OPEN_HOLONOMY")


if __name__ == "__main__":
    unittest.main()
