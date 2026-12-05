import unittest

from scripts.audit_vesica_jitterbug_mobility_obstruction import (
    audit,
    audit_mt_sample,
    audit_sample,
)


class HeurekaMobilityObstructionTests(unittest.TestCase):
    def test_quotient_has_exactly_one_internal_null_direction_on_both_branches(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        for branch in ("M_O_samples", "M_T_samples"):
            self.assertEqual(len(result[branch]), 5)
            for sample in result[branch]:
                self.assertEqual(sample["full_nullity"], 7)
                self.assertEqual(sample["global_SE3_rank"], 6)
                self.assertEqual(sample["internal_nullity_after_SE3_quotient"], 1)
                self.assertTrue(sample["one_internal_dof"])
        self.assertEqual(len(result["M_T_endpoint_approach_samples"]), 3)
        for sample in result["M_T_endpoint_approach_samples"]:
                self.assertEqual(sample["full_nullity"], 7)
                self.assertEqual(sample["global_SE3_rank"], 6)
                self.assertEqual(sample["internal_nullity_after_SE3_quotient"], 1)
                self.assertTrue(sample["one_internal_dof"])

    def test_MT_endpoint_gap_closes_toward_excluded_singular_limit(self):
        samples = audit()["M_T_endpoint_approach_samples"]
        gaps = [x["nearest_nonzero_quotient_singular_value"] for x in samples]
        self.assertGreater(gaps[0], gaps[1])
        self.assertGreater(gaps[1], gaps[2])
        self.assertGreater(gaps[2], 1e-7)
        self.assertTrue(all(x["one_internal_dof"] for x in samples))

    def test_MO_branch_tangent_spans_the_quotient_kernel(self):
        for t in (0.25, 0.5, 0.75):
            sample = audit_sample(t)
            self.assertGreater(sample["branch_tangent_alignment_with_unique_internal_kernel"], 1.0 - 1e-8)
            self.assertLess(sample["branch_tangent_constraint_residual"], 2e-7)

    def test_MT_branch_tangent_spans_the_quotient_kernel(self):
        for lam in (0.1, 1.0 / 3.0, 0.49):
            sample = audit_mt_sample(lam)
            self.assertGreater(sample["branch_tangent_alignment_with_unique_internal_kernel"], 1.0 - 1e-8)
            self.assertLess(sample["branch_tangent_constraint_residual"], 2e-7)

    def test_second_independent_direction_is_not_admissible_on_either_branch(self):
        for sample in (audit_sample(0.5), audit_mt_sample(1.0 / 3.0)):
            self.assertGreater(sample["nearest_nonzero_quotient_singular_value"], 1e-3)
            self.assertGreater(sample["second_independent_direction_constraint_residual"], 1e-3)


if __name__ == "__main__":
    unittest.main()
