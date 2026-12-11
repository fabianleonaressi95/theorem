"""Tests for T241 symmetry restriction of the Johnson H1 transfer image."""
import unittest

from audits.q6_t241_h1_transfer_mixed_sector import audit


class T241H1TransferMixedSectorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exact_stabilizer(self):
        self.assertEqual(self.result["full_T201_group_order"], 4608)
        self.assertEqual(self.result["T201_group_preserving_Johnson_vertices"], 144)
        self.assertEqual(self.result["T228_face_stabilizer_inside_that_group"], 4)
        self.assertIn("V4", self.result["common_stabilizer"])

    def test_exact_characters(self):
        self.assertEqual(self.result["H1_character"], [11, 1, -1, -3])
        self.assertEqual(self.result["V11_character"], [49, 1, 9, 1])
        self.assertEqual(self.result["chain_traces_C0_C1_C2"],
                         [[20, 90, 60], [0, 0, 0], [4, -2, -4], [0, -4, 0]])

    def test_restriction_is_not_a_canonical_identification(self):
        self.assertEqual(self.result["H1_V4_irrep_multiplicities"],
                         {"++": 2, "+-": 4, "-+": 3, "--": 2})
        self.assertEqual(self.result["V11_V4_irrep_multiplicities"],
                         {"++": 15, "+-": 10, "-+": 14, "--": 10})
        self.assertEqual(self.result["dim_Hom_V4(H1, V11)"], 132)
        self.assertEqual(self.result["H1_transfer_image_dimension"], 11)
        self.assertTrue(self.result["H1_transfer_image_primitive"])


if __name__ == "__main__":
    unittest.main()
