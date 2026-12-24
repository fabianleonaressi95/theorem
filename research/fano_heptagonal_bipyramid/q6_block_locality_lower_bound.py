"""Exact lower bounds on block size for the fixed split-Hodge adjoint.

If G is positive definite and block diagonal for a partition of source
cells, and G P = R^T, then every block must contain complete fibres of P.
Proof: on a block B, G_B is invertible, so rank(P_B)=rank(R^T_B).
The first rank is the number of distinct target cells hit by rows in B;
the second is the number of section cells in B. Equality forces the
section lift of every target cell hit by B to lie in B. Since that
section cell belongs to a unique block, every other lift of that target
cell must belong to the same block.

Consequently the minimum block cardinalities are the quotient fibre
sizes: 8 vertices, 16 edges, and 32 nondegenerate squares.
At degree zero, the eight vertices in each fibre have Q6 graph diameter
6 (and minimum pairwise distance 2), so no block of diameter < 6 can
realize this fixed split adjoint.
"""
from __future__ import annotations

from itertools import combinations

from q6_split_hodge_transfer import (
    pullback_matrix,
    retraction_matrix,
    transpose,
)
from q6_cubical_chain_map import cubical_cells, quotient_cell, section_cell


def hamming_distance(a: int, b: int) -> int:
    return (a ^ b).bit_count()


def block_fibre_audit(degree: int) -> dict[str, object]:
    p = pullback_matrix(degree)
    rt = transpose(retraction_matrix(degree))
    source_cells = cubical_cells(6, degree)
    target_cells = cubical_cells(3, degree)
    target_index = {cell: i for i, cell in enumerate(target_cells)}

    fibres: dict[int, list[int]] = {}
    for source_index, cell in enumerate(source_cells):
        image, sign = quotient_cell(cell)
        if image is not None:
            fibres.setdefault(target_index[image], []).append(source_index)

    section_rows = {}
    for target_idx, cell in enumerate(target_cells):
        lifted = section_cell(cell)
        section_rows[target_idx] = source_cells.index(lifted)

    # Invertibility of G_B in G_B P_B = R^T_B gives equality of row
    # spaces, not only equality of ranks. Those are coordinate subspaces
    # indexed by target labels hit in B and section rows present in B.
    # Unique block membership then forces every lift into that block.
    section_in_each_fibre = {
        target_idx: section_rows[target_idx] in rows
        for target_idx, rows in fibres.items()
    }
    fibre_sizes = [len(rows) for rows in fibres.values()]

    result: dict[str, object] = {
        "degree": degree,
        "target_cells": len(target_cells),
        "nondegenerate_source_cells": len(p[2]),
        "number_of_nonempty_fibres": len(fibres),
        "fibre_sizes": sorted(set(fibre_sizes)),
        "minimum_required_block_size": max(fibre_sizes),
        "all_section_lifts_in_their_fibres": all(section_in_each_fibre.values()),
        "all_target_fibres_force_whole_block_membership": (
            len(fibres) == len(target_cells)
            and all(section_in_each_fibre.values())
            and all(size == fibre_sizes[0] for size in fibre_sizes)
        ),
    }

    if degree == 0:
        diameters = []
        minima = []
        for rows in fibres.values():
            vertices = [source_cells[i][0] for i in rows]
            distances = [
                hamming_distance(a, b)
                for a, b in combinations(vertices, 2)
            ]
            diameters.append(max(distances))
            minima.append(min(distances))
        result["vertex_fibre_min_pairwise_distance"] = min(minima)
        result["vertex_fibre_max_pairwise_distance"] = max(diameters)
        result["no_two_distinct_vertices_in_a_fibre_are_adjacent"] = (
            min(minima) > 1
        )
    return result


def audit_block_locality_lower_bound() -> dict[str, object]:
    degrees = {k: block_fibre_audit(k) for k in range(3)}
    return {
        "degrees": degrees,
        "minimum_block_sizes_by_degree": {
            k: degrees[k]["minimum_required_block_size"] for k in range(3)
        },
        "degree_zero_minimum_block_diameter": degrees[0][
            "vertex_fibre_max_pairwise_distance"
        ],
        "theorem_scope": (
            "Necessary lower bounds for positive block-diagonal Gram matrices "
            "satisfying G_k P_k = R_k^T for the fixed quotient pullback and "
            "coordinate-section retraction. Not a classification of all "
            "local metrics or alternative transfers."
        ),
    }


if __name__ == "__main__":
    from pprint import pprint
    pprint(audit_block_locality_lower_bound())
