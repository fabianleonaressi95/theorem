"""Build the exact polynomial Case-3 panel metric system.

Requires the optional dependency: pip install -e '.[symbolic]'.

The two spherical parameters are stereographic variables s_C,s_D. The 20
panel/joint-line coordinates are y=(8 panel offsets, 12 line parameters).
The script constructs the exact 44x20 incidence-nullspace map over
Q(sqrt(2)), verifies A*B=0 and the exact ranks, then clears a common
positive denominator from the 24 quadratic metric equations.

The resulting metric equations have coefficients in Q (the sqrt(2) terms
cancel in the Gram matrices), despite the normal and line-map coordinates
being defined over Q(sqrt(2)).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_case3_panel_lift import (
    NORMAL_NODE,
    PANEL_LABELS,
    panel_incidence,
)


def _encode_parameter_polynomial(sp, expression, s_c, s_d, sqrt2):
    polynomial = sp.Poly(sp.expand(expression), s_c, s_d, extension=sqrt2)
    encoded = []
    for (power_c, power_d), coefficient in polynomial.terms():
        if not coefficient.is_Rational:
            raise ValueError(
                "metric coefficient did not descend to Q: "
                f"{sp.sstr(coefficient)}"
            )
        encoded.append({
            "s_C_power": int(power_c),
            "s_D_power": int(power_d),
            "coefficient": sp.sstr(coefficient),
        })
    return encoded, polynomial.total_degree(), len(encoded)


def build_polynomial_system():
    """Return (JSON-safe report, exact SymPy equations, symbols)."""
    try:
        import sympy as sp
    except ImportError as exc:
        raise RuntimeError(
            "Install the optional symbolic dependency with "
            "pip install -e '.[symbolic]'"
        ) from exc

    s_c, s_d = sp.symbols("s_C s_D", positive=True, real=True)
    sqrt2 = sp.sqrt(2)

    def four_bar(s):
        a = sp.Matrix([0, 0, 1])
        b = sp.Matrix([2 * sqrt2 / 3, 0, sp.Rational(1, 3)])
        c = sp.Matrix([
            2 * sqrt2 * (1 - s**2) / (3 * (1 + s**2)),
            4 * sqrt2 * s / (3 * (1 + s**2)),
            sp.Rational(1, 3),
        ])
        d = sp.Matrix([
            4 * sqrt2 / (s**2 + 9),
            4 * sqrt2 * s / (s**2 + 9),
            (s**2 - 7) / (s**2 + 9),
        ])
        return a, b, c, d

    a, b, c, d = four_bar(s_c)
    _a, _b, e, f = four_bar(s_d)
    nodes = (a, b, c, d, e, f)
    node_names = ("A", "B", "C", "D", "E", "F")
    normal_by_panel = {
        panel: nodes[node_names.index(NORMAL_NODE[label])]
        for panel, label in PANEL_LABELS.items()
    }

    # Verify the spherical constraints exactly before using the normals.
    for node in nodes:
        if sp.simplify(node.dot(node) - 1) != 0:
            raise ValueError("rational normal is not exactly unit length")

    edges, incident = panel_incidence()
    for p, q in edges:
        if sp.simplify(normal_by_panel[p].dot(normal_by_panel[q]) - sp.Rational(1, 3)) != 0:
            raise ValueError(f"physical DAP edge {(p, q)} violates exact cosine 1/3")

    panel_list = list(PANEL_LABELS)
    panel_index = {panel: i for i, panel in enumerate(panel_list)}
    edge_index = {edge: i for i, edge in enumerate(edges)}
    B = sp.zeros(44, 20)

    # q[36:] contains the eight panel offsets h_p.
    for panel, index in panel_index.items():
        B[36 + index, index] = 1

    # Each edge is the intersection of two unit-normal planes at dot 1/3.
    # Since |n_p x n_q|^2=8/9, the affine line point has this exact form.
    for edge, index in edge_index.items():
        p, q = edge
        n_p, n_q = normal_by_panel[p], normal_by_panel[q]
        direction = n_p.cross(n_q)
        coeff_p = sp.Rational(9, 8) * n_p - sp.Rational(3, 8) * n_q
        coeff_q = sp.Rational(9, 8) * n_q - sp.Rational(3, 8) * n_p
        for axis in range(3):
            row = 3 * index + axis
            B[row, panel_index[p]] = coeff_p[axis]
            B[row, panel_index[q]] = coeff_q[axis]
            B[row, 8 + index] = direction[axis]

    # Assemble the exact incidence matrix A in the repository's 24x44 order.
    A = sp.zeros(24, 44)
    row = 0
    for panel in panel_list:
        n = normal_by_panel[panel]
        for edge in incident[panel]:
            index = edge_index[edge]
            for axis in range(3):
                A[row, 3 * index + axis] = n[axis]
            A[row, 36 + panel_index[panel]] = -1
            row += 1

    AB_zero = all(sp.cancel(sp.together(value)) == 0 for value in A * B)
    rank_A = int(A.rank())
    rank_B = int(B.rank())
    if not AB_zero or rank_A != 24 or rank_B != 20:
        raise ValueError(
            f"exact nullspace chart failed: AB_zero={AB_zero}, "
            f"rank(A)={rank_A}, rank(B)={rank_B}"
        )

    s_c_den = (1 + s_c**2) * (9 + s_c**2)
    s_d_den = (1 + s_d**2) * (9 + s_d**2)
    common_denominator = sp.expand(s_c_den * s_d_den)
    rational_scalar_clearance = 72
    clearing_factor = rational_scalar_clearance * common_denominator**2
    y = tuple(sp.symbols("h0:8")) + tuple(sp.symbols("ell0:12"))

    equations = []
    encoded_equations = []
    total_parameter_terms = 0
    max_parameter_degree = 0
    max_active_variables = 0

    for panel in panel_list:
        for edge_a in incident[panel]:
            for edge_b in incident[panel]:
                if edges.index(edge_a) >= edges.index(edge_b):
                    continue
                ia, ib = edge_index[edge_a], edge_index[edge_b]
                delta = B[3 * ia:3 * ia + 3, :] - B[3 * ib:3 * ib + 3, :]
                active = [
                    j for j in range(20)
                    if any(delta[axis, j] != 0 for axis in range(3))
                ]
                max_active_variables = max(max_active_variables, len(active))
                expression = -common_denominator**2
                expression = -clearing_factor
                encoded_terms = []

                for position, i in enumerate(active):
                    for j in active[position:]:
                        coefficient = sp.cancel(sp.together(
                            sum(delta[axis, i] * delta[axis, j]
                                for axis in range(3))
                            * common_denominator**2
                            * clearing_factor
                        ))
                        if i != j:
                            coefficient *= 2
                        if coefficient == 0:
                            continue
                        numerator, denominator = sp.fraction(coefficient)
                        if denominator != 1:
                            raise ValueError(
                                f"common denominator failed for ({i},{j}): {denominator}"
                            )
                        encoded, degree, count = _encode_parameter_polynomial(
                            sp, numerator, s_c, s_d, sqrt2
                        )
                        total_parameter_terms += count
                        max_parameter_degree = max(max_parameter_degree, degree)
                        expression += numerator * y[i] * y[j]
                        encoded_terms.append({
                            "i": int(i),
                            "j": int(j),
                            "parameter_polynomial": encoded,
                        })

                constant_poly, degree, count = _encode_parameter_polynomial(
                    sp, -common_denominator**2, s_c, s_d, sqrt2
                    sp, -clearing_factor, s_c, s_d, sqrt2
                )
                total_parameter_terms += count
                max_parameter_degree = max(max_parameter_degree, degree)
                equations.append(sp.expand(expression))
                encoded_equations.append({
                    "panel": PANEL_LABELS[panel],
                    "joint_a": [PANEL_LABELS[edge_a[0]], PANEL_LABELS[edge_a[1]]],
                    "joint_b": [PANEL_LABELS[edge_b[0]], PANEL_LABELS[edge_b[1]]],
                    "active_y_indices": active,
                    "quadratic_terms": encoded_terms,
                    "constant_polynomial": constant_poly,
                })

    report = {
        "title": "Exact rational Case-3 panel metric system",
        "coefficient_field": "Q",
        "normal_coordinate_field": "Q(sqrt(2))",
        "parameters": ["s_C", "s_D"],
        "parameter_domain": "s_C > 0, s_D > 0",
        "line_coordinate_order": [
            *[f"h_{PANEL_LABELS[p]}" for p in panel_list],
            *[f"ell_edge_{i}" for i in range(len(edges))],
        ],
        "common_positive_denominator": sp.sstr(common_denominator),
        "cleared_equation": (
            "sum_{i<=j} P_kij(s_C,s_D) y_i y_j - L(s_C,s_D)^2 = 0"
        "parameter_denominator": sp.sstr(common_denominator),
        "rational_scalar_clearance": rational_scalar_clearance,
        "polynomial_clearing_factor": sp.sstr(clearing_factor),
        "cleared_equation": (
            "sum_{i<=j} P_kij(s_C,s_D) y_i y_j - 72 L(s_C,s_D)^2 = 0"
        ),
        "exact_incidence_certificate": {
            "A_shape": [24, 44],
            "B_shape": [44, 20],
            "A_rank_over_Qsqrt2(s_C,s_D)": rank_A,
            "B_rank_over_Qsqrt2(s_C,s_D)": rank_B,
            "A_times_B_identically_zero": AB_zero,
            "conclusion": "im(B) = ker(A) over the rational-function field",
        },
        "polynomial_system": {
            "equation_count": len(equations),
            "unknown_count": 22,
            "max_active_y_variables_per_equation": max_active_variables,
            "max_parameter_degree": max_parameter_degree,
            "total_parameter_coefficient_terms": total_parameter_terms,
            "equations": encoded_equations,
        },
        "epistemic_status": (
            "EXACT_RATIONAL_POLYNOMIAL_SYSTEM_ASSEMBLED; "
            "REAL_FEASIBILITY_AND_NONDEGENERACY_OPEN"
        ),
        "limitation": (
            "This constructs the exact polynomial equations and proves the "
            "generic incidence-nullspace chart. It does not solve the real "
            "polynomial system or prove that its nondegenerate locus is empty."
        ),
    }
    return report, equations, (s_c, s_d, y, common_denominator)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report, _equations, _symbols = build_polynomial_system()
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(json.dumps({
        "status": "PASS",
        "coefficient_field": report["coefficient_field"],
        "equation_count": report["polynomial_system"]["equation_count"],
        "unknown_count": report["polynomial_system"]["unknown_count"],
        "max_parameter_degree": report["polynomial_system"]["max_parameter_degree"],
        "total_parameter_coefficient_terms": report["polynomial_system"]["total_parameter_coefficient_terms"],
        "exact_incidence_certificate": report["exact_incidence_certificate"],
        "output": str(args.output) if args.output else None,
    }, indent=2))


if __name__ == "__main__":
    main()
