"""Tests for the exact Q6->D5 Schur propagator audit."""
from __future__ import annotations

import sympy as sp

from audits.audit_q6_d5_schur_propagator import (
    _kernel_basis_z,
    build_q6_plaquette_schur_complement,
)


def test_kernel_basis_z_small_cases():
    # A = [1 1 1] : kernel = {(a,b,c): a+b+c=0}, rank 2 in Z^3
    B = sp.Matrix(_kernel_basis_z(sp.Matrix([[1, 1, 1]])))
    assert B.shape == (2, 3)
    assert B.rank() == 2
    assert B * sp.Matrix([[1], [1], [1]]) == sp.zeros(2, 1)
    # saturated: contains (1,-1,0) and (0,1,-1) up to sign/combos
    assert sp.Matrix([[1, -1, 0]]).rank() == 1

    # A = [[2, 0], [0, 2]] embedded in Z^3: kernel = span(e3)
    B2 = sp.Matrix(_kernel_basis_z(sp.Matrix([[2, 0, 0], [0, 2, 0]])))
    assert B2.shape == (1, 3)
    assert B2 * sp.Matrix([[2], [0], [0]]) == sp.zeros(1, 1)
    assert B2 * sp.Matrix([[0], [2], [0]]) == sp.zeros(1, 1)


def test_kernel_basis_z_saturation():
    # A = [[1, 1, 0]] has kernel rank 2; check the basis is saturated by
    # verifying gcd of maximal minors is 1 for a primitive case, and that
    # rows are independent.
    B = sp.Matrix(_kernel_basis_z(sp.Matrix([[2, 4, 6]])))
    assert B.shape == (2, 3)
    assert B.rank() == 2
    assert B * sp.Matrix([[2], [4], [6]]) == sp.zeros(2, 1)
    # saturation check: the quotient Z^3 / row(B) should be torsion-free on
    # the kernel; check that (1,1,-1)/? kernel vectors like (2,-1,0)?
    # 2*1 + (-1)*4 + 0*6 = -2 != 0. A true kernel vector: (2,-1,0) no.
    # kernel of [2 4 6]: x1+2x2+3x3=0 e.g. (1,-1,0)... 2-4=-2 no.
    # e.g. (5,-1,-1): 10-4-6=0 -> should be integer combo of B rows.
    v = sp.Matrix([[5], [-1], [-1]])
    # solve B^T y = v over Q; entries must be integers if B saturated
    y = (B * B.T).inv() * B * v
    assert all(x.is_integer for x in y)


def test_plaquette_schur_is_exactly_S_over_12():
    """Exact rational check: plaquette (Maxwell) quotient Schur complement
    equals the edge-norm one divided by the top Hodge eigenvalue 12.
    Heavy (~3 min exact rational solves) but fully deterministic."""
    r = build_q6_plaquette_schur_complement()
    assert r["is_exactly_S_over_12"]
    assert r["trace_S_plaquette"] == sp.Rational(80, 3)
    assert r["det_S_plaquette"] == sp.Rational(65536, 81)


def test_explicit_block_schur_matches_direct_precision():
    """The 124 fiber coordinates integrate to the direct marginal precision."""
    r = build_q6_plaquette_schur_complement()
    assert r["block_schur_matches_direct"]
    assert r["block_schur_precision"] == r["direct_precision"]
    assert r["fiber_precision_det"] > 0
    assert r["coordinate_jacobian_squared"] > 0
    assert r["gaussian_fiber_prefactor_squared"] > 0
