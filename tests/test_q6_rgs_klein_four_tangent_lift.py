import unittest

from audits.q6_rgs_klein_four_tangent_lift import build_report


class Q6RgsKleinFourTangentLiftTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = build_report()

    def test_only_antitwin_generator_has_geometric_R3_lift(self):
        rows = {row["element"]: row for row in self.report["elements"]}
        self.assertTrue(rows["antitwin"]["signed_coordinate_permutation_lift"])
        self.assertFalse(rows["q6_antipode"]["signed_coordinate_permutation_lift"])
        self.assertFalse(rows["product"]["signed_coordinate_permutation_lift"])
        self.assertGreater(rows["q6_antipode"]["orthogonal_invariant_gram_residual_max"], 1e-6)
        self.assertGreater(rows["product"]["orthogonal_invariant_gram_residual_max"], 1e-6)
        self.assertGreater(rows["product"]["best_O3_procrustes_fro_residual"], 1e-6)

    def test_antitwin_lifts_to_the_188d_tangent_and_feature_frame(self):
        residuals = self.report["antitwin_188d_action_residuals"]
        self.assertLess(residuals["Q_orthonormality_fro"], 1e-9)
        self.assertLess(residuals["ambient_tangent_invariance_fro"], 1e-9)
        self.assertLess(residuals["R_AT_orthogonality_fro"], 1e-9)
        self.assertLess(residuals["R_AT_involution_fro"], 1e-9)
        self.assertLess(residuals["R_AT_A_minus_A_Pi_AT_fro"], 1e-9)

    def test_full_klein_four_geometric_lift_is_not_claimed(self):
        self.assertFalse(self.report["geometric_lift"]["full_H_lift"])
        self.assertTrue(all(self.report["checks"].values()))


if __name__ == "__main__":
    unittest.main()
