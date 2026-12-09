"""Exact algebraic kernel/block-norm screen at a rational Case-3 parameter pair.

Unlike the SVD screen, this module builds the phase-cycle matrix over
Q(sqrt(2),sqrt(3)), specializes s_C,s_D to exact rationals, and computes
its nullspace by exact algebraic-field elimination.  It certifies the
rank-15 unit-phase criterion at the stated sample only; it is not a
global parameter-space nonexistence proof.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix

from scripts.audit_vesica_jitterbug_case3_panel_lift import (
    NORMAL_NODE,
    PANEL_LABELS,
    panel_incidence,
)
from scripts.audit_vesica_jitterbug_case3_phase_cycle_reduction import (
    PANEL_LIST,
    PANEL_INDEX,
    fundamental_cycle_matrix,
)

SQRT2 = sp.sqrt(2)
SQRT3 = sp.sqrt(3)
# A primitive element for Q(sqrt(2),sqrt(3)).
ALGEBRAIC_FIELD = QQ.algebraic_field(SQRT2 + SQRT3)


def _four_bar_nodes(parameter: sp.Expr):
    """Exact A,B,C(parameter),D(parameter) normals."""
    z = parameter
    a = sp.Matrix([0, 0, 1])
    b = sp.Matrix([2 * SQRT2 / 3, 0, sp.Rational(1, 3)])
    c = sp.Matrix([
        2 * SQRT2 * (1 - z**2) / (3 * (1 + z**2)),
        4 * SQRT2 * z / (3 * (1 + z**2)),
        sp.Rational(1, 3),
    ])
    d = sp.Matrix([
        4 * SQRT2 / (z**2 + 9),
        4 * SQRT2 * z / (z**2 + 9),
        (z**2 - 7) / (z**2 + 9),
    ])
    return a, b, c, d


def _exact_geometry(sc, sd):
    """Build and validate parameter-dependent exact frames once."""
    a, b, c, d = _four_bar_nodes(sc)
    _a, _b, e, f = _four_bar_nodes(sd)
    nodes = dict(zip(("A", "B", "C", "D", "E", "F"), (a, b, c, d, e, f)))
    reference_node = {"A": "B", "B": "A", "C": "A",
                      "D": "B", "E": "A", "F": "B"}

    frames = {}
    for panel in PANEL_LIST:
        label = PANEL_LABELS[panel]
        node_name = NORMAL_NODE[label]
        n = nodes[node_name]
        reference = nodes[reference_node[node_name]]
        u = sp.simplify(
            (reference - sp.Rational(1, 3) * n) / (2 * SQRT2 / 3)
        )
        v = sp.simplify(n.cross(u))
        # Exact identities, not floating-point tolerances.
        if sp.simplify(n.dot(n) - 1) != 0:
            raise ArithmeticError(f"normal {node_name} is not exactly unit")
        if sp.simplify(n.dot(u)) != 0 or sp.simplify(n.dot(v)) != 0:
            raise ArithmeticError(f"panel frame for {label} is not tangent")
        if sp.simplify(u.dot(u) - 1) != 0 or sp.simplify(v.dot(v) - 1) != 0:
            raise ArithmeticError(f"panel frame for {label} is not unit")
        if sp.simplify(u.dot(v)) != 0:
            raise ArithmeticError(f"panel frame for {label} is not orthogonal")
        frames[panel] = (u, v)

    edges, incident = panel_incidence()
    cycles = fundamental_cycle_matrix()
    return frames, edges, incident, cycles


def exact_phase_cycle_matrix(s_c, s_d, chirality, *, _geometry=None):
    """Build the exact 15x16 phase matrix over Q(sqrt(2),sqrt(3)).

    Parameters are exact SymPy rationals (or rational-compatible values).
    Rows follow the same fundamental cycle and coordinate ordering as the
    floating-point implementation.
    """
    sc = sp.Rational(s_c)
    sd = sp.Rational(s_d)
    if sc <= 0 or sd <= 0:
        raise ValueError("s_C and s_D must be positive")
    signs = tuple(int(value) for value in chirality)
    if len(signs) != 8 or any(value not in (-1, 1) for value in signs):
        raise ValueError("chirality must contain eight signs in {-1,+1}")

    if _geometry is None:
        _geometry = _exact_geometry(sc, sd)
    frames, edges, incident, cycles = _geometry

    matrix = sp.zeros(15, 16)

    for edge_index, edge in enumerate(edges):
        p, q = edge
        k_p = incident[p].index(edge)
        k_q = incident[q].index(edge)
        edge_map = sp.zeros(3, 16)
        for panel, local_index, orientation in ((p, k_p, 1), (q, k_q, -1)):
            u, v = frames[panel]
            sigma = signs[PANEL_INDEX[panel]]
            if local_index == 0:
                coeff_cos, coeff_sin = u, v
            elif local_index == 1:
                coeff_cos = -sp.Rational(1, 2) * u + sigma * SQRT3 / 2 * v
                coeff_sin = -sp.Rational(1, 2) * v - sigma * SQRT3 / 2 * u
            else:
                coeff_cos = -sp.Rational(1, 2) * u - sigma * SQRT3 / 2 * v
                coeff_sin = -sp.Rational(1, 2) * v + sigma * SQRT3 / 2 * u
            local_map = coeff_cos.row_join(coeff_sin)
            column = 2 * PANEL_INDEX[panel]
            edge_map[:, column:column + 2] += orientation * local_map

        for cycle_index in range(5):
            cycle_sign = int(cycles[cycle_index, edge_index])
            if cycle_sign:
                matrix[3 * cycle_index:3 * cycle_index + 3, :] += (
                    cycle_sign * edge_map
                )

    return matrix


def _domain_matrix(matrix, cache):
    """Convert exact entries to the algebraic field, caching conversions."""
    rows = []
    for i in range(matrix.rows):
        row = []
        for j in range(matrix.cols):
            value = matrix[i, j]
            if value not in cache:
                cache[value] = ALGEBRAIC_FIELD.from_sympy(value)
            row.append(cache[value])
        rows.append(row)
    return DomainMatrix(rows, matrix.shape, ALGEBRAIC_FIELD)


def exact_kernel_block_norms(matrix, *, conversion_cache=None):
    """Return exact rank and exact block-norm equality for a 15x16 matrix."""
    if matrix.shape != (15, 16):
        raise ValueError("phase-cycle matrix must have shape (15,16)")
    cache = {} if conversion_cache is None else conversion_cache
    domain_matrix = _domain_matrix(matrix, cache)
    nullspace = domain_matrix.nullspace()
    kernel_dimension = nullspace.shape[0]
    rank = 16 - kernel_dimension
    if rank != 15:
        return {
            "rank": rank,
            "kernel_dimension": kernel_dimension,
            "equal_nonzero_block_norms": None,
        }

    generator = nullspace.to_list()[0]
    block_norms = [
        generator[2 * i] ** 2 + generator[2 * i + 1] ** 2
        for i in range(8)
    ]
    equal = (
        block_norms[0] != ALGEBRAIC_FIELD.zero
        and all(value == block_norms[0] for value in block_norms[1:])
    )
    return {
        "rank": rank,
        "kernel_dimension": 1,
        "equal_nonzero_block_norms": bool(equal),
    }


def exact_sample_screen(s_c="1/2", s_d="1/3"):
    """Exactly screen all 256 chiralities at one rational parameter pair."""
    sc = sp.Rational(s_c)
    sd = sp.Rational(s_d)
    cache = {}
    rank_distribution = {}
    compatible_patterns = []
    lower_rank_patterns = []
    geometry = _exact_geometry(sc, sd)
    for pattern in itertools.product((-1, 1), repeat=8):
        matrix = exact_phase_cycle_matrix(sc, sd, pattern, _geometry=geometry)
        result = exact_kernel_block_norms(matrix, conversion_cache=cache)
        rank = result["rank"]
        rank_distribution[str(rank)] = rank_distribution.get(str(rank), 0) + 1
        if rank == 15 and result["equal_nonzero_block_norms"]:
            compatible_patterns.append("".join("+" if x > 0 else "-" for x in pattern))
        elif rank < 15:
            lower_rank_patterns.append("".join("+" if x > 0 else "-" for x in pattern))

    return {
        "status": "PASS",
        "parameter_pair": {"s_C": str(sc), "s_D": str(sd)},
        "coefficient_field": "Q(sqrt(2),sqrt(3))",
        "chirality_patterns_checked": 256,
        "rank_distribution": rank_distribution,
        "rank15_patterns_with_equal_nonzero_block_norms": compatible_patterns,
        "rank_below_15_patterns_deferred": lower_rank_patterns,
        "exact_conclusion_at_sample": (
            "NO_RANK15_UNIT_PHASE_SOLUTION_AT_THIS_PARAMETER_PAIR"
            if not compatible_patterns and not lower_rank_patterns
            else "SAMPLE_REQUIRES_FURTHER_ANALYSIS"
        ),
        "algebra": (
            "All 15x16 matrices, nullspaces, and eight squared block norms "
            "were computed exactly in Q(sqrt(2),sqrt(3)); no SVD or tolerance "
            "was used."
        ),
        "epistemic_status": (
            "EXACT_ALGEBRAIC_SAMPLE_CERTIFICATE_ONLY; "
            "GLOBAL_REAL_FEASIBILITY_REMAINS_OPEN"
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--s-c", default="1/2")
    parser.add_argument("--s-d", default="1/3")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = exact_sample_screen(args.s_c, args.s_d)
    rendered = json.dumps(report, indent=2)
    print(rendered)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    if report["status"] != "PASS":
        raise SystemExit("exact Case-3 sample screen failed")


if __name__ == "__main__":
    main()
