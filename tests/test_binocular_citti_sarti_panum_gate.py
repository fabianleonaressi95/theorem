import unittest
import numpy as np
from scripts.audits.binocular_citti_sarti_panum_gate import panum_gate, binocular_association_kernel, rotate_covariance

class BinocularCittiSartiGateTests(unittest.TestCase):
    def setUp(self): self.cov=np.diag([0.012**2,0.008**2])
    def test_gate_is_one_at_zero_and_bounded(self):
        self.assertAlmostEqual(float(panum_gate([0.,0.],self.cov)),1.0)
        v=panum_gate(np.array([[0.,0.],[0.01,0.],[0.02,0.01]]),self.cov)
        self.assertTrue(np.all((v>=0)&(v<=1)))
    def test_gate_is_even_under_eye_swap(self):
        d=np.array([0.014,-0.006]); self.assertAlmostEqual(float(panum_gate(d,self.cov)),float(panum_gate(-d,self.cov)),places=14)
    def test_covariance_rotation_equivariance(self):
        d=np.array([0.014,-0.006]); a=0.61; r=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
        self.assertAlmostEqual(float(panum_gate(d,self.cov)),float(panum_gate(r@d,rotate_covariance(self.cov,a))),places=13)
    def test_pair_kernel_symmetric_under_endpoint_exchange(self):
        d0=np.array([0.002,0.001]); d1=np.array([0.013,-0.004])
        a=binocular_association_kernel(0.7,0.8,d0,d1,self.cov); b=binocular_association_kernel(0.8,0.7,d1,d0,self.cov)
        self.assertAlmostEqual(float(a),float(b),places=14)
    def test_rejects_non_positive_covariance(self):
        with self.assertRaises(ValueError): panum_gate([0.,0.],np.diag([1.,0.]))

if __name__=="__main__": unittest.main()