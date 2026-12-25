#!/usr/bin/env python3
"""Exact affine-teleparallel torsion audit on the 2-skeleton of Q6.

Coordinates are split into two blocks of three. Rotational edge transports
are identity. The edge coframe is position-dependent and has an exact
rational parameter tau. The plaquette sum is the discrete d(theta) torsion
candidate. All calculations use fractions and finite enumeration.
"""
from fractions import Fraction
from itertools import combinations, product

N = 6
BLOCKS = (range(0, 3), range(3, 6))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def scale(c, a):
    return tuple(c * x for x in a)


def unit(i):
    return tuple(Fraction(int(k == i)) for k in range(N))


def swap_vertex(x):
    return tuple(x[3:6]) + tuple(x[0:3])


def swap_vector(v):
    return tuple(v[3:6]) + tuple(v[0:3])


def edge_coframe(x, direction, tau):
    """Translation on the positive edge x -> x+e_direction."""
    block = direction // 3
    local = direction % 3
    pred = (local - 1) % 3
    out = (local + 1) % 3
    pred_global = 3 * block + pred
    out_global = 3 * block + out
    s = Fraction(1 if block == 0 else -1)
    correction = [Fraction(0)] * N
    correction[out_global] = tau * s * Fraction(x[pred_global])
    return add(unit(direction), tuple(correction))


def plaquette_translation(base, i, j, tau):
    """Affine holonomy translation around +i,+j,-i,-j."""
    xi = list(base)
    xj = list(base)
    xij = list(base)
    xi[i] = 1
    xj[j] = 1
    xij[i] = xij[j] = 1
    # Inverse of (I,b) is (I,-b).
    return add(
        sub(edge_coframe(base, i, tau), edge_coframe(xj, i, tau)),
        sub(edge_coframe(tuple(xi), j, tau),
            edge_coframe(base, j, tau))
    )


def all_plaquettes():
    for i, j in combinations(range(N), 2):
        free = [k for k in range(N) if k not in (i, j)]
        for bits in product((0, 1), repeat=4):
            x = [0] * N
            for k, bit in zip(free, bits):
                x[k] = bit
            yield tuple(x), i, j


def audit(tau=Fraction(1)):
    rows = []
    for base, i, j in all_plaquettes():
        t = plaquette_translation(base, i, j, tau)
        rows.append((base, i, j, t))

    assert len(rows) == 240
    nonzero = [r for r in rows if any(r[3])]
    zero = [r for r in rows if not any(r[3])]
    assert len(nonzero) == 96
    assert len(zero) == 144

    # Rotational curvature is identically zero: every U_e = I.
    rotational_holonomy_nonidentity = 0

    # Every nonzero plaquette translation is exactly +/-tau in one
    # coordinate, so its squared Euclidean norm is tau^2.
    for _, _, _, t in nonzero:
        assert sum(v*v for v in t) == tau*tau

    # Parameter reversal flips every torsion plaquette.
    for base, i, j, t in rows:
        t_minus = plaquette_translation(base, i, j, -tau)
        assert t_minus == scale(Fraction(-1), t)

    # Block exchange maps the first block's +tau pattern to the
    # second block's -tau pattern, and vice versa.
    lookup = {(base, i, j): t for base, i, j, t in rows}
    for base, i, j, t in rows:
        sb = swap_vertex(base)
        si, sj = ((i + 3) % 6, (j + 3) % 6)
        if si > sj:
            si, sj = sj, si
        st = lookup[(sb, si, sj)]
        # The canonical ordering of the square directions can reverse
        # orientation under block exchange. Compare the induced 2-form
        # with the orientation sign from reordering (i,j).
        expected = scale(Fraction(-1), swap_vector(t))
        # Here both indices shift by 3, preserving their order.
        assert st == expected

    # The coframe family is exchanged by tau -> -tau.
    positive_edges_checked = 0
    for base in product((0, 1), repeat=6):
        sb = swap_vertex(base)
        for k in range(6):
            if base[k] != 0:
                continue
            positive_edges_checked += 1
            sk = (k + 3) % 6
            lhs = swap_vector(edge_coframe(base, k, tau))
            rhs = edge_coframe(sb, sk, -tau)
            assert lhs == rhs
    assert positive_edges_checked == 192

    by_block = {
        "left_internal_squares": sum(1 for _, i, j, t in nonzero
                                     if i < 3 and j < 3),
        "right_internal_squares": sum(1 for _, i, j, t in nonzero
                                      if i >= 3 and j >= 3),
        "mixed_block_squares": sum(1 for _, i, j, t in nonzero
                                   if (i < 3) != (j < 3)),
    }
    assert by_block == {
        "left_internal_squares": 48,
        "right_internal_squares": 48,
        "mixed_block_squares": 0,
    }

    return {
        "vertices": 64,
        "positive_edges_checked": positive_edges_checked,
        "edges": 192,
        "squares": len(rows),
        "rotational_curvature_nonidentity_squares": rotational_holonomy_nonidentity,
        "nonzero_discrete_torsion_squares": len(nonzero),
        "zero_discrete_torsion_squares": len(zero),
        "nonzero_torsion_by_block": by_block,
        "nonzero_torsion_norm_squared": str(tau*tau),
        "block_exchange_law": "T(S square; tau) = - S(T(square; tau))",
        "parameter_reversal_law": "T(square; -tau) = -T(square; tau)",
        "status": "EXACT_CERTIFICATE for this affine coframe model",
    }


if __name__ == "__main__":
    print(audit())
