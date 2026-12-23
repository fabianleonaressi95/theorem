import unittest
from scripts.audits.audit_fano_desargues_degeneracy import audit

class FanoDesarguesBoundaryTests(unittest.TestCase):
    def test_strict_pappus_and_desargues_inputs_are_absent(self):
        result = audit()
        self.assertEqual(result["points"], 7)
        self.assertEqual(result["lines"], 7)
        self.assertEqual(result["ordered_distinct_line_pairs"], 42)
        self.assertEqual(result["union_size_for_distinct_lines"], 5)
        self.assertEqual(result["six_distinct_point_pappus_inputs"], 0)
        self.assertEqual(result["center_ray_endpoint_assignments"], 336)
        self.assertEqual(result["assignments_with_both_triangles_nondegenerate"], 0)
        self.assertEqual(result["strict_seven_distinct_point_desargues_inputs"], 0)

if __name__ == "__main__":
    unittest.main()
