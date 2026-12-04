"""Exact symbolic rank-15 kernel equations for one Case-3 chirality chart.

The matrix is formed over Q(sqrt(2),sqrt(3))(s_C,s_D).  Its null vector is
computed in the rational-function field, not by SVD or parameter sampling.
This first symbolic chart is deliberately one chirality pattern: extending
the certificate to all 256 patterns and resolving rank-drop loci remain
separate tasks.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import sympy as sp
from sympy.polys.matrices import DomainMatrix

from scripts import audit_vesica_jitterbug_case3_exact_kernel_sample as exact


def symbolic_phase_cycle_matrix(s_c, s_d, chirality):
    """Build the same 15x16 phase matrix over the rational-function field."""
    signs = tuple(int(value) for value in chirality)
    if len(signs) != 8 or any(value not in (-1, 1) for value in signs):
        raise ValueError("chirality must contain eight signs in {-1,+1}")

    frames, edges, incident, cycles = exact._exact_geometry(s_c, s_d)
    matrix = sp.zeros(15, 16)

    for edge_index, edge in enumerate(edges):
        p, q = edge
        k_p = incident[p].index(edge)
        k_q = incident[q].index(edge)
        edge_map = sp.zeros(3, 16)
        for panel, local_index, orientation in ((p, k_p, 1), (q, k_q, -1)):
            u, v = frames[panel]
            sigma = signs[exact.PANEL_INDEX[panel]]
            if local_index == 0:
                coeff_cos, coeff_sin = u, v
            elif local_index == 1:
                coeff_cos = -sp.Rational(1, 2) * u + sigma * exact.SQRT3 / 2 * v
                coeff_sin = -sp.Rational(1, 2) * v - sigma * exact.SQRT3 / 2 * u
            else:
                coeff_cos = -sp.Rational(1, 2) * u - sigma * exact.SQRT3 / 2 * v
                coeff_sin = -sp.Rational(1, 2) * v + sigma * exact.SQRT3 / 2 * u
            local_map = coeff_cos.row_join(coeff_sin)
            column = 2 * exact.PANEL_INDEX[panel]
            edge_map[:, column:column + 2] += orientation * local_map

        for cycle_index in range(5):
            cycle_sign = int(cycles[cycle_index, edge_index])
            if cycle_sign:
                matrix[3 * cycle_index:3 * cycle_index + 3, :] += (
                    cycle_sign * edge_map
                )
    return matrix


def symbolic_rank15_block_norm_equations(chirality):
    """Return seven exact rational-function compatibility equations."""
    s_c, s_d = sp.symbols("s_C s_D")
    matrix = symbolic_phase_cycle_matrix(s_c, s_d, chirality)
    field = exact.ALGEBRAIC_FIELD.frac_field(s_c, s_d)
    rows = [
        [field.from_sympy(sp.cancel(matrix[i, j])) for j in range(16)]
        for i in range(15)
    ]
    domain_matrix = DomainMatrix(rows, (15, 16), field)
    nullspace = domain_matrix.nullspace()
    kernel_dimension = nullspace.shape[0]
    rank = 16 - kernel_dimension
    if rank != 15:
        return {
            "rank": rank,
            "kernel_dimension": kernel_dimension,
            "equations": [],
            "status": "SYMBOLIC_CHART_RANK_NOT_15",
        }

    generator = nullspace.to_list()[0]
    norms = [
        generator[2 * p] ** 2 + generator[2 * p + 1] ** 2
        for p in range(8)
    ]
    equations = []
    for p in range(1, 8):
        difference = field.to_sympy(norms[p] - norms[0])
        numerator, denominator = sp.fraction(sp.cancel(difference))
        numerator = sp.factor(numerator)
        equations.append({
            "block_pair": [p, 0],
            "rational_function": sp.sstr(sp.cancel(difference)),
            "cleared_numerator": sp.sstr(numerator),
            "denominator": sp.sstr(denominator),
            "identically_zero": numerator == 0,
            "numerator_total_degree": (
                int(sp.Poly(numerator, s_c, s_d).total_degree())
                if numerator != 0 else -1
            ),
        })

    return {
        "rank": rank,
        "kernel_dimension": kernel_dimension,
        "coefficient_field": "Q(sqrt(2),sqrt(3))(s_C,s_D)",
        "chirality": "".join("+" if x > 0 else "-" for x in chirality),
        "kernel_generator": [sp.sstr(field.to_sympy(x)) for x in generator],
        "block_norms": [sp.sstr(field.to_sympy(x)) for x in norms],
        "equations": equations,
        "status": "EXACT_SYMBOLIC_RANK15_CHART",
        "epistemic_limit": (
            "One chirality chart only. The equations characterize feasibility "
            "on its rank-15 stratum; all other chirality patterns and every "
            "rank-drop stratum remain to be certified."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--chirality", default="-+-+-+-+",
        help="eight-character string using only '+' and '-'",
    )
    parser.add_argument("--output")
    args = parser.parse_args()
    signs = tuple(1 if char == "+" else -1 for char in args.chirality)
    if len(signs) != 8 or len(args.chirality) != 8 or any(
        char not in "+-" for char in args.chirality
    ):
        parser.error("--chirality must contain exactly eight '+'/'-' signs")
    report = symbolic_rank15_block_norm_equations(signs)
    rendered = json.dumps(report, indent=2)
    if args.output:
        from pathlib import Path
        Path(args.output).write_text(rendered + "\\n", encoding="utf-8")
    print(rendered)
    if report["status"] != "EXACT_SYMBOLIC_RANK15_CHART":
        raise SystemExit("symbolic Case-3 kernel chart is not rank 15")


if __name__ == "__main__":
    main()
