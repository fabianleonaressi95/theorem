import unittest
from scripts.audit_geom_naressi_28_punctured_logical_holonomy import audit


class TestGeomNaressi28PuncturedLogicalHolonomy(unittest.TestCase):
    def test_paired_single_puncture_creates_logical_minus_identity(self):
        result = audit()
        puncture = result["same_puncture_in_both_copies"]
        self.assertEqual(puncture["dim_H1_F2"], 1)
        self.assertEqual(puncture["puncture_wilson_exponent"], 1)
        self.assertTrue(puncture["cohomology_class_invariant_under_stabilizer"])
        self.assertEqual(result["logical_holonomy_for_paired_single_puncture"],
                         "-I2")

    def test_puncture_stabilizer_is_axis_swap_s2(self):
        puncture = audit()["same_puncture_in_both_copies"]
        self.assertEqual(puncture["stabilizer"], "S2 swapping x1 and x2")

    def test_full_s3_orbit_has_no_nonzero_invariant_class(self):
        result = audit()["full_S3_orbit"]
        self.assertEqual(result["dim_H1_F2"], 2)
        self.assertEqual(result["S3_invariant_nonzero_classes"], 0)

    def test_scope_does_not_claim_full_fano_covariance(self):
        result = audit()
        self.assertTrue(any("full GL(3,2)" in item
                            for item in result["epistemic_status"]["OPEN"]))


if __name__ == "__main__":
    unittest.main()
