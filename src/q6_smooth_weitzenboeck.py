"""Smooth twisted Hodge/Weitzenboeck consistency on a 3D SO(3) test field.

This is a local continuum finite-difference experiment on [0,1]^3, using the
smooth non-Abelian connection/coframe from q6_smooth_cartan. It is not yet a
six-dimensional Q6 lattice operator or a general operator-convergence proof.

For an R^3-valued 1-form alpha on Euclidean R^3:
  d_A alpha(i,j) = D_i alpha_j - D_j alpha_i
  delta_A alpha   = -sum_j D_j alpha_j
  Delta_A alpha   = d_A delta_A alpha + delta_A d_A alpha
and the twisted Weitzenboeck identity is
  (Delta_A alpha)_i = -sum_j D_j D_j alpha_i
                      + sum_j [F_{ji}, alpha_j].
The base-manifold Ricci term vanishes because the base metric is Euclidean.
All reported convergence rates are NUMERIC for this explicit smooth field.
"""
from __future__ import annotations

import numpy as np

from src.q6_smooth_cartan import smooth_fields, curvature


def _central(fun, x, axis, step):
    xp = np.asarray(x, dtype=float).copy()
    xm = np.asarray(x, dtype=float).copy()
    xp[axis] += step
    xm[axis] -= step
    return (np.asarray(fun(xp)) - np.asarray(fun(xm))) / (2.0 * step)


def _covariant_derivative_vector(fun, x, axis, step):
    """D_axis of an R^3-valued field in the defining SO(3) representation."""
    A, _ = smooth_fields(x)
    value = np.asarray(fun(x), dtype=float)
    return _central(fun, x, axis, step) + A[axis] @ value


def _alpha(x, component):
    """Use the smooth coframe as a nontrivial R^3-valued test 1-form."""
    return smooth_fields(x)[1][component]


def exterior_derivative_A(x, i, j, h):
    """The (i,j) component of d_A alpha."""
    return (
        _covariant_derivative_vector(lambda y: _alpha(y, j), x, i, h)
        - _covariant_derivative_vector(lambda y: _alpha(y, i), x, j, h)
    )


def codifferential_A(x, h):
    """The Euclidean formal codifferential delta_A alpha, a vector 0-form."""
    return -sum(
        _covariant_derivative_vector(lambda y: _alpha(y, j), x, j, h)
        for j in range(3)
    )


def hodge_laplacian_A_component(x, i, h):
    """Component i of (d_A delta_A + delta_A d_A) alpha."""
    d_delta = _covariant_derivative_vector(
        lambda y: codifferential_A(y, h), x, i, h
    )
    delta_d = -sum(
        _covariant_derivative_vector(
            lambda y: exterior_derivative_A(y, j, i, h), x, j, h
        )
        for j in range(3)
    )
    return d_delta + delta_d


def weitzenboeck_A_component(x, i, h):
    """Rough covariant Laplacian plus the bundle-curvature action."""
    rough = -sum(
        _covariant_derivative_vector(
            lambda y: _covariant_derivative_vector(
                lambda z: _alpha(z, i), y, j, h
            ),
            x, j, h,
        )
        for j in range(3)
    )
    curvature_action = sum(
        curvature(x, j, i, h) @ _alpha(x, j)
        for j in range(3)
    )
    return rough + curvature_action


def operator_triplet(x, h):
    """Return d_A alpha, delta_A alpha and Delta_A alpha at x."""
    d_alpha = {
        (i, j): exterior_derivative_A(x, i, j, h)
        for i in range(3) for j in range(i + 1, 3)
    }
    delta_alpha = codifferential_A(x, h)
    laplacian = np.array([
        hodge_laplacian_A_component(x, i, h) for i in range(3)
    ])
    return d_alpha, delta_alpha, laplacian


def smooth_weitzenboeck_report(levels=(8, 16, 32, 64)):
    """Measure operator outputs and the Hodge-vs-Weitzenboeck residual."""
    if len(levels) < 3 or any(int(n) != n or n < 8 for n in levels):
        raise ValueError("at least three integer refinement levels n>=8 are required")
    points = (
        np.array([0.31, 0.37, 0.43]),
        np.array([0.47, 0.29, 0.61]),
        np.array([0.63, 0.71, 0.53]),
    )
    rows = []
    for n in levels:
        h = 1.0 / int(n)
        residuals, hodge_norms, bochner_norms = [], [], []
        d_norms, delta_norms = [], []
        for point in points:
            d_alpha, delta_alpha, laplacian = operator_triplet(point, h)
            hodge = np.array([
                hodge_laplacian_A_component(point, i, h) for i in range(3)
            ])
            bochner = np.array([
                weitzenboeck_A_component(point, i, h) for i in range(3)
            ])
            residuals.append(np.linalg.norm(hodge - bochner))
            hodge_norms.append(np.linalg.norm(hodge))
            bochner_norms.append(np.linalg.norm(bochner))
            d_norms.append(max(np.linalg.norm(v) for v in d_alpha.values()))
            delta_norms.append(np.linalg.norm(delta_alpha))
        rows.append({
            "n": int(n), "h": h, "sample_points": len(points),
            "hodge_vs_weitzenboeck_max": float(max(residuals)),
            "d_A_alpha_max_norm": float(max(d_norms)),
            "delta_A_alpha_max_norm": float(max(delta_norms)),
            "hodge_laplacian_max_norm": float(max(hodge_norms)),
            "weitzenboeck_rhs_max_norm": float(max(bochner_norms)),
        })

    a, b = rows[-2], rows[-1]
    residual_order = float(
        np.log(a["hodge_vs_weitzenboeck_max"] / b["hodge_vs_weitzenboeck_max"])
        / np.log(a["h"] / b["h"])
    )
    Fnorm = max(
        np.linalg.norm(curvature(points[0], i, j, 1.0 / int(levels[-1])))
        for i in range(3) for j in range(i + 1, 3)
    )
    return {
        "status": "NUMERIC_SMOOTH_TWISTED_WEITZENBOECK_CONSISTENCY",
        "domain": "non-periodic Euclidean unit cube [0,1]^3",
        "bundle": "R^3 with smooth non-Abelian SO(3) connection",
        "test_one_form": "smooth R^3-valued coframe from q6_smooth_cartan",
        "operators": [
            "d_A alpha = antisymmetrized covariant derivative",
            "delta_A alpha = -sum_i D_i alpha_i",
            "Delta_A alpha = d_A delta_A alpha + delta_A d_A alpha",
        ],
        "identity": "Delta_A alpha_i = -sum_j D_j D_j alpha_i + sum_j F_ji alpha_j",
        "base_ricci_term": "zero (Euclidean base metric)",
        "curvature_norm_max": float(Fnorm),
        "rows": rows,
        "estimated_order_hodge_vs_weitzenboeck": residual_order,
        "epistemic_limits": [
            "NUMERIC consistency for one explicit smooth SO(3) connection and one test 1-form.",
            "The discrete covariant derivatives are nested central differences, not a proved stable FEEC complex.",
            "No general operator-norm, strong-resolvent, Mosco, or spectral convergence theorem is established.",
            "This is a 3D local continuum test, not yet the six-dimensional Q6 cubical operator.",
            "No Lorentzian, Spin(1,3), or TEGR conclusion follows.",
        ],
    }
