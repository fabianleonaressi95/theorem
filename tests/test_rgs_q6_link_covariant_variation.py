import unittest
from audits import rgs_q6_link_cartan_feec as q
from audits.rgs_q6_link_covariant_variation import (
    covariant_edge_difference,face_covariant_defect,
    face_holonomy_left_log_derivative,audit)

class Q6LinkCovariantVariationTests(unittest.TestCase):
    def test_q6_incidence_counts(self):
        self.assertEqual(len(q.q6_edges()),192)
        self.assertEqual(len(q.q6_faces()),240)

    def test_face_curvature_obstructs_covariant_closure(self):
        section={v:((0.001*(v+1),0j),(0j,-0.001*(v+1))) for v in range(64)}
        defect=[face_covariant_defect(f,section) for f in q.q6_faces()]
        self.assertGreater(max(q.err(x,((0j,0j),(0j,0j))) for x in defect),1e-10)

    def test_exact_link_insertion_derivative_both_orientations(self):
        face=q.q6_faces()[17]
        basis=q.lorentz_sl2_basis()
        for n in range(4):
            u,v=face[n],face[(n+1)%4]
            key=q.edge_key(u,v)[:2]
            X=basis[n+1]
            Y=face_holonomy_left_log_derivative(face,key,X)
            h=2e-7
            plus=q.perturb_link_values(q.LINKS,key,X,h)
            minus=q.perturb_link_values(q.LINKS,key,X,-h)
            dH=q.mscale(1/(2*h),q.msub(q.face_holonomy(face,plus),
                                       q.face_holonomy(face,minus)))
            numerical=q.mm(dH,q.inv(q.face_holonomy(face)))
            self.assertLess(q.err(Y,numerical),2e-7)

    def test_gauge_covariance_of_differential_and_curvature(self):
        result=audit()
        self.assertLess(result["gauge_covariance_max_error"],2e-8)
        self.assertTrue(result["link_covariant_vertex_to_edge_differential"])

    def test_audit_does_not_overclaim_cartan_equations(self):
        result=audit()
        self.assertTrue(result["plaquette_curvature_obstruction_nonzero"])
        self.assertFalse(result["full_action_link_euler_lagrange_derived"])

if __name__=="__main__":
    unittest.main(verbosity=2)
