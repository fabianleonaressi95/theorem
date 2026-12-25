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


def _symbolic_geometry(sc, sd):
    """Build the same frames without repeated generic-expression simplification.

    The exact rational specialization is independently checked against
    exact._exact_geometry in the regression suite.  Here all operations stay
    in the rational-function field, so eager simplify() calls only expand
    and refactor expressions before DomainMatrix can use them.
    """
    a, b, c, d = exact._four_bar_nodes(sc)
    _a, _b, e, f = exact._four_bar_nodes(sd)
    nodes = dict(zip(("A", "B", "C", "D", "E", "F"), (a, b, c, d, e, f)))
    reference_node = {
        "A": "B", "B": "A", "C": "A",
        "D": "B", "E": "A", "F": "B",
    }

    frames = {}
    for panel in exact.PANEL_LIST:
        label = exact.PANEL_LABELS[panel]
        node_name = exact.NORMAL_NODE[label]
        normal = nodes[node_name]
        reference = nodes[reference_node[node_name]]
        tangent_u = (
            reference - sp.Rational(1, 3) * normal
        ) / (2 * exact.SQRT2 / 3)
        tangent_v = normal.cross(tangent_u)
        frames[panel] = (tangent_u, tangent_v)

    edges, incident = exact.panel_incidence()
    cycles = exact.fundamental_cycle_matrix()
    return frames, edges, incident, cycles


def symbolic_phase_cycle_matrix(s_c, s_d, chirality):
    """Build the same 15x16 phase matrix over the rational-function field."""
    signs = tuple(int(value) for value in chirality)
    if len(signs) != 8 or any(value not in (-1, 1) for value in signs):
        raise ValueError("chirality must contain eight signs in {-1,+1}")

    frames, edges, incident, cycles = _symbolic_geometry(s_c, s_d)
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
        [field.from_sympy(matrix[i, j]) for j in range(16)]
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

    # DomainMatrix returns a rational-function kernel vector.  A coordinate
    # that is identically 1 identifies a free column; deleting that column
    # gives a concrete 15x15 minor defining the open chart on which this
    # normalized generator is valid.
    free_columns = [
        j for j, value in enumerate(generator)
        if sp.cancel(field.to_sympy(value) - 1) == 0
    ]
    if not free_columns:
        raise ArithmeticError("could not identify the normalized free column")
    free_column = free_columns[0]
    minor_columns = [j for j in range(16) if j != free_column]
    # Compute the selected pivot minor in the same exact rational-function
    # DomainMatrix used for elimination.  SymPy's generic expression-level
    # determinant followed by factor() was the dominant runtime bottleneck.
    minor_domain = domain_matrix.extract(range(15), minor_columns)
    minor_determinant = minor_domain.det()
    chart_minor = field.to_sympy(minor_determinant)
    chart_numerator, chart_denominator = sp.fraction(chart_minor)
    chart_numerator = sp.cancel(chart_numerator)
    chart_denominator = sp.cancel(chart_denominator)
    if chart_numerator == 0:
        raise ArithmeticError("selected rank-15 chart minor vanished identically")

    norms = [
        generator[2 * p] ** 2 + generator[2 * p + 1] ** 2
        for p in range(8)
    ]
    equations = []
    for p in range(1, 8):
        difference = field.to_sympy(norms[p] - norms[0])
        numerator, denominator = sp.fraction(sp.cancel(difference))
        numerator = sp.cancel(numerator)
        equations.append({
            "block_pair": [p, 0],
            "rational_function": sp.sstr(sp.cancel(difference)),
            "cleared_numerator": sp.sstr(numerator),
            "denominator": sp.sstr(denominator),
            "validity_condition": (
                f"({sp.sstr(denominator)}) != 0"
            ),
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
        "rank15_chart": {
            "free_column_zero_based": free_column,
            "minor_columns_zero_based": minor_columns,
            "minor_determinant": sp.sstr(sp.cancel(chart_minor)),
            "minor_numerator": sp.sstr(chart_numerator),
            "minor_denominator": sp.sstr(chart_denominator),
            "validity_condition": (
                "minor_numerator(s_C,s_D) != 0 and "
                "minor_denominator(s_C,s_D) != 0"
            ),
            "geometric_parameter_domain": "s_C > 0 and s_D > 0",
            "interpretation": (
                "This is one rank-15 chart only. Its complement is not "
                "automatically a rank-drop locus; another maximal minor "
                "may be nonzero there."
            ),
        },
        "block_norm_equations_validity": (
            "The seven cleared numerators are equivalent to their rational "
            "block-norm equations only where each listed denominator is "
            "nonzero, and characterize equal nonzero block norms only "
            "on the displayed rank-15 chart."
        ),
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
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    if report["status"] != "EXACT_SYMBOLIC_RANK15_CHART":
        raise SystemExit("symbolic Case-3 kernel chart is not rank 15")


if __name__ == "__main__":
    main()
