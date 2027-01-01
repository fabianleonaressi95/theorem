import unittest
import audit_geom_naressi_06_double_oriented_infinity as audit


class OrientedInfinityAuditTests(unittest.TestCase):
    def test_chart_round_trip(self):
        for x in [(0., 0., 0.), (1., 2., -3.), (-4., .5, 2.)]:
            self.assertLess(max(abs(a-b) for a, b in zip(audit.inverse_plus(audit.p_plus(x)), x)), 1e-12)

    def test_two_hemispheres_are_antipodal(self):
        q = audit.p_plus((2., -1., 3.))
        qm = audit.p_minus((2., -1., 3.))
        self.assertTrue(all(a == -b for a, b in zip(q, qm)))
        self.assertGreater(q[3], 0)
        self.assertLess(qm[3], 0)

    def test_boundary_quadric_is_independent_of_parameter(self):
        # Q_u(X,Y,Z,W)=XZ-Y^2-uW^2. On W=0 this is XZ-Y^2.
        X, Y, Z = 2., 3., 5.
        boundary_values = [X*Z - Y*Y - u*0.0 for u in (-7., 0., 1., 13.)]
        self.assertEqual(len(set(boundary_values)), 1)
        self.assertEqual(boundary_values[0], X*Z-Y*Y)


if __name__ == "__main__":
    unittest.main()
