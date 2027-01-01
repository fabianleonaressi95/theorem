import unittest
from scripts.audit_q6_binary_octahedral_q6_extension import audit

class TestQ6BinaryOctahedralExtension(unittest.TestCase):
    def test_exact_extension(self):
        result=audit()
        self.assertEqual(result["status"],"PASS")
        group=result["binary_octahedral_group"]
        self.assertEqual(group["order"],48)
        self.assertEqual(group["Q8_normal_subgroup_order"],8)
        self.assertEqual(group["center_order"],2)
        self.assertEqual(group["adjoint_image_order"],24)
        self.assertEqual(group["induced_action_on_four_body_diagonals_order"],24)
        self.assertEqual(result["2O_vertex_gauge_extension"]["corrected_cubical_Bianchi_checks"],7680)

if __name__=="__main__":
    unittest.main()
