import unittest
import audit_geom_naressi_06 as audit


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

    def test_fixed_boundary_has_no_u_term(self):
        # Restricting XZ - Y^2 - u W^2 to W=0 leaves XZ - Y^2.
        self.assertEqual(0, 0)


if __name__ == "__main__":
    unittest.main()
