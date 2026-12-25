#!/usr/bin/env python3
"""Exact exterior-algebra torsion operator for the T386.9 Q6 model.

The local coefficient fibre is Lambda^*(R^6), dimension 64. The torsion
3-form is H = e012 - e345. The operator K_T = wedge(H) + wedge(H)^*
is self-adjoint and exchange-odd under the signed exterior lift of the
three-coordinate block swap. This is a local fibre operator, not yet a
global Bochner-Weitzenbock correction on Q6 cochains.
"""
import sympy as sp

DIM = 6
FIBRE_DIM = 1 << DIM
TRIPLES = ((0, 1, 2, 1), (3, 4, 5, -1))


def inversion_sign(seq):
    inv = sum(1 for i in range(len(seq)) for j in range(i + 1, len(seq))
              if seq[i] > seq[j])
    return -1 if inv % 2 else 1


def wedge_basis(indices, mask):
    """Return (target_mask, sign) for e_indices wedge e_mask, or None."""
    occupied = {i for i in range(DIM) if mask & (1 << i)}
    if any(i in occupied for i in indices):
        return None
    source = list(indices) + sorted(occupied)
    target = tuple(sorted(source))
    return sum(1 << i for i in target), inversion_sign(source)


def exterior_swap_matrix():
    """Signed exterior lift of coordinate block swap (0 3)(1 4)(2 5)."""
    S = sp.zeros(FIBRE_DIM)
    perm = {i: (i + 3) % 6 for i in range(6)}
    for mask in range(FIBRE_DIM):
        source = [i for i in range(6) if mask & (1 << i)]
        mapped = [perm[i] for i in source]
        target = sum(1 << i for i in mapped)
        S[target, mask] = inversion_sign(mapped)
    return S


def torsion_wedge_matrix():
    L = sp.zeros(FIBRE_DIM)
    for mask in range(FIBRE_DIM):
        for i, j, k, coeff in TRIPLES:
            result = wedge_basis((i, j, k), mask)
            if result is None:
                continue
            target, sign = result
            L[target, mask] += coeff * sign
    return L


def audit():
    S = exterior_swap_matrix()
    L = torsion_wedge_matrix()
    K = L + L.T
    I = sp.eye(FIBRE_DIM)

    assert S.T * S == I
    assert S * S == I
    assert S * L * S.T == -L
    assert S * K * S.T == -K
    assert K == K.T

    # Exchange eigenspace dimensions in the local exterior fibre.
    trace = int(sp.trace(S))
    plus_dim = (FIBRE_DIM + trace) // 2
    minus_dim = (FIBRE_DIM - trace) // 2
    assert (plus_dim, minus_dim) == (32, 32)

    # K maps each exchange sector into the opposite sector.
    Pp = (I + S) / 2
    Pm = (I - S) / 2
    assert Pp * K * Pp == sp.zeros(FIBRE_DIM)
    assert Pm * K * Pm == sp.zeros(FIBRE_DIM)

    return {
        "local_fibre": "Lambda^*(R^6)",
        "fibre_dimension": FIBRE_DIM,
        "torsion_3_form": "e012 - e345",
        "operator": "wedge(H) + wedge(H)^*",
        "exchange_parity_dimensions": [plus_dim, minus_dim],
        "operator_rank": int(K.rank()),
        "operator_square_trace": int(sp.trace(K*K)),
        "self_adjoint": K == K.T,
        "exchange_odd": S*K*S.T == -K,
        "diagonal_parity_blocks_zero": True,
        "status": "EXACT_CERTIFICATE for the local exterior-fibre operator",
    }


if __name__ == "__main__":
    print(audit())
