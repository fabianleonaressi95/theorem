import unittest
from scripts.audit_geom_bb_22_pascal_triple_fano_s3 import audit


class GeomBB22PascalTripleFanoS3Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = audit()

    def test_exact_s3_subgroup(self):
        self.assertEqual(self.data["F2_linear_maps"], 6)
        self.assertEqual(self.data["selected_Fano_line"], [1, 2, 3])
        self.assertEqual(self.data["fixed_complement_point"], 4)
        self.assertEqual(self.data["S3_composition_checks"], 36)

    def test_pascal_triple_equivariance(self):
        self.assertEqual(self.data["Pascal_triple_equivariance_checks"], 18)

    def test_s3_embeds_in_s4_and_sign_restricts(self):
        self.assertEqual(self.data["S3_to_S4_embedding_size"], 6)
        self.assertEqual(self.data["orientation_sign_restriction_checks"], 6)
        self.assertEqual(self.data["S4_embedding_composition_checks"], 36)

    def test_no_canonical_identification_overclaim(self):
        self.assertFalse(self.data["canonical_Pascal_to_Fano_frame_claimed"])
        self.assertFalse(self.data["T306_S4_identification_claimed"])


if __name__ == "__main__":
    unittest.main()
