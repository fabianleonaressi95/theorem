import unittest
from scripts.audit_geom_bb_24_explicit_s3_t306_intertwiner import audit


class GeomBB24ExplicitIntertwinerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = audit()

    def test_isometric_embedding(self):
        self.assertTrue(self.data["columns_in_standard_S4_module"])
        self.assertEqual(self.data["orthogonality_scaled_gram"],
                         [[36, 0, 0], [0, 36, 0], [0, 0, 36]])

    def test_all_six_intertwining_identities(self):
        self.assertEqual(self.data["intertwiner_checks"], 6)

    def test_both_actions_are_proper_rotations(self):
        self.assertEqual(self.data["source_SO3_checks"], 6)
        self.assertEqual(self.data["target_SO3_checks_in_O_frame"], 6)

    def test_group_law(self):
        self.assertEqual(self.data["group_law_checks"], 36)


if __name__ == "__main__":
    unittest.main()
