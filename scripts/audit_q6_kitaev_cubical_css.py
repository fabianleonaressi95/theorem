#!/usr/bin/env python3
"""Exact F_2 audit of Kitaev-style CSS codes on the full cubical 6-cube Q6."""
from __future__ import annotations
from itertools import product

Cell = tuple[int | None, ...]

def cubical_cells(n: int = 6) -> dict[int, list[Cell]]:
    out = {k: [] for k in range(n + 1)}
    for cell in product((0, 1, None), repeat=n):
        out[sum(x is None for x in cell)].append(cell)
    return out

def boundary_columns(cells: dict[int, list[Cell]], k: int) -> list[int]:
    """Columns of d_k:C_k->C_(k-1), encoded as bitsets over C_(k-1)."""
    if k == 0:
        return []
    row_index = {cell: i for i, cell in enumerate(cells[k - 1])}
    columns = []
    for cell in cells[k]:
        bits = 0
        for axis, value in enumerate(cell):
            if value is None:
                for endpoint in (0, 1):
                    face = list(cell)
                    face[axis] = endpoint
                    bits ^= 1 << row_index[tuple(face)]
        columns.append(bits)
    return columns

def gf2_rank(columns: list[int]) -> int:
    pivots: dict[int, int] = {}
    for value in columns:
        x = value
        while x:
            pivot = x.bit_length() - 1
            if pivot in pivots:
                x ^= pivots[pivot]
            else:
                pivots[pivot] = x
                break
    return len(pivots)

def chain_identity_holds(cells: dict[int, list[Cell]], k: int) -> bool:
    """Check d_k d_(k+1)=0 exactly, for k>=1."""
    dk = boundary_columns(cells, k)
    dk1 = boundary_columns(cells, k + 1)
    for column in dk1:
        composed = 0
        bits = column
        while bits:
            low = bits & -bits
            index = low.bit_length() - 1
            composed ^= dk[index]
            bits ^= low
        if composed:
            return False
    return True

def audit(n: int = 6) -> dict:
    cells = cubical_cells(n)
    counts = {k: len(cells[k]) for k in range(n + 1)}
    d = {k: boundary_columns(cells, k) for k in range(1, n + 1)}
    ranks = {k: gf2_rank(d[k]) for k in range(1, n + 1)}
    chain_ok = all(chain_identity_holds(cells, k) for k in range(1, n))

    # Kitaev 1-form toric/CSS code: qubits on edges, X checks at vertices,
    # Z checks on square faces. H_X=d_1 and H_Z=d_2^T.
    edge_qubits = counts[1]
    edge_code_k = edge_qubits - ranks[1] - ranks[2]

    # Dual 2-form CSS placement: qubits on square faces, X checks from edges,
    # X checks from edges and Z checks from 3-cells. H_X=d_2 and H_Z=d_3^T.
    face_qubits = counts[2]
    face_code_k = face_qubits - ranks[2] - ranks[3]
    h2_two_skeleton = counts[2] - ranks[2]
    h2_full_three_skeleton = counts[2] - ranks[2] - ranks[3]

    expected_counts = {0: 64, 1: 192, 2: 240, 3: 160, 4: 60, 5: 12, 6: 1}
    expected_ranks = {1: 63, 2: 129, 3: 111, 4: 49, 5: 11, 6: 1}
    exact = (counts == expected_counts and ranks == expected_ranks and chain_ok
             and edge_code_k == 0 and face_code_k == 0
             and h2_two_skeleton == 111 and h2_full_three_skeleton == 0)
    return {
        "audit": "q6-kitaev-cubical-css-v0.1",
        "field": "F_2",
        "cell_counts": {str(k): v for k, v in counts.items()},
        "boundary_ranks": {str(k): v for k, v in ranks.items()},
        "chain_complex_identities": chain_ok,
        "edge_qubit_kitaev_css": {
            "qubits": edge_qubits, "rank_X_checks": ranks[1],
            "rank_Z_checks": ranks[2], "encoded_qubits": edge_code_k
        },
        "face_qubit_dual_css": {
            "qubits": face_qubits, "rank_X_checks": ranks[2],
            "rank_Z_checks": ranks[3], "encoded_qubits": face_code_k
        },
        "homology": {
            "H1_of_two_skeleton": edge_code_k,
            "H2_of_two_skeleton": h2_two_skeleton,
            "H2_after_3_cells_are_attached": h2_full_three_skeleton
        },
        "status": "EXACT_CERTIFICATE" if exact else "FAIL",
        "interpretation": [
            "The edge-qubit Kitaev CSS code on the full Q6 cubical 2-skeleton encodes zero qubits.",
            "The 111-dimensional H2 of the 2-skeleton is killed by the rank-111 3-cell boundary map.",
            "The face-qubit dual CSS code on the full 3-skeleton also encodes zero qubits.",
            "The 64-dimensional vertex Hilbert space C[Q6] is not this edge- or face-qubit code space.",
            "A nontrivial memory requires a specified boundary/relative-homology construction or a different cell complex.",
        ],
    }

if __name__ == "__main__":
    import json
    result = audit()
    print(json.dumps(result, indent=2, sort_keys=True))
    if result["status"] != "EXACT_CERTIFICATE":
        raise SystemExit("Q6 cubical CSS audit failed")
