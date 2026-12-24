import unittest

from scripts.audits.adiprasito_relative_augmentation_matrix import verify


class RelativeAugmentationMatrixTests(unittest.TestCase):
    def payload(self):
        return {
            "coefficient_field": "Q",
            "basis_provenance": "synthetic unit-test bases; not source-derived",
            "maps": {
                "R0": [["1", "0"], ["0", "1"]],
                "CII": [["1", "0"], ["0", "1"]],
                "T": [["2", "0"], ["0", "3"]],
                "R1": [["2", "0"], ["0", "3"]],
            },
            "target_is_identified_cone_II_summand": True,
        }

    def test_exact_commuting_square(self):
        result = verify(self.payload())
        self.assertTrue(result["augmentation_square_exact"])
        self.assertEqual(result["augmentation_defect_rank"], 0)
        self.assertTrue(result["CII_surjective_onto_declared_B1"])
        self.assertTrue(result["image_transport_conclusion_licensed"])

    def test_noncommuting_square_is_rejected(self):
        payload = self.payload()
        payload["maps"]["R1"] = [["1", "0"], ["0", "3"]]
        result = verify(payload)
        self.assertFalse(result["augmentation_square_exact"])
        self.assertGreater(result["augmentation_defect_rank"], 0)
        self.assertFalse(result["image_transport_conclusion_licensed"])

    def test_surjectivity_and_target_identity_are_separate_gates(self):
        payload = self.payload()
        payload["maps"]["CII"] = [["1", "0"], ["0", "0"]]
        payload["maps"]["T"] = [["2", "0"], ["0", "0"]]
        payload["maps"]["R1"] = [["2", "0"], ["0", "0"]]
        result = verify(payload)
        self.assertTrue(result["augmentation_square_exact"])
        self.assertFalse(result["CII_surjective_onto_declared_B1"])
        self.assertFalse(result["image_transport_conclusion_licensed"])

        payload = self.payload()
        payload["target_is_identified_cone_II_summand"] = False
        result = verify(payload)
        self.assertTrue(result["augmentation_square_exact"])
        self.assertFalse(result["image_transport_conclusion_licensed"])

    def test_missing_basis_provenance_is_rejected(self):
        payload = self.payload()
        payload["basis_provenance"] = " "
        with self.assertRaises(ValueError):
            verify(payload)


if __name__ == "__main__":
    unittest.main()
