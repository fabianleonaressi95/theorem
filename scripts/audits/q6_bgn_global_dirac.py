#!/usr/bin/env python3
"""Exact audit for the global algebraic BGN Dirac deformation.

Derives the torsion 3-form from the T386.9 affine edge coframe, constructs
the cubical cochain Dirac operator on the Q6 2-skeleton, and checks the
local exterior-algebra torsion operator and its parity rules.

The resulting D_mu is an algebraic tensor-product deformation. This script
does NOT claim that it is already the Dirac operator of a global
Riemann-Cartan connection.
"""
from itertools import combinations, product
from fractions import Fraction
import sympy as sp

N = 6
FIBRE_DIM = 1 << N
TAU = Fraction(1, 1)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def unit(i):
    return tuple(Fraction(int(k == i)) for k in range(N))


def edge_coframe(x, direction, tau=TAU):
    block, local = divmod(direction, 3)
    pred = 3 * block + (local - 1) % 3
    out = 3 * block + (local + 1) % 3
    sign = Fraction(1 if block == 0 else -1)
    correction = [Fraction(0)] * N
    correction[out] = tau * sign * Fraction(x[pred])
    return add(unit(direction), tuple(correction))


def plaquette_torsion(base, i, j, tau=TAU):
    xi, xj = list(base), list(base)
    xi[i] = 1
    xj[j] = 1
    bi = edge_coframe(base, i, tau)
    bij = edge_coframe(tuple(xi), j, tau)
    bji = edge_coframe(tuple(xj), i, tau)
    bj = edge_coframe(base, j, tau)
    return tuple(bi[k] + bij[k] - bji[k] - bj[k] for k in range(N))


def inversion_sign(seq):
    inversions = sum(
        1 for i in range(len(seq)) for j in range(i + 1, len(seq))
        if seq[i] > seq[j]
    )
    return -1 if inversions % 2 else 1


def wedge_basis(indices, mask):
    occupied = {i for i in range(N) if mask & (1 << i)}
    if any(i in occupied for i in indices):
        return None
    source = list(indices) + sorted(occupied)
    target = tuple(sorted(source))
    return sum(1 << i for i in target), inversion_sign(source)


def exterior_swap_matrix():
    S = sp.zeros(FIBRE_DIM)
    permutation = {i: (i + 3) % 6 for i in range(6)}
    for mask in range(FIBRE_DIM):
        source = [i for i in range(6) if mask & (1 << i)]
        mapped = [permutation[i] for i in source]
        target = sum(1 << i for i in mapped)
        S[target, mask] = inversion_sign(mapped)
    return S


def torsion_operator():
    L = sp.zeros(FIBRE_DIM)
    for mask in range(FIBRE_DIM):
        for triple, coefficient in (((0, 1, 2), 1), ((3, 4, 5), -1)):
            result = wedge_basis(triple, mask)
            if result is not None:
                target, sign = result
                L[target, mask] += coefficient * sign
    return L + L.T


def build_cubical_complex():
    vertices = list(product((0, 1), repeat=6))
    edges = [(x, k) for x in vertices for k in range(6) if x[k] == 0]
    faces = [
        (x, i, j) for x in vertices
        for i, j in combinations(range(6), 2) if x[i] == x[j] == 0
    ]
    vi, ei, fi = ({v: i for i, v in enumerate(items)}
                  for items in (vertices, edges, faces))

    d0 = sp.zeros(len(edges), len(vertices))
    for row, (x, k) in enumerate(edges):
        y = list(x)
        y[k] = 1
        d0[row, vi[x]] = -1
        d0[row, vi[tuple(y)]] = 1

    d1 = sp.zeros(len(faces), len(edges))
    for row, (x, i, j) in enumerate(faces):
        xi, xj = list(x), list(x)
        xi[i], xj[j] = 1, 1
        d1[row, ei[(x, i)]] += 1
        d1[row, ei[(tuple(xi), j)]] += 1
        d1[row, ei[(tuple(xj), i)]] -= 1
        d1[row, ei[(x, j)]] -= 1

    S0, S1, S2 = (sp.zeros(len(items)) for items in (vertices, edges, faces))
    swap = lambda x: tuple(x[3:]) + tuple(x[:3])
    for col, x in enumerate(vertices):
        S0[vi[swap(x)], col] = 1
    for col, (x, k) in enumerate(edges):
        S1[ei[(swap(x), (k + 3) % 6)], col] = 1
    for col, (x, i, j) in enumerate(faces):
        si, sj = (i + 3) % 6, (j + 3) % 6
        sign = 1
        if si > sj:
            si, sj = sj, si
            sign = -1
        S2[fi[(swap(x), si, sj)], col] = sign

    return vertices, edges, faces, d0, d1, S0, S1, S2


def audit():
    vertices, edges, faces, d0, d1, S0, S1, S2 = build_cubical_complex()
    assert (len(vertices), len(edges), len(faces)) == (64, 192, 240)
    assert d1 * d0 == sp.zeros(240, 64)
    assert d0.rank() == 63 and d1.rank() == 129
    assert S1 * d0 == d0 * S0
    assert S2 * d1 == d1 * S1

    # Derive the lowered torsion tensor from all 240 affine plaquettes.
    expected = {
        (0, 1): (0, 0, 1, 0, 0, 0),
        (0, 2): (0, -1, 0, 0, 0, 0),
        (1, 2): (1, 0, 0, 0, 0, 0),
        (3, 4): (0, 0, 0, 0, 0, -1),
        (3, 5): (0, 0, 0, 0, 1, 0),
        (4, 5): (0, 0, 0, -1, 0, 0),
    }
    observed = {}
    total_plaquettes = nonzero_plaquettes = 0
    for i, j in combinations(range(6), 2):
        values = set()
        free = [k for k in range(6) if k not in (i, j)]
        for bits in product((0, 1), repeat=4):
            x = [0] * 6
            for k, bit in zip(free, bits):
                x[k] = bit
            vector = plaquette_torsion(tuple(x), i, j)
            values.add(vector)
            total_plaquettes += 1
            if any(vector):
                nonzero_plaquettes += 1
        assert len(values) == 1
        vector = tuple(int(v) for v in next(iter(values)))
        observed[(i, j)] = vector
        assert vector == expected.get((i, j), (0,) * 6)
    assert (total_plaquettes, nonzero_plaquettes) == (240, 96)

    # T^k_ij, with the output index lowered, is fully alternating:
    # H = e012 - e345.
    H = {}
    for (i, j), vector in observed.items():
        for k, value in enumerate(vector):
            if value:
                H[(k, i, j)] = value
    assert H == {
        (2, 0, 1): 1, (1, 0, 2): -1, (0, 1, 2): 1,
        (5, 3, 4): -1, (4, 3, 5): 1, (3, 4, 5): -1,
    }

    S = exterior_swap_matrix()
    K = torsion_operator()
    I = sp.eye(FIBRE_DIM)
    assert S.T * S == I and S * S == I
    assert K == K.T and S * K * S.T == -K
    assert K.rank() == 28 and sp.trace(K * K) == 32
    lam = sp.Symbol("lambda")
    expected_charpoly = lam**36 * (lam - 1)**12 * (lam + 1)**12 * (lam**2 - 2)**2
    assert sp.factor(K.charpoly().as_expr()) == expected_charpoly

    Pp, Pm = (I + S) / 2, (I - S) / 2
    assert sp.trace(S) == 0
    assert Pp * K * Pp == sp.zeros(64)
    assert Pm * K * Pm == sp.zeros(64)
    assert (Pp * K * Pm).rank() == 14
    assert (Pm * K * Pp).rank() == 14
    kernel_projector = I - K.pinv() * K
    assert (Pp * kernel_projector * Pp).rank() == 18
    assert (Pm * kernel_projector * Pm).rank() == 18

    # Full cellular Dirac D_Q = d + d* on C^0 + C^1 + C^2.
    n0, n1, n2 = 64, 192, 240
    D = sp.zeros(n0 + n1 + n2)
    D[n0:n0+n1, 0:n0] = d0
    D[0:n0, n0:n0+n1] = d0.T
    D[n0+n1:, n0:n0+n1] = d1
    D[n0:n0+n1, n0+n1:] = d1.T
    Gamma = sp.diag(*([1] * n0 + [-1] * n1 + [1] * n2))
    assert D * Gamma + Gamma * D == sp.zeros(n0 + n1 + n2)

    traces = (int(sp.trace(S0)), int(sp.trace(S1)), int(sp.trace(S2)))
    assert traces == (8, 0, -12)
    lefschetz = traces[0] - traces[1] + traces[2]
    assert lefschetz == -4
    h2_trace = lefschetz - 1
    h2_parity = ((111 + h2_trace) // 2, (111 - h2_trace) // 2)
    assert h2_parity == (53, 58)

    ker_K = FIBRE_DIM - K.rank()
    assert ker_K == 36
    predicted_kernel = (1 + 111) * ker_K
    predicted_h2_kernel = 111 * ker_K
    assert predicted_kernel == 4032
    assert predicted_h2_kernel == 3996
    assert h2_parity[0] * 18 + h2_parity[1] * 18 == 1998

    return {
        "cells": {"C0": n0, "C1": n1, "C2": n2},
        "incidence_ranks": [int(d0.rank()), int(d1.rank())],
        "d1_d0_zero": True,
        "exchange_chain_equivariant": True,
        "cellular_exchange_traces": list(traces),
        "H2_exchange_dimensions": list(h2_parity),
        "plaquettes": {"total": total_plaquettes, "nonzero_torsion": nonzero_plaquettes},
        "derived_torsion_3_form": "e012 - e345",
        "torsion_fully_alternating": True,
        "fibre_dimension": FIBRE_DIM,
        "K_rank": int(K.rank()),
        "K_square_trace": int(sp.trace(K * K)),
        "K_characteristic_polynomial": "lambda^36*(lambda-1)^12*(lambda+1)^12*(lambda^2-2)^2",
        "fibre_parity_dimensions": [32, 32],
        "off_diagonal_parity_block_ranks": [14, 14],
        "ker_K_dimension": ker_K,
        "D_Q_anticommutes_with_cochain_grading": True,
        "D_mu_square": "Delta_Q tensor I + mu^2 I tensor K_T^2",
        "kernel_D_mu_for_mu_nonzero": predicted_kernel,
        "degree_two_kernel_D_mu": predicted_h2_kernel,
        "degree_two_kernel_parity": [1998, 1998],
        "status": "EXACT_CERTIFICATE for the finite algebraic tensor-product model; global Cartan/Weitzenbock derivation remains OPEN",
    }


if __name__ == "__main__":
    print(audit())
