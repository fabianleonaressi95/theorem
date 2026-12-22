import unittest
from scripts.audit_t303k_so3_fano_embedding_obstruction import audit

class T303kSO3FanoEmbeddingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report=audit()

    def test_group_and_fano_incidence(self):
        e=self.report["exact"]
        self.assertEqual(e["GL3_2_order"],168)
        self.assertEqual(e["Fano_points"],7)
        self.assertEqual(e["Fano_lines"],7)
        self.assertEqual(e["Fano_line_preservation_checks"],168)

    def test_faithful_so7_embedding(self):
        e=self.report["exact"]
        self.assertEqual(e["faithful_permutation_image_order"],168)
        self.assertEqual(e["permutation_evenness_checks"],168)
        self.assertTrue(e["faithful_embedding_into_SO7"])

    def test_so3_embedding_obstructed(self):
        self.assertFalse(self.report["exact"]["faithful_embedding_into_SO3_possible"])

    def test_geometric_lift_is_not_overclaimed(self):
        e=self.report["epistemic"]
        self.assertEqual(e["Jitterbug_to_SO7_geometric_lift"],"OPEN")
        self.assertEqual(e["physical_spin_or_actuator_interpretation"],"OPEN")

if __name__=="__main__":
    unittest.main()
