#!/usr/bin/env python3
"""Exact verifier for a source-derived relative augmentation square.

This program verifies supplied matrices. It DOES NOT construct Adiprasito's
relative restriction map, choose bases, or certify that supplied matrices
come from the source definitions. A zero defect is meaningful only after the
four matrices have been independently derived from those definitions.

Input JSON schema:
{
  "coefficient_field": "Q",
  "basis_provenance": "...",
  "maps": {"R0": [[...]], "CII": [[...]], "T": [[...]], "R1": [[...]]},
  "target_is_identified_cone_II_summand": true
}
Entries are integers or rational strings such as "-3/5".
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from sympy import Matrix, Rational, zeros


MAP_NAMES = ("R0", "CII", "T", "R1")


def as_matrix(value, name):
    if not isinstance(value, list):
        raise ValueError(f"{name} must be a list of rows")
    if not value:
        return Matrix.zeros(0, 0)
    if not all(isinstance(row, list) for row in value):
        raise ValueError(f"{name} must be a rectangular list of rows")
    width = len(value[0])
    if any(len(row) != width for row in value):
        raise ValueError(f"{name} has ragged rows")
    return Matrix([[Rational(entry) for entry in row] for row in value])


def require_shape(matrix, rows, cols, name):
    if matrix.shape != (rows, cols):
        raise ValueError(
            f"{name} has shape {matrix.shape}; expected {(rows, cols)}"
        )


def verify(payload):
    if payload.get("coefficient_field") != "Q":
        raise ValueError('coefficient_field must be exactly "Q"')
    provenance = payload.get("basis_provenance", "")
    if not isinstance(provenance, str) or not provenance.strip():
        raise ValueError("basis_provenance must identify the independently derived bases")

    maps = payload.get("maps")
    if not isinstance(maps, dict) or any(name not in maps for name in MAP_NAMES):
        raise ValueError(f"maps must contain {', '.join(MAP_NAMES)}")

    R0, CII, T, R1 = (as_matrix(maps[name], name) for name in MAP_NAMES)
    # B0 --R0--> C0, B0 --CII--> B1, C0 --T--> C1, B1 --R1--> C1.
    b0, c0 = R0.cols, R0.rows
    b1, c1 = CII.rows, R1.rows
    require_shape(CII, b1, b0, "CII")
    require_shape(T, c1, c0, "T")
    require_shape(R1, c1, b1, "R1")

    defect = T * R0 - R1 * CII
    target_rank = CII.rank()
    target_is_summand = payload.get("target_is_identified_cone_II_summand") is True
    onto_target = target_rank == b1

    result = {
        "coefficient_field": "Q",
        "basis_provenance": provenance,
        "dimensions": {"B0": b0, "B1": b1, "C0": c0, "C1": c1},
        "matrix_shapes": {
            "R0": list(R0.shape), "CII": list(CII.shape),
            "T": list(T.shape), "R1": list(R1.shape),
        },
        "augmentation_defect_shape": list(defect.shape),
        "augmentation_defect_rank": int(defect.rank()),
        "augmentation_square_exact": defect == zeros(*defect.shape),
        "CII_rank": int(target_rank),
        "CII_surjective_onto_declared_B1": onto_target,
        "B1_declared_as_identified_Cone_II_summand": target_is_summand,
        "image_transport_conclusion_licensed": bool(
            defect == zeros(*defect.shape) and onto_target and target_is_summand
        ),
        "status": "EXACT_MATRIX_IDENTITY_ONLY",
        "scope_warning": (
            "This verifies only the supplied matrices. It does not prove that "
            "their bases/maps are the source-defined relative augmentation, "
            "nor that the relative target is the required Hall-Laman module."
        ),
    }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON file containing exact rational matrices")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        result = verify(payload)
    except (OSError, json.JSONDecodeError, ValueError, TypeError) as exc:
        print(f"AUDIT INPUT ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["augmentation_square_exact"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
