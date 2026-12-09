import unittest
import numpy as np
from audits.aquarius_q6_em_bridge import (
    V,E,F,D0,D1,B1,B2,coboundary0,cubical_whitney_wedge,
    face_curl_of_edge_cochain,su2_matrix,qmul,audit
)

class AquariusQ6ElectromagneticBridgeTests(unittest.TestCase):
    def test_q6_incidence_and_boundary_squared(self):
        self.assertEqual((len(V),len(E),len(F)),(64,192,240))
        self.assertTrue(np.array_equal(D1@D0,np.zeros((240,64),dtype=np.int64)))

    def test_a6_exact_gradient_has_zero_face_circulation(self):
        rng=np.random.default_rng(11)
        phi=rng.normal(size=64)
        self.assertLess(np.max(np.abs(face_curl_of_edge_cochain(3.0*coboundary0(phi)))),1e-12)

    def test_a7_whitney_wedge_reproduces_affine_jacobian(self):
        result=audit()
        self.assertLess(result["A7_whitney_wedge_affine_jacobian_max_error"],1e-12)

    def test_a8_face_generated_currents_obey_kirchhoff(self):
        rng=np.random.default_rng(12)
        flux=rng.normal(size=240)
        self.assertLess(np.max(np.abs(B1@(B2@flux))),1e-12)

    def test_quaternion_representation_is_su2_homomorphism(self):
        q=(0.5,0.5,0.5,0.5); r=(0.5,-0.5,0.5,-0.5)
        U=su2_matrix(q); W=su2_matrix(r)
        self.assertLess(np.linalg.norm(su2_matrix(qmul(q,r))-U@W),1e-12)
        self.assertLess(np.linalg.norm(U.conj().T@U-np.eye(2)),1e-12)
        self.assertLess(abs(np.linalg.det(U)-1),1e-12)

    def test_audit_labels_scope_correctly(self):
        self.assertIn("no continuum limit",audit()["scope"])

if __name__=="__main__":
    unittest.main()
