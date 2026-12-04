import unittest
import numpy as np
from audits.jitterbug_triangular_panel_flux import build_actual_panel_flux_run, decompose_flux_emf, rotating_three_phase_field, triangle_area_vector

class TestJitterbugTriangularPanelFlux(unittest.TestCase):
    def test_triangle_area_vector_orientation_and_area(self):
        tri = np.array([[0.,0.,0.],[2.,0.,0.],[0.,3.,0.]])
        np.testing.assert_allclose(triangle_area_vector(tri), [0.,0.,3.])
        np.testing.assert_allclose(triangle_area_vector(tri[::-1]), [0.,0.,-3.])

    def test_balanced_field_magnitude_and_reversed_sequence(self):
        t = np.linspace(0.,0.2,101)
        b = rotating_three_phase_field(t,0.2,2*np.pi*50)
        br = rotating_three_phase_field(t,0.2,2*np.pi*50,phase_sequence=-1)
        np.testing.assert_allclose(np.linalg.norm(b,axis=1),0.3,atol=1e-14)
        np.testing.assert_allclose(br[:,0],b[:,0],atol=1e-14)
        np.testing.assert_allclose(br[:,1],-b[:,1],atol=1e-14)
        np.testing.assert_allclose(b[:,2],0.0,atol=1e-14)

    def test_discrete_emf_decomposition_is_exact(self):
        t=np.array([0.,0.1,0.25])
        A=np.array([[[1.,0.,0.],[0.,2.,0.]],[[0.8,0.2,0.],[0.,1.8,0.]],[[0.5,0.4,0.],[0.,1.5,0.]]])
        B=rotating_three_phase_field(t,0.1,2*np.pi*3)
        flux,em,eb,et=decompose_flux_emf(A,B,t,turns=5)
        np.testing.assert_allclose(et,em+eb,atol=1e-13)
        np.testing.assert_allclose(et,-np.diff(flux,axis=0)/np.diff(t)[:,None])

    def test_actual_gray_jitterbug_geometry_drives_eight_flux_channels(self):
        result=build_actual_panel_flux_run(edge_length_m=0.1,speed_m_s=0.02,turns=10,phase_peak_tesla=0.05,electrical_frequency_hz=3.0,ds=0.16)
        self.assertEqual(result["counts"]["panels"],8)
        self.assertEqual(result["counts"]["vertices"],12)
        self.assertGreater(result["counts"]["frames"],2)
        self.assertLess(result["max_panel_edge_length_residual_m"],1e-10)
        # Along the sampled Gray path the eight rigid triangular panels translate
        # without changing their oriented area vectors (uniform-field motion emf = 0).
        self.assertLess(result["max_panel_area_vector_change_m2"],1e-12)
        self.assertLess(result["max_panel_normal_change"],1e-12)
        self.assertLess(result["max_abs_emf_from_panel_motion_V"],1e-10)
        self.assertGreater(result["max_abs_flux_linkage_Wb_turn"],0.0)
        self.assertGreater(result["max_abs_emf_total_V"],0.0)
        self.assertLess(result["max_emf_decomposition_residual_V"],1e-10)
        self.assertEqual(np.asarray(result["area_vectors_m2"]).shape,(result["counts"]["frames"],8,3))

if __name__ == "__main__":
    unittest.main()
