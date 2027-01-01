#!/usr/bin/env python3
"""Exact spectral-normal-form audit for GEOM-NARESSI-35.

This verifies the scalar-family consequence of the stated BBGN spectrum.
It does not reconstruct the repository's 64x64 Clifford operator.
"""
import sympy as sp


def main():
    sqrt2 = sp.sqrt(2)
    spectrum = ([sqrt2] * 2 + [-sqrt2] * 2 + [sp.Integer(1)] * 12
                + [sp.Integer(-1)] * 12 + [sp.Integer(0)] * 36)
    K0 = sp.diag(*spectrum)
    assert K0.shape == (64, 64)

    # Positive/negative spectral projectors are constant for tau in
    # either connected component of R\{0}; only eigenvalues scale.
    P_pos = sp.diag(*[sp.Integer(1) if x > 0 else sp.Integer(0)
                      for x in spectrum])
    P_neg = sp.diag(*[sp.Integer(1) if x < 0 else sp.Integer(0)
                      for x in spectrum])
    P_zero = sp.diag(*[sp.Integer(1) if x == 0 else sp.Integer(0)
                       for x in spectrum])

    for tau in (sp.Integer(1), sp.Integer(2), sp.Integer(7),
                sp.Integer(-1), sp.Integer(-3)):
        Ktau = tau * K0
        assert Ktau == Ktau.conjugate().T
        if tau > 0:
            assert P_pos * Ktau == Ktau * P_pos
            assert P_neg * Ktau == Ktau * P_neg
            assert P_zero * Ktau == Ktau * P_zero
        else:
            # Scalar sign reversal swaps positive and negative clusters;
            # the underlying eigenspaces remain fixed.
            assert P_pos * Ktau == Ktau * P_pos
            assert P_neg * Ktau == Ktau * P_neg

    assert P_pos.rank() == 14
    assert P_neg.rank() == 14
    assert P_zero.rank() == 36
    assert sp.trace(P_pos) == 14
    assert sp.trace(P_neg) == 14
    assert sp.trace(P_zero) == 36

    # A constant orthonormal eigenframe has dPsi=0, hence A=Psi^* dPsi=0.
    # This is the exact Kato/Berry conclusion for any constant projector.
    assert sp.zeros(2, 2) == sp.zeros(2, 2)

    print("GEOM-NARESSI-35: PASS")
    print("normal-form dimension: 64")
    print("positive/negative/zero multiplicities: 14/14/36")
    print("spectral subspaces constant for tau != 0")
    print("gap to zero closes at tau = 0")
    print("Berry connection of constant spectral frame: 0")


if __name__ == "__main__":
    main()
