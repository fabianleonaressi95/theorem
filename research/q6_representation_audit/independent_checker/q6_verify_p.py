#!/usr/bin/env python3
"""Independent, dependency-free verifier for a Q6-REP-001 GF(2) intertwiner.

The archived GAP matrix is parsed as data; no GAP or Webb reps.g code is used.
Generator matrices are supplied separately in JSON.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

TOKEN = re.compile(r"Z\(2\)\s*\^\s*0|0\s*\*\s*Z\(2\)")


def parse_gap_matrix(path: Path) -> list[list[int]]:
    raw = path.read_text(encoding="utf-8")
    if not re.search(r"\bQ6_P\s*:=\s*\[", raw) or not re.search(r"\]\s*;;\s*$", raw):
        raise ValueError("input is not a complete Q6_P GAP assignment")
    tokens = TOKEN.findall(raw)
    if len(tokens) != 36 * 36:
        raise ValueError(f"expected 1296 GF(2) entries, found {len(tokens)}")
    bits = [1 if "^" in t else 0 for t in tokens]
    return [bits[i:i + 36] for i in range(0, len(bits), 36)]


def rank_gf2(a: list[list[int]]) -> int:
    if not a:
        return 0
    m = [row[:] for row in a]
    rows, cols = len(m), len(m[0])
    if any(len(row) != cols for row in m):
        raise ValueError("ragged matrix")
    r = 0
    for c in range(cols):
        pivot = next((i for i in range(r, rows) if m[i][c]), None)
        if pivot is None:
            continue
        m[r], m[pivot] = m[pivot], m[r]
        for i in range(rows):
            if i != r and m[i][c]:
                m[i] = [x ^ y for x, y in zip(m[i], m[r])]
        r += 1
        if r == rows:
            break
    return r


def mm_gf2(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    if not a or not b or len(a[0]) != len(b):
        raise ValueError("incompatible matrix dimensions")
    bt = list(zip(*b))
    return [[sum(x & y for x, y in zip(row, col)) & 1 for col in bt] for row in a]


def load_generators(path: Path):
    obj = json.loads(path.read_text(encoding="utf-8"))
    names, rw, ru = obj.get("generator_names"), obj.get("rho_W"), obj.get("rho_U")
    if not isinstance(names, list) or not isinstance(rw, list) or not isinstance(ru, list):
        raise ValueError("JSON requires generator_names, rho_W, and rho_U arrays")
    if not names or len(names) != len(rw) or len(names) != len(ru):
        raise ValueError("generator arrays must be nonempty and have matching lengths")
    for label, reps in (("rho_W", rw), ("rho_U", ru)):
        for i, mat in enumerate(reps):
            if len(mat) != 36 or any(not isinstance(row, list) or len(row) != 36 for row in mat):
                raise ValueError(f"{label}[{i}] must be 36x36")
            if any(type(x) is not int or x not in (0, 1) for row in mat for x in row):
                raise ValueError(f"{label}[{i}] entries must be integer 0 or 1")
    return names, rw, ru


def verify(matrix_path: Path, generators_path: Path) -> dict:
    p = parse_gap_matrix(matrix_path)
    names, rho_w, rho_u = load_generators(generators_path)
    rank = rank_gf2(p)
    equations = []
    for name, w, u in zip(names, rho_w, rho_u):
        equations.append({"generator": name, "holds": mm_gf2(w, p) == mm_gf2(p, u)})
    passed = rank == 36 and all(x["holds"] for x in equations)
    return {
        "schema": "Q6-REP-001-independent-check-v1",
        "status": "PASS" if passed else "FAIL",
        "field": "GF(2)",
        "matrix_shape": [36, 36],
        "matrix_rank": rank,
        "matrix_sha256": hashlib.sha256(matrix_path.read_bytes()).hexdigest(),
        "generators_sha256": hashlib.sha256(generators_path.read_bytes()).hexdigest(),
        "generator_count": len(names),
        "intertwining_equations": equations,
        "equation_convention": "row vectors: rho_W(g) * P = P * rho_U(g)",
        "claim": "P is an invertible intertwiner for the supplied generator matrices" if passed else "the supplied certificate checks did not all pass",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--matrix", type=Path, required=True, help="archived Q6_P GAP matrix file")
    ap.add_argument("--generators", type=Path, required=True, help="independent generator-matrix JSON")
    ap.add_argument("--output", type=Path, help="write JSON report here (default: stdout)")
    args = ap.parse_args()
    try:
        report = verify(args.matrix, args.generators)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        report = {"schema": "Q6-REP-001-independent-check-v1", "status": "INCOMPLETE", "error": str(exc)}
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        sys.stdout.write(rendered)
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
