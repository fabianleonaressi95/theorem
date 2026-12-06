#!/usr/bin/env python3
"""Generate exact incidence data for the 2-skeleton of the 6-cube.

Run from any working directory with: python scripts/generate_matrices.py
"""
from __future__ import annotations

import csv
import hashlib
import json
from fractions import Fraction
from itertools import product
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / "data" / "q6"
DIM = 6


def vertex_label(v: tuple[int, ...]) -> str:
    return "".join(map(str, v))


def build_incidence_data() -> dict[str, Any]:
    vertices = list(product((0, 1), repeat=DIM))
    vertex_index = {v: i for i, v in enumerate(vertices)}

    edges: list[dict[str, Any]] = []
    edge_index: dict[tuple[tuple[int, ...], int], int] = {}
    for direction in range(DIM):
        for base in vertices:
            if base[direction] == 0:
                head = list(base)
                head[direction] = 1
                edge_index[(base, direction)] = len(edges)
                edges.append({
                    "index": len(edges), "tail": base,
                    "head": tuple(head), "direction": direction,
                })

    D0 = [[0 for _ in vertices] for _ in edges]
    for edge in edges:
        D0[edge["index"]][vertex_index[edge["tail"]]] = -1
        D0[edge["index"]][vertex_index[edge["head"]]] = 1

    faces: list[dict[str, Any]] = []
    D1: list[list[int]] = []
    for i in range(DIM):
        for j in range(i + 1, DIM):
            for base in vertices:
                if base[i] != 0 or base[j] != 0:
                    continue
                base_j1 = list(base)
                base_j1[j] = 1
                base_i1 = list(base)
                base_i1[i] = 1

                # Boundary of e_i wedge e_j:
                # +e_i|_{x_j=0} +e_j|_{x_i=1}
                # -e_i|_{x_j=1} -e_j|_{x_i=0}.
                boundary_edges = (
                    edge_index[(base, i)],
                    edge_index[(tuple(base_i1), j)],
                    edge_index[(tuple(base_j1), i)],
                    edge_index[(base, j)],
                )
                row = [0 for _ in edges]
                for edge_id, coefficient in zip(boundary_edges, (1, 1, -1, -1)):
                    row[edge_id] = coefficient

                faces.append({
                    "index": len(faces), "base": base,
                    "direction_i": i, "direction_j": j,
                    "boundary_edges": boundary_edges,
                    "boundary_coefficients": (1, 1, -1, -1),
                })
                D1.append(row)

    return {"vertices": vertices, "edges": edges, "faces": faces, "D0": D0, "D1": D1}


def rank_over_q(matrix: list[list[int]]) -> int:
    """Exact Gaussian elimination over Q; no floating-point arithmetic."""
    if not matrix:
        return 0
    a = [[Fraction(value) for value in row] for row in matrix]
    nrows, ncols = len(a), len(a[0])
    pivot_row = 0
    for col in range(ncols):
        pivot = next((r for r in range(pivot_row, nrows) if a[r][col]), None)
        if pivot is None:
            continue
        if pivot != pivot_row:
            a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        pivot_value = a[pivot_row][col]
        for c in range(col, ncols):
            a[pivot_row][c] /= pivot_value
        for r in range(pivot_row + 1, nrows):
            factor = a[r][col]
            if factor:
                for c in range(col, ncols):
                    a[r][c] -= factor * a[pivot_row][c]
        pivot_row += 1
        if pivot_row == nrows:
            break
    return pivot_row


def multiply_is_zero(left: list[list[int]], right: list[list[int]]) -> bool:
    if not left:
        return True
    if len(left[0]) != len(right):
        raise ValueError("Incompatible matrix dimensions")
    ncols = len(right[0]) if right else 0
    return all(
        sum(row[k] * right[k][j] for k in range(len(right))) == 0
        for row in left for j in range(ncols)
    )


def _write_matrix(path: Path, matrix: list[list[int]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        csv.writer(stream, lineterminator="\n").writerows(matrix)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_artifacts(output_dir: Path = DEFAULT_OUTPUT,
                    data: dict[str, Any] | None = None) -> dict[str, Any]:
    data = data or build_incidence_data()
    output_dir.mkdir(parents=True, exist_ok=True)
    vertices, edges, faces = data["vertices"], data["edges"], data["faces"]
    D0, D1 = data["D0"], data["D1"]

    _write_matrix(output_dir / "D0.csv", D0)
    _write_matrix(output_dir / "D1.csv", D1)

    with (output_dir / "vertices.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["index", "bits"])
        for index, vertex in enumerate(vertices):
            writer.writerow([index, vertex_label(vertex)])

    with (output_dir / "edges.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["index", "tail_vertex", "head_vertex", "direction"])
        for edge in edges:
            writer.writerow([edge["index"], vertex_label(edge["tail"]),
                             vertex_label(edge["head"]), edge["direction"]])

    with (output_dir / "faces.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow([
            "index", "base_vertex", "direction_i", "direction_j",
            "edge_i_at_j0", "coeff_i_at_j0", "edge_j_at_i1", "coeff_j_at_i1",
            "edge_i_at_j1", "coeff_i_at_j1", "edge_j_at_i0", "coeff_j_at_i0",
        ])
        for face in faces:
            e0, e1, e2, e3 = face["boundary_edges"]
            c0, c1, c2, c3 = face["boundary_coefficients"]
            writer.writerow([face["index"], vertex_label(face["base"]),
                             face["direction_i"], face["direction_j"],
                             e0, c0, e1, c1, e2, c2, e3, c3])

    rank_D0, rank_D1 = rank_over_q(D0), rank_over_q(D1)
    chain_identity = multiply_is_zero(D1, D0)
    if (len(vertices), len(edges), len(faces)) != (64, 192, 240):
        raise AssertionError("Unexpected Q6 2-skeleton cell counts")
    if not chain_identity:
        raise AssertionError("D1 @ D0 is not zero")
    if (rank_D0, rank_D1) != (63, 129):
        raise AssertionError(f"Unexpected exact ranks: {(rank_D0, rank_D1)}")

    csv_names = ["D0.csv", "D1.csv", "vertices.csv", "edges.csv", "faces.csv"]
    manifest = {
        "complex": "2-skeleton of the standard 6-dimensional cube",
        "ambient_cube_dimension": DIM,
        "cell_counts_2_skeleton": {"vertices": 64, "edges": 192, "square_faces": 240},
        "matrix_convention": {
            "D0": "edge rows, vertex columns; transpose of the edge boundary matrix",
            "D1": "square-face rows, edge columns; transpose of the square boundary matrix",
            "edge_orientation": "positive coordinate direction, bit 0 to bit 1",
            "square_orientation": "ordered coordinate pair (i,j), i<j",
            "square_boundary": "+e_i|x_j=0 +e_j|x_i=1 -e_i|x_j=1 -e_j|x_i=0",
            "matrix_csv_headers": "none; integer entries only",
        },
        "exact_validation": {
            "D0_shape": [192, 64], "D1_shape": [240, 192],
            "entries_in": [-1, 0, 1], "D1_D0_zero": chain_identity,
            "rank_over_Q_D0": rank_D0, "rank_over_Q_D1": rank_D1,
            "betti_numbers_2_skeleton": [1, 0, 111],
            "euler_characteristic_2_skeleton": 112,
        },
        "full_6_cube_cell_counts_by_dimension": [64, 192, 240, 160, 60, 12, 1],
        "full_6_cube_euler_characteristic": 1,
        "sha256": {name: _sha256(output_dir / name) for name in csv_names},
    }
    (output_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return manifest


def main() -> None:
    manifest = write_artifacts()
    print(json.dumps(manifest["exact_validation"], indent=2, sort_keys=True))
    print("Generated:", ", ".join(sorted(p.name for p in DEFAULT_OUTPUT.iterdir()
                                        if p.is_file())))


if __name__ == "__main__":
    main()
