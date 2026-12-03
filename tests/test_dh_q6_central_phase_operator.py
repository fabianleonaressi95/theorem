import unittest
import numpy as np
from audits.dh_q6_central_phase_operator import KAPPA5,audit,class_average_operators,cayley_lift,direction_compression,four_cycles

class DHQ6CentralPhaseOperatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c,cls.sums,cls.us=cayley_lift()
    def test_four_cycle_class_size(self):
        self.assertEqual(len(four_cycles()),90)
    def test_class_average_is_symmetric_and_chain_compatible(self):
        d0,d1=self.c["D0"],self.c["D1"]
        self.assertTrue(all(np.array_equal(s,s.T) for s in self.sums))
        self.assertTrue(np.array_equal(d1@d0,np.zeros((240,64),dtype=np.int64)))
        a0,a1,a2=(s.astype(float)/90 for s in self.sums)
        self.assertTrue(np.allclose(d0@a0,a1@d0,atol=1e-13))
        self.assertTrue(np.allclose(d1@a1,a2@d1,atol=1e-13))
    def test_six_direction_compression(self):
        expected=np.eye(6)/5+2*np.ones((6,6))/15
        self.assertTrue(np.allclose(direction_compression(self.sums[1]),expected,atol=1e-14))
        self.assertTrue(np.allclose(np.linalg.eigvalsh(expected),[0.2]*5+[1.0]))
    def test_cayley_lifts_are_unitary_and_chain_maps(self):
        d0,d1=self.c["D0"],self.c["D1"]
        u0,u1,u2=self.us
        for u in self.us: self.assertTrue(np.allclose(u.conj().T@u,np.eye(u.shape[0]),atol=1e-11))
        self.assertTrue(np.allclose(d0@u0,u1@d0,atol=1e-10))
        self.assertTrue(np.allclose(d1@u1,u2@d1,atol=1e-10))
    def test_dh_phase_is_constant_zero_cochain_eigenphase(self):
        u0=self.us[0]; constant=np.ones(64,dtype=complex)/8
        w=(1+1j*KAPPA5)/(1-1j*KAPPA5)
        self.assertTrue(np.allclose(u0@constant,w*constant,atol=1e-12))
    def test_naive_kappa_sphere_substitution_is_not_alpha_derivation(self):
        result=audit()
        self.assertGreater(result["sphere_inverse_alpha_sqrt2"],130)
        self.assertLess(result["sphere_inverse_alpha_kappa"],30)
        self.assertIn("OPEN",result["de_aquino_common_coupling_map"])

if __name__=="__main__": unittest.main()
