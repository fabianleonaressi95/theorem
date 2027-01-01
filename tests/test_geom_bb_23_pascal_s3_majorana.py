import unittest
from scripts.audit_geom_bb_23_pascal_s3_majorana import audit


class GeomBB23PascalS3MajoranaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = audit()

    def test_s3_is_proper_rotation_representation(self):
        self.assertEqual(self.data["S3_elements"], 6)
        self.assertEqual(self.data["distinct_SO3_matrices"], 6)
        self.assertEqual(self.data["determinant_checks"], 6)
        self.assertEqual(self.data["orthogonality_checks"], 6)
        self.assertEqual(self.data["representation_law_checks"], 36)

    def test_two_channel_complex_structure_covariance(self):
        self.assertEqual(self.data["two_channel_covariance_checks"], 216)
        self.assertGreater(self.data["independent_pairs_moving_Q_equals_I"], 0)

    def test_relative_frame_action_is_a_group_action(self):
        self.assertEqual(self.data["relative_frame_action_composition_checks"], 7776)

    def test_diagonal_action_preserves_reference_frame(self):
        self.assertEqual(self.data["diagonal_Q_equals_I_fixed_checks"], 6)


if __name__ == "__main__":
    unittest.main()
