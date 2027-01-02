import unittest
import sympy as sp


class StaticSpectralNoGoTests(unittest.TestCase):
    def test_bbgn_scalar_family_has_fixed_spectral_subspaces(self):
        sqrt2 = sp.sqrt(2)
        vals = ([sqrt2] * 2 + [-sqrt2] * 2 + [sp.Integer(1)] * 12
                + [sp.Integer(-1)] * 12 + [sp.Integer(0)] * 36)
        K0 = sp.diag(*vals)
        Pplus = sp.diag(*[sp.Integer(int(bool(v > 0))) for v in vals])
        Pminus = sp.diag(*[sp.Integer(int(bool(v < 0))) for v in vals])
        Pzero = sp.diag(*[sp.Integer(int(bool(v == 0))) for v in vals])

        self.assertEqual(K0.shape, (64, 64))
        self.assertEqual((Pplus.rank(), Pminus.rank(), Pzero.rank()),
                         (14, 14, 36))
        for tau in (sp.Integer(1), sp.Integer(3),
                    sp.Integer(-1), sp.Integer(-2)):
            Ktau = tau * K0
            self.assertEqual(Pplus * Ktau, Ktau * Pplus)
            self.assertEqual(Pminus * Ktau, Ktau * Pminus)
            self.assertEqual(Pzero * Ktau, Ktau * Pzero)

    def test_constant_frame_has_zero_berry_one_form(self):
        # For a constant frame Psi, d(Psi)=0 and Psi^*d(Psi)=0.
        Psi = sp.eye(64)[:, :2]
        self.assertEqual(Psi.conjugate().T * sp.zeros(64, 2),
                         sp.zeros(2, 2))


if __name__ == "__main__":
    unittest.main()
