import unittest
from audits import rgs_q6_cubical_cartan_3cochain as c
from audits import rgs_q6_cubical_cartan_adjoint as a

def antisym(seed):
    return tuple(tuple(0.013 * (seed + 1) * (i-j) * (1+i+2*j)
                       if i != j else 0.0 for j in range(4))
                 for i in range(4))

class Q6CubicalCartanAdjointTests(unittest.TestCase):
    def test_unweighted_adjoint_identity(self):
        B = {f: antisym(n+1) for n,f in enumerate(c.q6_face_indices())}
        C = {cell: antisym(n+3) for n,cell in enumerate(c.q6_three_cells())}
        self.assertLess(abs(a.adjoint_identity_residual(B,C)), 2e-8)

    def test_weighted_adjoint_identity(self):
        B = {f: antisym(n+2) for n,f in enumerate(c.q6_face_indices())}
        C = {cell: antisym(n+5) for n,cell in enumerate(c.q6_three_cells())}
        fw = {f: 0.7+0.01*(n%9) for n,f in enumerate(c.q6_face_indices())}
        cw = {cell: 1.1+0.02*(n%7) for n,cell in enumerate(c.q6_three_cells())}
        self.assertLess(abs(a.adjoint_identity_residual(
            B,C,cell_weights=cw,face_weights=fw)), 3e-8)

    def test_adjoint_preserves_bivector_antisymmetry(self):
        C = {cell: antisym(n+1) for n,cell in enumerate(c.q6_three_cells())}
        out = a.covariant_coboundary_adjoint_3_to_2(C)
        self.assertEqual(len(out), 240)
        for B in out.values():
            for i in range(4):
                self.assertAlmostEqual(B[i][i], 0.0, places=10)
                for j in range(4):
                    self.assertAlmostEqual(B[i][j], -B[j][i], places=9)

    def test_rejects_nonpositive_weights(self):
        cell = c.q6_three_cells()[0]
        with self.assertRaises(ValueError):
            a.covariant_coboundary_adjoint_3_to_2(
                {cell: antisym(1)}, cell_weights={cell: 0.0})

if __name__ == "__main__":
    unittest.main(verbosity=2)
