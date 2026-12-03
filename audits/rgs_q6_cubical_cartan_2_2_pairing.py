""""Alexander-Whitney-type cubical 2+2 pairing on Q6 four-cells."""
from __future__ import annotations
import itertools
from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cubical_cartan_3cochain as c

def _eps4(indices):
    if len(set(indices)) != 4:
        return 0
    inversions = sum(indices[i] > indices[j] for i in range(4) for j in range(i+1, 4))
    return -1.0 if inversions % 2 else 1.0

def _internal_epsilon_pair(B, F):
    total = 0.0
    for a, b, cc, d in itertools.permutations(range(4)):
        total += _eps4((a,b,cc,d)) * B[a][b] * F[cc][d]
    return total

def _transport(base, target, axes, links):
    path = [base]
    current = base
    for axis in axes:
        if target & (1 << axis):
            current |= 1 << axis
            path.append(current)
    if current != target:
        raise ValueError("target is not in the cubical cell")
    return q.path_transport(path, links)

def pairing_2_2(B_cochain, deltaF_cochain, links=q.LINKS, cells=None):
    """Pair C^2(bivectors) x C^2(bivectors) over oriented Q6 4-cells.

    For each sorted 4-cell axes (i,j,k,l), and each choice I=(i,j),
    J=complement(I), use the lower I-face and upper complementary J-face.
    Transport deltaF from the upper face to the cell base along I.
    The sign is epsilon(i,j,k,l). This declares an
    Alexander-Whitney-type 2+2 cup pairing.
    """
    selected = q.q6_four_cells() if cells is None else tuple(cells)
    total = 0.0
    for axes, base in selected:
        for I in itertools.combinations(axes, 2):
            J = tuple(axis for axis in axes if axis not in I)
            i, j = I
            k, l = J
            b_key = (base, i, j)
            upper_base = base | (1 << i) | (1 << j)
            f_key = (upper_base, k, l)
            if b_key not in B_cochain or f_key not in deltaF_cochain:
                continue
            P = _transport(base, upper_base, I, links)
            F_at_base = c.transport_bivector(P, deltaF_cochain[f_key])
            total += _eps4((i,j,k,l)) * _internal_epsilon_pair(
                B_cochain[b_key], F_at_base)
    return total

def pairing_2_2_cellwise(B_cochain, deltaF_cochain, links=q.LINKS, cells=None):
    selected = q.q6_four_cells() if cells is None else tuple(cells)
    return {(axes, base): pairing_2_2(B_cochain, deltaF_cochain, links,
                                      ((axes, base),))
            for axes, base in selected}

def all_face_keys():
    return tuple(c.q6_face_indices())
