import unittest
from audits.audit_64tg_radial_cone_lift import audit

class RadialCone64TGLiftTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report=audit(ds=0.04)
    def test_complete_64tg_vertex_and_cell_coverage(self):
        c=self.report["counts"]
        self.assertEqual(c["vertices_mapped"],63)
        self.assertEqual(c["driven_cuboctahedron_vertices"],12)
        self.assertEqual(c["radially_extended_vertices"],51)
        self.assertEqual(c["stored_tetrahedra_checked"],64)
        self.assertEqual(c["octahedra_checked"],14)
        self.assertEqual(c["square_pyramids_checked"],24)
        self.assertEqual(c["orientation_test_simplices"],168)
    def test_reference_identity_and_boundary_interpolation(self):
        self.assertLess(self.report["boundary_match_max_error"],1e-10)
        self.assertLess(self.report["initial_identity_error"],1e-10)
        self.assertLess(self.report["max_radial_boundary_lookup_residual"],1e-8)
    def test_orientation_status_is_reported_not_hidden(self):
        self.assertIn(self.report["status"],{"ORIENTATION_PRESERVED_ON_SAMPLED_PATH","CELL_DEGENERATION_OR_FOLD_DETECTED"})
        self.assertTrue(self.report["first_degenerate_or_flipped_frame"] is None or self.report["first_degenerate_or_flipped_frame"]>=0)

if __name__=="__main__": unittest.main()
