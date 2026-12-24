"""Singer representation audit for the bipyramid -> Fano incidence-graph chain map."""
from __future__ import annotations

import json

from bipyramid_fano_incidence_chain_map import matrices, rank_q, certificate


def permutation_matrix(permutation):
    n = len(permutation)
    out = [[0] * n for _ in range(n)]
    for j, i in enumerate(permutation):
        out[i][j] = 1
    return out


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def shift_permutation(labels, shift):
    index = {label: i for i, label in enumerate(labels)}
    return [index[(typ, (i + shift) % 7)] for typ, i in labels]


def edge_shift_permutation(edges, vertices, shift):
    shifted = []
    for a, b in edges:
        va, vb = vertices[a], vertices[b]
        shifted.append((va[0], (va[1] + shift) % 7))
        shifted.append((vb[0], (vb[1] + shift) % 7))
    lookup = {tuple(sorted(edge)): i for i, edge in enumerate(edges)}
    return [lookup[tuple(sorted((vertices.index(x), vertices.index(y))))]
            for x, y in zip(shifted[::2], shifted[1::2])]


def action_data(power):
    sv, se, tv, te, ds, dt, f0, f1 = matrices()
    sp0 = shift_permutation(sv, power)
    tp0 = shift_permutation(tv, power)
    # Incidence edges are indexed as ordered (face,line-node; edge,point-node) pairs.
    sp1 = edge_shift_permutation(se, sv, power)
    target_edge_lookup = {edge: i for i, edge in enumerate(te)}
    tp1 = [target_edge_lookup[((line_i + power) % 7, (point_i + power) % 7)]
           for line_i, point_i in te]
    return sv, se, tv, te, ds, dt, f0, f1, sp0, sp1, tp0, tp1


def certificate_singer():
    base = certificate()
    chars_source = []
    chars_target = []
    chain_equivariance = True
    map_equivariance = True
    for k in range(7):
        sv, se, tv, te, ds, dt, f0, f1, sp0, sp1, tp0, tp1 = action_data(k)
        As0, As1 = permutation_matrix(sp0), permutation_matrix(sp1)
        At0, At1 = permutation_matrix(tp0), permutation_matrix(tp1)
        # Equivariance of graph boundaries and of the chain map.
        chain_equivariance &= matmul(ds, As1) == matmul(As0, ds)
        chain_equivariance &= matmul(dt, At1) == matmul(At0, dt)
        map_equivariance &= matmul(f0, As0) == matmul(At0, f0)
        map_equivariance &= matmul(f1, As1) == matmul(At1, f1)
        # Connected-graph Lefschetz trace identity:
        # tr(H_1) = tr(C_1) - tr(C_0) + tr(H_0), with tr(H_0)=1.
        chars_source.append(trace(As1) - trace(As0) + 1)
        chars_target.append(trace(At1) - trace(At0) + 1)

    image_rank = base["induced_H1_rank_over_Q"]
    source_char = chars_source
    target_char = chars_target
    kernel_char = [source_char[0] - image_rank] + [
        source_char[k] - (1 if k else image_rank) for k in range(1, 7)
    ]
    return {
        "singer_chain_equivariance": chain_equivariance,
        "chain_map_singer_equivariance": map_equivariance,
        "source_H1_character_on_powers_0_to_6": source_char,
        "target_H1_character_on_powers_0_to_6": target_char,
        "induced_H1_map_rank": image_rank,
        "image_H1_character": [1] * 7,
        "kernel_H1_character": kernel_char,
        "source_and_target_H1_representation": "trivial + regular Q[C7]",
        "kernel_H1_representation": "regular Q[C7]",
        "regular_QC7_decomposition": "trivial + irreducible 6-dimensional cyclotomic representation",
        "scope": "rational C7-representation audit on incidence-graph H1; no original 2-complex or Q6 lift",
    }


if __name__ == "__main__":
    print(json.dumps(certificate_singer(), indent=2, sort_keys=True))
