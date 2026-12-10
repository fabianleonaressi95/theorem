#!/usr/bin/env python3
"""Generate and exactly audit Q6 incidence, Hodge, and T6 Lefschetz matrices.

Requires Python >=3.10 and SymPy. The script is both the generator and the
machine-checkable certificate producer. All matrix arithmetic is over Z/Q.
"""
from __future__ import annotations
import argparse
import csv
import json
from itertools import combinations
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "q6_adiprasito"


def write_csv(path: Path, matrix: sp.Matrix) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as stream:
        csv.writer(stream).writerows(matrix.tolist())


def read_csv(path: Path) -> sp.Matrix:
    with path.open(newline="") as stream:
        return sp.Matrix([[int(value) for value in row] for row in csv.reader(stream)])


def build_cubical():
    """Return coboundaries C^0->C^1->C^2->C^3 for the 6-cube."""
    vertices = range(64)
    edges = [(v, i) for v in vertices for i in range(6) if not (v >> i) & 1]
    faces = [(v, i, j) for v in vertices for i, j in combinations(range(6), 2)
             if not ((v >> i) & 1) and not ((v >> j) & 1)]
    cubes = [(v, i, j, k) for v in vertices for i, j, k in combinations(range(6), 3)
             if not ((v >> i) & 1) and not ((v >> j) & 1) and not ((v >> k) & 1)]
    edge_index = {cell: n for n, cell in enumerate(edges)}
    face_index = {cell: n for n, cell in enumerate(faces)}

    D0 = sp.zeros(len(edges), 64)
    for row, (v, i) in enumerate(edges):
        D0[row, v] = -1
        D0[row, v | (1 << i)] = 1

    D1 = sp.zeros(len(faces), len(edges))
    for row, (v, i, j) in enumerate(faces):
        D1[row, edge_index[(v | (1 << i), j)]] += 1
        D1[row, edge_index[(v, j)]] -= 1
        D1[row, edge_index[(v | (1 << j), i)]] -= 1
        D1[row, edge_index[(v, i)]] += 1

    D2 = sp.zeros(len(cubes), len(faces))
    for row, (v, i, j, k) in enumerate(cubes):
        for position, axis in enumerate((i, j, k)):
            remaining = tuple(sorted(x for x in (i, j, k) if x != axis))
            sign = 1 if position % 2 == 0 else -1
            D2[row, face_index[(v | (1 << axis), *remaining)]] += sign
            D2[row, face_index[(v, *remaining)]] -= sign
    return D0, D1, D2


def wedge(left, right):
    """Exterior product of basis index lists: sorted list and Koszul sign."""
    if set(left) & set(right):
        return (), 0
    inversions = sum(x > y for x in left for y in right)
    return tuple(sorted(left + right)), (-1 if inversions % 2 else 1)


def lef_matrix(degree: int) -> sp.Matrix:
    """Matrix of L^(3-k): H^k(T^6)->H^(6-k)(T^6), L=omega wedge."""
    # Match the committed basis convention: increasing six-bit mask, not
    # lexicographic tuple order. Each subset is still internally increasing.
    source = sorted(combinations(range(6), degree),
                    key=lambda subset: sum(1 << i for i in subset))
    target = sorted(combinations(range(6), 6-degree),
                    key=lambda subset: sum(1 << i for i in subset))
    target_index = {basis: n for n, basis in enumerate(target)}
    omega_terms = ((0, 1), (2, 3), (4, 5))
    matrix = sp.zeros(len(target), len(source))
    for column, basis in enumerate(source):
        state = {basis: 1}
        for _ in range(3-degree):
            next_state = {}
            for monomial, coefficient in state.items():
                for term in omega_terms:
                    product, sign = wedge(monomial, term)
                    if product:
                        next_state[product] = next_state.get(product, 0) + coefficient * sign
            state = next_state
        for monomial, coefficient in state.items():
            matrix[target_index[monomial], column] = coefficient
    return matrix


def build_matrices():
    D0, D1, D2 = build_cubical()
    matrices = {
        "D0_192x64.csv": D0,
        "D1_240x192.csv": D1,
        "D2_160x240.csv": D2,
        "Delta0_64x64.csv": D0.T * D0,
        "Delta1_192x192.csv": D0 * D0.T + D1.T * D1,
        "Delta2_skeleton_240x240.csv": D1 * D1.T,
        "Delta2_full_240x240.csv": D1 * D1.T + D2.T * D2,
    }
    for degree in range(4):
        matrices[f"torus_L{3-degree}_H{degree}_to_H{6-degree}.csv"] = lef_matrix(degree)
    return (D0, D1, D2), matrices


def audit(D0, D1, D2):
    assert (D0.shape, D1.shape, D2.shape) == ((192, 64), (240, 192), (160, 240))
    assert D1 * D0 == sp.zeros(240, 64)
    assert D2 * D1 == sp.zeros(160, 192)
    ranks = [D0.rank(), D1.rank(), D2.rank()]
    assert ranks == [63, 129, 111], ranks
    assert D1.rows - D1.rank() == 111
    assert D2.rows - D2.rank() == 49
    lef = []
    expected = [(1, 1, 6), (6, 6, 64), (15, 15, -2), (20, 20, 1)]
    for degree, (rows, cols, determinant) in enumerate(expected):
        matrix = lef_matrix(degree)
        rank = matrix.rank()
        det = int(matrix.det())
        assert matrix.shape == (rows, cols)
        assert rank == rows == cols
        assert det == determinant, (degree, det, determinant)
        lef.append({"degree": degree, "source_dimension": cols,
                    "target_dimension": rows, "rank": rank, "determinant": det})
    return {
        "status": "EXACT_CERTIFICATE",
        "cochain_dimensions": [64, 192, 240, 160],
        "coboundary_shapes": [[192, 64], [240, 192], [160, 240]],
        "coboundary_ranks": ranks,
        "identities": ["D1*D0=0", "D2*D1=0"],
        "betti_2_skeleton": [1, 0, 111],
        "c3_cokernel_dimension_before_higher_coboundaries": 49,
        "torus_lefschetz": lef,
        "hodge_matrices": [
            "Delta0=D0.T*D0",
            "Delta1=D0*D0.T+D1.T*D1",
            "Delta2_skeleton=D1*D1.T",
            "Delta2_full=D1*D1.T+D2.T*D2"
        ]
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true",
                        help="compare every committed CSV with freshly generated exact matrices")
    args = parser.parse_args()
    (D0, D1, D2), matrices = build_matrices()
    certificate = audit(D0, D1, D2)

    if args.check:
        # The incidence and Lefschetz CSVs are versioned source data.
        # Hodge CSVs and exact_certificate.json are generated CI artifacts.
        committed_names = [
            "D0_192x64.csv", "D1_240x192.csv", "D2_160x240.csv",
            *[f"torus_L{3-k}_H{k}_to_H{6-k}.csv" for k in range(4)],
        ]
        for name in committed_names:
            stored = read_csv(OUT / name)
            assert stored == matrices[name], f"CSV mismatch: {name}"
    else:
        for name, matrix in matrices.items():
            write_csv(OUT / name, matrix)
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "exact_certificate.json").write_text(
            json.dumps(certificate, indent=2) + "\\n", encoding="utf-8"
        )
    print("PASS: exact cubical identities/ranks, Hodge matrices, and T6 Lefschetz determinants")


if __name__ == "__main__":
    main()
