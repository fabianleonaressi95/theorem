import unittest

from q6_split_hodge_transfer import audit_split_hodge_transfer


class Q6SplitHodgeTransferTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit_split_hodge_transfer()

    def test_section_retraction_and_projector(self):
        self.assertTrue(all(self.result["section_retraction_RP_identity"].values()))
        self.assertTrue(all(self.result["idempotent_projector_PR"].values()))

    def test_both_maps_and_projector_are_cochain_maps(self):
        self.assertTrue(all(self.result["cochain_pullback_commutes_with_d"].values()))
        self.assertTrue(all(self.result["cochain_retraction_commutes_with_d"].values()))
        self.assertTrue(all(self.result["projector_commutes_with_d"].values()))

    def test_adapted_metric_is_symmetric_and_makes_pullback_isometric(self):
        self.assertTrue(all(self.result["metric_is_symmetric"].values()))
        self.assertTrue(all(self.result["pullback_is_isometric"].values()))
        self.assertTrue(all(self.result["pullback_adjoint_is_retraction"].values()))

    def test_weighted_adjoint_intertwines_exactly(self):
        self.assertTrue(all(
            self.result["weighted_adjoint_intertwining_weak_form"].values()
        ))

    def test_metric_is_not_diagonal_in_standard_cell_basis(self):
        self.assertTrue(any(
            count > 0
            for count in self.result["metric_off_diagonal_entries"].values()
        ))
        self.assertFalse(any(
            self.result["metric_is_diagonal_in_standard_cell_basis"].values()
        ))

    def test_all_certificates_pass(self):
        self.assertTrue(self.result["all_exact_certificates_pass"])


if __name__ == "__main__":
    unittest.main()
