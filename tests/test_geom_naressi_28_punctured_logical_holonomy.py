import unittest
from scripts.audit_geom_naressi_28_punctured_logical_holonomy import audit


class TestGeomNaressi28PuncturedLogicalHolonomy(unittest.TestCase):
    def test_one_face_orbit_has_no_nonzero_s3_invariant_class(self):
        result = audit()["one_S3_orbit_puncture"]
        self.assertEqual(result["dim_H1_F2"], 2)
        self.assertEqual(result["S3_invariant_nonzero_classes"], 0)

    def test_full_s3_symmetric_puncture_has_one_invariant_class(self):
        result = audit()["full_S3_symmetric_puncture"]
        self.assertEqual(result["dim_H1_F2"], 5)
        self.assertEqual(result["S3_invariant_H1_cohomology_classes"], 2)
        self.assertEqual(result["S3_invariant_nonzero_classes"], 1)

    def test_explicit_invariant_class_detects_a_puncture_boundary(self):
        result = audit()["full_S3_symmetric_puncture"]
        witness = result["wilson_minus_one_witness_face"]
        self.assertEqual(witness["wilson_exponent"], 1)
        self.assertEqual(len(result["nonzero_invariant_cocycle_representative_edges"]), 4)

    def test_identical_logical_fibres_give_central_minus_identity(self):
        self.assertEqual(audit()["logical_two_copy_holonomy"],
                         "diag(-1,-1) = -I2")

    def test_scope_and_full_fano_limit_are_explicit(self):
        result = audit()
        self.assertTrue(any("full GL(3,2)" in item
                            for item in result["epistemic_status"]["PROVED"]))
        self.assertIn("global phase", result["interpretation"])


if __name__ == "__main__":
    unittest.main()
