"""Symmetrized cubical 3+1 pairing on Q6 four-cells."""
from __future__ import annotations
import itertools
from audits import rgs_q6_link_cartan_feec as q

ETA = (-1.0, 1.0, 1.0, 1.0)

def permutation_sign(values):
    inversions = sum(values[i] > values[j] for i in range(len(values))
                     for j in range(i + 1, len(values)))
    return -1.0 if inversions % 2 else 1.0

def four_cell_boundary_faces(free, base):
    """Eight oriented 3-faces of a positively oriented coordinate 4-cell."""
    if len(free) != 4 or tuple(sorted(free)) != tuple(free):
        raise ValueError("free directions must be a sorted 4-tuple")
    out = []
    for pos, axis in enumerate(free):
        remaining = tuple(k for k in free if k != axis)
        sign = (-1.0) ** pos
        out.append(((base, remaining), -sign))
        out.append(((base | (1 << axis), remaining), sign))
    return tuple(out)

def boundary_3_chain(cells=None):
    """Sum oriented 3-face incidences over a selected 4-chain."""
    selected = q.q6_four_cells() if cells is None else tuple(cells)
    result = {}
    for free, base in selected:
        for face, sign in four_cell_boundary_faces(free, base):
            result[face] = result.get(face, 0.0) + sign
    return {face: coeff for face, coeff in result.items()
            if abs(coeff) > 0.0}

def _transport_path(base, axes, links):
    path = [base]
    current = base
    for axis in axes:
        current |= 1 << axis
        path.append(current)
    return q.path_transport(path, links)

def invariant_bivector_lie_pairing(B, Omega):
    """Lorentz-invariant contraction B^{ab} Omega_{ab}."""
    return sum(ETA[a] * B[a][b] * Omega[a][b]
               for a in range(4) for b in range(4))

def pairing_3_1(three_cochain, edge_variations, links=q.LINKS, cells=None):
    """Cubical 3+1 pairing, one complementary edge per 3-cell/4-cell incidence.

    In each oriented 4-cell with sorted axes, each choice of missing axis
    determines one positively oriented 3-cell and its complementary edge.
    The sign is the orientation of (three-cell axes, complementary axis)
    relative to the 4-cell orientation. No permutation averaging is used:
    averaging the same 3-cell six times would cancel its alternating signs.
    """
    selected = q.q6_four_cells() if cells is None else tuple(cells)
    total = 0.0
    for free, base in selected:
        for last in free:
            triple = tuple(axis for axis in free if axis != last)
            three_cell_key = (base, triple)
            if three_cell_key not in three_cochain:
                continue
            edge_start = base | sum(1 << axis for axis in triple)
            edge_end = edge_start | (1 << last)
            edge_key = q.edge_key(edge_start, edge_end)[:2]
            X = edge_variations.get(edge_key)
            if X is None:
                continue
            P = _transport_path(base, triple, links)
            X_at_base = q.mm(q.mm(P, X), q.inv(P))
            Omega = q.lorentz_generator_from_sl2(X_at_base)
            sign = permutation_sign(tuple(triple) + (last,))
            total += sign * invariant_bivector_lie_pairing(
                three_cochain[three_cell_key], Omega)
    return total

def link_covector_from_3cochain(three_cochain, links=q.LINKS, cells=None):
    """Exact transpose in the fixed six-generator left-trivialized basis."""
    basis = q.lorentz_sl2_basis()
    result = {}
    for edge in q.q6_edges():
        key = edge[:2]
        result[key] = tuple(pairing_3_1(
            three_cochain, {key: X}, links=links, cells=cells) for X in basis)
    return result
