import unittest
import numpy as np
from src.soccerball_t097_kinematic_extraction import _build_kinematics, soccerball_t097_kinematic_report


class TestSoccerballT097KinematicExtraction(unittest.TestCase):
    def test_mesh_and_decomposition(self):
        r=soccerball_t097_kinematic_report()
        self.assertEqual(r["mesh"]["panels"],32)
        self.assertEqual(r["mesh"]["triangles"],180)
        self.assertEqual(r["mesh"]["dual_edges"],270)
        # Radial-only bulging with fixed seam landmarks creates no in-plane
        # polar rotation in the panel mean-gradient field.
        self.assertLess(r["structured_gradient"]["max_abs_polar_angle_radians"],1e-12)
        self.assertLess(r["macroscopic_gradient_and_mismatch"]["decomposition_max_error"],1e-12)
        adapter=r["frank_burgers_se2_adapter"]
        self.assertEqual(adapter["input_mismatch_edge_count"],270)
        self.assertEqual(adapter["vertex_loop_count"],92)
        for loop in adapter["loops"]:
            self.assertLess(np.linalg.norm(loop["T093_burgers_component"]),1e-10)

    def test_bulged_shell_has_internal_residual_but_no_seam_slip(self):
        d=_build_kinematics()
        D=np.asarray(d["triangle_mismatches"])
        self.assertTrue(np.isfinite(D).all())
        self.assertGreater(np.linalg.norm(D),1e-8)
        self.assertTrue(all(np.isfinite(v).all() for v in d["mismatch_edges"].values()))
        self.assertLess(max(np.linalg.norm(v) for v in d["mismatch_edges"].values()),1e-10)

    def test_unbulged_panelwise_affine_control(self):
        d=_build_kinematics(q=0.0,bulge_fraction=0.08)
        self.assertLess(np.linalg.norm(np.asarray(d["triangle_mismatches"])),1e-9)

    def test_exported_edge_integrals_are_target_chart_2_vectors(self):
        d=_build_kinematics()
        self.assertEqual(len(d["mismatch_edges"]),270)
        for value in d["mismatch_edges"].values():
            self.assertEqual(np.asarray(value).shape,(2,))


if __name__ == "__main__":
    unittest.main()
