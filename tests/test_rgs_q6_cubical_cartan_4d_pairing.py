import unittest
from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cubical_cartan_3cochain as c
from audits import rgs_q6_cubical_cartan_4d_pairing as p

def antisym(seed):
    return tuple(tuple(0.013 * (seed + 1) * (i-j) * (1+i+j)
                       if i != j else 0.0 for j in range(4))
                 for i in range(4))

class Q6CubicalCartan4DPairingTests(unittest.TestCase):
    def test_four_cell_boundary_has_eight_faces(self):
        free, base = q.q6_four_cells()[0]
        self.assertEqual(len(p.four_cell_boundary_faces(free, base)), 8)

    def test_boundary_coefficients_are_oriented_integers(self):
        boundary = p.boundary_3_chain()
        self.assertTrue(boundary)
        self.assertTrue(all(value.is_integer() for value in boundary.values()))

    def test_pairing_uses_all_160_primal_three_cells(self):
        C = {cell: antisym(n+1) for n, cell in enumerate(c.q6_three_cells())}
        self.assertEqual(len(C), 160)
        self.assertNotEqual(p.pairing_3_1(C, {q.q6_edges()[0][:2]: q.lorentz_sl2_basis()[0]}), 0.0)

    def test_pairing_uses_all_160_primal_three_cells(self):
        C = {cell: antisym(n+1) for n, cell in enumerate(c.q6_three_cells())}
        self.assertEqual(len(C), 160)
        self.assertNotEqual(p.pairing_3_1(C, {q.q6_edges()[0][:2]: q.lorentz_sl2_basis()[0]}), 0.0)

    def test_pairing_is_linear_in_link_variation(self):
        C = {cell: antisym(n+1) for n, cell in enumerate(c.q6_three_cells())}
        edges = q.q6_edges()[:3]
        Xs = q.lorentz_sl2_basis()
        variations = {edge[:2]: q.madd(q.mscale(0.3, Xs[0]),
                                        q.mscale(-0.2, Xs[1]))
                      for edge in edges}
        lhs = p.pairing_3_1(C, variations)
        rhs = sum(p.pairing_3_1(C, {key: X}) for key, X in variations.items())
        self.assertAlmostEqual(lhs, rhs, places=10)

    def test_induced_edge_covector_reconstructs_pairing(self):
        C = {cell: antisym(n+2) for n, cell in enumerate(c.q6_three_cells())}
        covector = p.link_covector_from_3cochain(C)
        basis = q.lorentz_sl2_basis()
        coeffs = (0.11, -0.07, 0.05, 0.03, -0.02, 0.09)
        variations = {}
        expected = 0.0
        for edge in q.q6_edges():
            X = ((0j, 0j), (0j, 0j))
            for a, coeff in enumerate(coeffs):
                X = q.madd(X, q.mscale(coeff, basis[a]))
            variations[edge[:2]] = X
            expected += sum(covector[edge[:2]][a] * coeffs[a]
                            for a in range(6))
        self.assertAlmostEqual(p.pairing_3_1(C, variations), expected, places=8)

    def test_bivector_lie_pairing_is_gauge_invariant(self):
        B = antisym(4)
        X = q.lorentz_sl2_basis()[2]
        Omega = q.lorentz_generator_from_sl2(X)
        G = q.mm(q.boost(1, 0.03), q.rotation(2, 0.02))
        Bp = c.transport_bivector(G, B)
        Xp = q.mm(q.mm(G, X), q.inv(G))
        Omegap = q.lorentz_generator_from_sl2(Xp)
        self.assertAlmostEqual(p.invariant_bivector_lie_pairing(B, Omega),
                               p.invariant_bivector_lie_pairing(Bp, Omegap),
                               places=8)

if __name__ == "__main__":
    unittest.main(verbosity=2)
