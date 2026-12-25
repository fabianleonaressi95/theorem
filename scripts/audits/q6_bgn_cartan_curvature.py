#!/usr/bin/env python3
"""Exact audit of the metric-compatible Cartan lift of the BGN torsion.

T386.9 supplies the discrete coframe whose plaquette torsion is
H=e012-e345. This audit constructs a separate metric-compatible Cartan
connection on flat Euclidean R^6 with constant coframe theta^a=dx^a and
the same totally alternating torsion H.

The edge transports are rational Cayley discretizations. This is a Cartan
lift of the same torsion tensor, not a claim that it is an SO(6) gauge
transform of the original teleparallel gauge.
"""
from itertools import combinations, product
from fractions import Fraction
import sympy as sp

N = 6
I6 = sp.eye(6)


def edge_coframe(x, k):
    block, r = divmod(k, 3)
    pred = 3 * block + (r - 1) % 3
    out = 3 * block + (r + 1) % 3
    sign = 1 if block == 0 else -1
    b = [Fraction(int(i == k)) for i in range(6)]
    b[out] += sign * x[pred]
    return tuple(b)


def plaquette_torsion(x, i, j):
    xi, xj = list(x), list(x)
    xi[i] = xj[j] = 1
    bi = edge_coframe(x, i)
    bij = edge_coframe(tuple(xi), j)
    bji = edge_coframe(tuple(xj), i)
    bj = edge_coframe(x, j)
    return tuple(bi[a] + bij[a] - bji[a] - bj[a] for a in range(6))


def derive_torsion():
    H = sp.MutableDenseNDimArray.zeros(6, 6, 6)
    total = nonzero = 0
    observed = {}
    for i, j in combinations(range(6), 2):
        free = [k for k in range(6) if k not in (i, j)]
        vals = set()
        for bits in product((0, 1), repeat=4):
            x = [0] * 6
            for k, bit in zip(free, bits):
                x[k] = bit
            v = plaquette_torsion(tuple(x), i, j)
            vals.add(v)
            total += 1
            nonzero += int(any(v))
        assert len(vals) == 1
        v = tuple(int(a) for a in next(iter(vals)))
        observed[(i, j)] = v
        for a, coeff in enumerate(v):
            H[a, i, j] = coeff
            H[a, j, i] = -coeff

    for a, i, j in product(range(6), repeat=3):
        assert H[a, i, j] == -H[i, a, j]
        assert H[a, i, j] == -H[a, j, i]
    expected = {
        (0, 1): (0, 0, 1, 0, 0, 0),
        (0, 2): (0, -1, 0, 0, 0, 0),
        (1, 2): (1, 0, 0, 0, 0, 0),
        (3, 4): (0, 0, 0, 0, 0, -1),
        (3, 5): (0, 0, 0, 0, 1, 0),
        (4, 5): (0, 0, 0, -1, 0, 0),
    }
    for pair, v in observed.items():
        assert v == expected.get(pair, (0,) * 6)
    assert total == 240 and nonzero == 96
    return H, total, nonzero


def wedge_rep(M):
    subsets = [tuple(c) for r in range(7) for c in combinations(range(6), r)]
    W = sp.zeros(64)
    for col, source in enumerate(subsets):
        for row, target in enumerate(subsets):
            if len(source) != len(target):
                continue
            W[row, col] = 1 if not source else M.extract(target, source).det()
    return W


def torsion_exterior_operator():
    subsets = [tuple(c) for r in range(7) for c in combinations(range(6), r)]
    index = {s: i for i, s in enumerate(subsets)}
    E = sp.zeros(64)
    for col, source in enumerate(subsets):
        for triple, coeff in (((0, 1, 2), 1), ((3, 4, 5), -1)):
            if set(triple) & set(source):
                continue
            seq = list(triple) + list(source)
            inversions = sum(
                seq[i] > seq[j]
                for i in range(len(seq)) for j in range(i + 1, len(seq))
            )
            target = tuple(sorted(seq))
            E[index[target], col] += coeff * (-1 if inversions % 2 else 1)
    return E + E.T


def audit():
    H, n_faces, n_torsion_faces = derive_torsion()

    # Metric-compatible connection form:
    # omega^a_b = Omega_k[a,b] dx^k, Omega_k[a,b]=1/2 T^a_{k b}.
    Omega = []
    for k in range(6):
        M = sp.zeros(6)
        for a in range(6):
            for b in range(6):
                M[a, b] = sp.Rational(1, 2) * H[a, k, b]
        assert M.T == -M
        Omega.append(M)

    # Cartan first structure equation for theta^a=dx^a.
    for a, i, j in product(range(6), repeat=3):
        assert Omega[i][a, j] - Omega[j][a, i] == H[a, i, j]

    # Parallel equation dv + omega v = 0; rational Cayley approximation
    # to exp(-Omega_k) is exactly in SO(6).
    U = [(I6 + M / 2) * (I6 - M / 2).inv() for M in Omega]
    for Uk in U:
        assert sp.simplify(Uk.T * Uk - I6) == sp.zeros(6)
        assert sp.factor(Uk.det()) == 1

    curved_pairs, flat_pairs = [], []
    for i, j in combinations(range(6), 2):
        R_ij = Omega[i] * Omega[j] - Omega[j] * Omega[i]
        comm = U[i] * U[j] - U[j] * U[i]
        hol = U[i] * U[j] * U[i].inv() * U[j].inv()
        if R_ij == sp.zeros(6):
            flat_pairs.append((i, j))
            assert comm == sp.zeros(6) and hol == I6
        else:
            curved_pairs.append((i, j))
            assert R_ij.rank() == comm.rank() == (hol - I6).rank() == 2
            assert sp.factor(hol.det()) == 1
            assert sp.factor(sp.trace(hol)) == sp.Rational(496518, 83521)
            assert sp.factor(sum(v * v for v in comm)) == sp.Rational(9216, 83521)
    assert len(curved_pairs) == 6 and len(flat_pairs) == 9

    # Cubical covariant coboundary obstruction:
    # (d1^nabla d0^nabla psi)_(x;ij)
    # = (U_i U_j - U_j U_i) psi_(x+ei+ej).
    curved_squares = flat_squares = 0
    for i, j in combinations(range(6), 2):
        for _bits in product((0, 1), repeat=4):
            defect = U[i] * U[j] - U[j] * U[i]
            if defect == sp.zeros(6):
                flat_squares += 1
            else:
                curved_squares += 1
                assert defect.rank() == 2
    assert (curved_squares, flat_squares) == (96, 144)

    # Induced connection on the exterior coefficient fibre Lambda*(R^6).
    W = [wedge_rep(Uk) for Uk in U]
    for Wk in W:
        assert sp.simplify(Wk.T * Wk - sp.eye(64)) == sp.zeros(64)
    K = torsion_exterior_operator()
    assert K == K.T and K.rank() == 28 and sp.trace(K * K) == 32
    exterior_curved_ranks = []
    for i, j in combinations(range(6), 2):
        defect = W[i] * W[j] - W[j] * W[i]
        if i // 3 == j // 3:
            assert defect.rank() == 32
            exterior_curved_ranks.append(32)
        else:
            assert defect == sp.zeros(64)
            exterior_curved_ranks.append(0)

    # Exchange P swaps the two 3-dimensional blocks.
    P = sp.zeros(6)
    for i in range(6):
        P[(i + 3) % 6, i] = 1
    WP = wedge_rep(P)
    for k in range(6):
        kp = (k + 3) % 6
        assert P * Omega[k] * P.T == -Omega[kp]
        assert sp.simplify(P * U[k] * P.T - U[kp].inv()) == sp.zeros(6)
        assert sp.simplify(WP * W[k] * WP.T - W[kp].inv()) == sp.zeros(64)

    return {
        "torsion_3_form": "e012 - e345",
        "torsion_fully_alternating": True,
        "Q6_squares": n_faces,
        "torsion_nonzero_squares": n_torsion_faces,
        "cartan_connection_metric_compatible": True,
        "edge_transports_in_SO6": True,
        "edge_transport": "U_k=(I+Omega_k/2)(I-Omega_k/2)^(-1)",
        "curvature": "R_ij=[Omega_i,Omega_j]",
        "curved_direction_pairs": [list(p) for p in curved_pairs],
        "flat_direction_pairs": [list(p) for p in flat_pairs],
        "curved_squares": curved_squares,
        "flat_squares": flat_squares,
        "rank_each_nonzero_vector_curvature_block": 2,
        "nonzero_holonomy_trace": "496518/83521",
        "commutator_frobenius_norm_squared": "9216/83521",
        "exterior_fibre_dimension": 64,
        "induced_curvature_block_ranks": exterior_curved_ranks,
        "torsion_operator_rank": int(K.rank()),
        "torsion_operator_square_trace": int(sp.trace(K * K)),
        "induced_curvature_rank_per_curved_square": 32,
        "exchange_rule": "P Omega_k P^-1=-Omega_(k+3); P U_k P^-1=U_(k+3)^(-1)",
        "exterior_exchange_rule": "Lambda(P) Lambda(U_k) Lambda(P)^-1=Lambda(U_(k+3)^(-1))",
        "covariant_d_squared": "d1^nabla d0^nabla=(U_i U_j-U_j U_i) on each square",
        "covariant_complex": "NOT a cochain complex: curvature is nonzero on 96 squares",
        "status": "EXACT_CERTIFICATE for the rational Cayley-discretized metric Cartan lift; identification with the original teleparallel gauge remains OPEN",
    }


if __name__ == "__main__":
    print(audit())
