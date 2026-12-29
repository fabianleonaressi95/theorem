import unittest
import numpy as np
from scripts.audits.binocular_spherical_disparity_audit import (
    binocular_map, vieth_muller_circle, panum_weight
)


class BinocularSphericalDisparityTests(unittest.TestCase):
    def test_direction_vectors_are_unit(self):
        p=np.array([[0.1,0.2,0.8],[-0.2,0.1,1.3]])
        m=binocular_map(p)
        self.assertTrue(np.allclose(np.linalg.norm(m["left_directions"],axis=1),1.0))
        self.assertTrue(np.allclose(np.linalg.norm(m["right_directions"],axis=1),1.0))

    def test_vieth_muller_arc_has_zero_disparity(self):
        p=vieth_muller_circle(n=501)
        d=binocular_map(p)["disparity"]
        self.assertLess(float(np.max(np.abs(d))),1e-10)

    def test_off_horopter_points_have_nonzero_disparity(self):
        p=np.array([[0.0,0.0,0.5],[0.12,0.0,0.8],[-0.1,0.0,1.4]])
        d=binocular_map(p)["disparity"]
        self.assertTrue(np.any(np.linalg.norm(d,axis=1)>1e-5))

    def test_panum_weight_is_bounded_and_peaks_at_zero(self):
        d=np.array([[0.,0.],[0.01,0.],[0.,0.02]])
        w=panum_weight(d)
        self.assertTrue(np.all((w>=0)&(w<=1)))
        self.assertEqual(float(w[0]),1.0)
        self.assertTrue(np.all(w[1:]<1.0))


if __name__=="__main__": unittest.main()
