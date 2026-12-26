"""Numerical comparison of the Q6 Cartan link variation and D_A(E wedge E).

The comparison is deliberately degree-aware:
* the action derivative is a link-space covector (one scalar per link and
  Lie-algebra generator);
* the cubical covariant coboundary implemented in the 3-cochain module is a
  bivector-valued 3-cochain (one value per oriented 3-cell).

No canonical identification between these spaces is assumed. The audit
checks both constructions independently, their covariance, and the analytic
link derivative against finite differences. It reports their norms side by
side, not as a false equality residual.
"""
from __future__ import annotations

import json
from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cartan_analytic_variation as av
from audits import rgs_q6_cubical_cartan_3cochain as c


def max_abs_bivector(data):
    return max((abs(x) for B in data.values()
                for row in B for x in row), default=0.0)


def flat_links():
    return {(u, v): q.I2 for u, v, _ in q.q6_edges()}


def finite_difference_link_derivative(links, edge_values, key, X, cells, h):
    plus = q.perturb_link_values(links, key, X, h)
    minus = q.perturb_link_values(links, key, X, -h)
    sp = av.action_value_on_cells(plus, edge_values, cells)
    sm = av.action_value_on_cells(minus, edge_values, cells)
    return (sp - sm) / (2.0 * h)


def run_comparison():
    basis = q.lorentz_sl2_basis()
    key, X = (0, 1), basis[0]
    cell = ((0, 1, 2, 3), 0)
    cells = (cell,)

    nonflat_3 = c.all_covariant_three_cell_residuals(q.LINKS, q.EDGE_COFRAMES)
    flat = flat_links()
    flat_3 = c.all_covariant_three_cell_residuals(flat, q.EDGE_COFRAMES)

    analytic = av.action_directional_derivative_split(
        q.LINKS, q.EDGE_COFRAMES, varied_link=key, X=X, cells=cells)
    fd = {
        str(h): finite_difference_link_derivative(
            q.LINKS, q.EDGE_COFRAMES, key, X, cells, h)
        for h in (1e-4, 5e-5, 2.5e-5)
    }
    return {
        "cochain_domain": {
            "q6_edges": len(q.q6_edges()),
            "q6_faces": len(q.q6_faces()),
            "q6_three_cells": len(c.q6_three_cells()),
            "face_bivector_cochains": len(c.all_face_wedge_coframes()),
            "link_covector_components": len(q.q6_edges()) * len(basis),
        },
        "D_A_EwedgeE": {
            "background": "non-flat archived link field",
            "three_cell_count": len(nonflat_3),
            "max_abs_component": max_abs_bivector(nonflat_3),
            "gauge_covariance_error": c.gauge_covariance_error(
                {v: q.mm(q.boost(v % 3, 0.001 * ((v % 5) + 1)),
                         q.rotation((v + 1) % 3, 0.001 * ((v % 7) + 1)))
                 for v in range(64)}),
        },
        "D_A_EwedgeE_flat_connection": {
            "three_cell_count": len(flat_3),
            "max_abs_component": max_abs_bivector(flat_3),
        },
        "action_link_variation": {
            "background": "non-flat archived link field",
            "link": key,
            "generator_index": 0,
            "cells": len(cells),
            **analytic,
            "central_finite_differences": fd,
            "max_abs_fd_error": max(abs(value - analytic["total"])
                                    for value in fd.values()),
        },
        "comparison_status": (
            "NOT_IDENTIFIED: D_A(E wedge E) is a bivector-valued 3-cochain, "
            "whereas the action derivative is a scalar link-space covector. "
            "A declared discrete 3-form/1-form pairing and boundary convention "
            "are required before an equality or residual can be defined."
        ),
        "epistemic_status": {
            "PROVED_BY_DEFINITION": [
                "the implemented covariant coboundary has 160 oriented 3-cell outputs",
                "the action derivative is computed by the analytic derivative of Log_80",
            ],
            "NUMERICALLY_CHECKED": [
                "covariant 3-cochain gauge covariance",
                "analytic action derivative against central finite differences",
            ],
            "OPEN": [
                "a discrete integration-by-parts pairing identifying the two equations",
                "the nonlinear Palatini connection equation as D_A(E wedge E)",
            ],
        },
    }


if __name__ == "__main__":
    print(json.dumps(run_comparison(), indent=2))
