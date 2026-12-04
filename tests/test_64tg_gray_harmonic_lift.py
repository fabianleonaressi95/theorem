import unittest
from audits.audit_64tg_gray_harmonic_lift import audit

class Full64TGHarmonicLiftTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit(ds=0.04)

    def test_complete_vertex_and_cell_coverage(self):
        c = self.report["counts"]
        self.assertEqual(c["vertices_mapped"], 63)
        self.assertEqual(c["driven_cuboctahedron_vertices"], 12)
        self.assertEqual(c["harmonically_extended_vertices"], 51)
        self.assertEqual(c["fcc_edges_used_for_extension"], 240)
        self.assertEqual(c["stored_tetrahedra_checked"], 64)
        self.assertEqual(c["octahedra_checked"], 14)
        self.assertEqual(c["square_pyramids_checked"], 24)
        self.assertEqual(c["total_orientation_test_simplices"], 168)

    def test_anchor_congruence_and_harmonic_residual(self):
        self.assertLess(self.report["boundary_match_max_error"], 1e-10)
        self.assertLess(self.report["initial_identity_error"], 1e-14)
        self.assertLess(self.report["max_graph_harmonic_residual"], 1e-8)
        self.assertGreater(self.report["counts"]["jitterbug_path_frames"], 2)

    def test_cell_orientation_diagnostic_is_explicit(self):
        self.assertIn(self.report["status"], {
            "ORIENTATION_PRESERVED_ON_SAMPLED_PATH",
            "CELL_DEGENERATION_OR_FOLD_DETECTED",
        })
        self.assertTrue(
            self.report["first_degenerate_or_flipped_frame"] is None
            or self.report["first_degenerate_or_flipped_frame"] >= 0
        )

if __name__ == "__main__":
    unittest.main()
