import unittest

from scripts.audit_vesica_jitterbug_mobility_obstruction import audit, audit_sample


class HeurekaMobilityObstructionTests(unittest.TestCase):
    def test_quotient_has_exactly_one_internal_null_direction_at_all_samples(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        for sample in result["samples"]:
            self.assertEqual(sample["full_nullity"], 7)
            self.assertEqual(sample["global_SE3_rank"], 6)
            self.assertEqual(sample["internal_nullity_after_SE3_quotient"], 1)
            self.assertTrue(sample["one_internal_dof"])

    def test_branch_tangent_spans_the_quotient_kernel(self):
        for t in (0.25, 0.5, 0.75):
            sample = audit_sample(t)
            self.assertGreater(sample["branch_tangent_alignment_with_unique_internal_kernel"], 1.0 - 1e-8)
            self.assertLess(sample["branch_tangent_constraint_residual"], 2e-7)

    def test_second_independent_direction_is_not_admissible(self):
        sample = audit_sample(0.5)
        self.assertGreater(sample["nearest_nonzero_quotient_singular_value"], 1e-3)
        self.assertGreater(sample["second_independent_direction_constraint_residual"], 1e-3)


if __name__ == "__main__":
    unittest.main()
