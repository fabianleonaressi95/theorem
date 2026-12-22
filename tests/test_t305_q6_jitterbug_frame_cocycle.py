import unittest
from scripts.audit_t305_q6_jitterbug_frame_cocycle import (
    audit, gl32, conjugacy_classes
)

class T305NoGlobalSO3RepresentationTests(unittest.TestCase):
    def test_group_order(self):
        self.assertEqual(len(gl32()),168)

    def test_conjugacy_classes(self):
        self.assertEqual(sorted(len(c) for c in conjugacy_classes(gl32())),
                         [1,21,24,24,42,56])

    def test_nonabelian_simplicity_certificate(self):
        result=audit()
        self.assertTrue(result["exact"]["GL3_2_is_nonabelian_simple"])
        self.assertEqual(
            result["exact"]["normal_subgroup_orders_possible_from_class_unions_and_Lagrange"],
            [1,168]
        )

    def test_no_faithful_so3_embedding(self):
        result=audit()
        self.assertFalse(result["exact"]["faithful_embedding_GL3_2_into_SO3_exists"])
        self.assertEqual(result["exact"]["finite_SO3_exceptional_rotation_group_orders"],
                         [12,24,60])

    def test_continuous_realization_remains_open(self):
        result=audit()
        self.assertEqual(result["model_boundary"]["continuous_Jitterbug_realization"],
                         "OPEN")

if __name__=="__main__":
    unittest.main()
