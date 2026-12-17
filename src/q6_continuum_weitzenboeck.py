"""Independent six-dimensional continuum Weitzenboeck consistency audit.

For a smooth so(3) connection on Euclidean [0,1]^6 and a smooth
R^3-valued one-form, compare independently:
  d_A delta_A + delta_A d_A
  -sum_j D_j D_j alpha_i + sum_j Omega_{ji} alpha_j.

The two sides are assembled separately using nested central differences.
This is NUMERIC evidence for one field pair, not a discrete Q6 operator.
"""
import numpy as np

DIM = 6
J = (
    np.array([[0.,0.,0.],[0.,0.,-1.],[0.,1.,0.]]),
    np.array([[0.,0.,1.],[0.,0.,0.],[-1.,0.,0.]]),
    np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,0.]]),
)


def smooth_connection(x):
    x = np.asarray(x, dtype=float)
    if x.shape != (DIM,):
        raise ValueError("x must have six coordinates")
    out = []
    for mu in range(DIM):
        a, b, c = mu % 3, (mu+1) % 3, (mu+2) % 3
        out.append(
            (0.17 + 0.035*np.sin(2*np.pi*x[(mu+3)%6]))*J[a]
            + 0.061*np.sin(2*np.pi*x[(mu+1)%6])*J[b]
            + 0.047*np.cos(2*np.pi*x[(mu+2)%6])*J[c]
        )
    return np.asarray(out)


def smooth_one_form(x):
    x = np.asarray(x, dtype=float)
    return np.asarray([
        [
            0.7 + 0.08*np.sin(2*np.pi*x[i%6]) + 0.025*np.cos(2*np.pi*x[(i+1)%6]),
            0.4 + 0.06*np.cos(2*np.pi*x[(i+2)%6]) + 0.03*np.sin(2*np.pi*x[(i+4)%6]),
            0.5 + 0.05*np.sin(2*np.pi*x[(i+3)%6]) - 0.02*np.cos(2*np.pi*x[(i+5)%6]),
        ] for i in range(DIM)
    ])


def _shift(x, axis, step):
    y = np.asarray(x, dtype=float).copy()
    y[axis] += step
    return y


def partial(fun, x, axis, h):
    return (np.asarray(fun(_shift(x, axis, h))) -
            np.asarray(fun(_shift(x, axis, -h))))/(2*h)


def covariant(fun, x, axis, h):
    return partial(fun, x, axis, h) + smooth_connection(x)[axis] @ np.asarray(fun(x))


def d_alpha(x, axis, form_index, h):
    return covariant(lambda y: smooth_one_form(y)[form_index], x, axis, h)


def curvature(x, mu, nu, h):
    om = smooth_connection(x)
    return (partial(lambda y: smooth_connection(y)[nu], x, mu, h)
            - partial(lambda y: smooth_connection(y)[mu], x, nu, h)
            + om[mu] @ om[nu] - om[nu] @ om[mu])


def lhs_exterior_codifferential(x, outer_h, inner_h):
    """Assemble d_A delta_A alpha + delta_A d_A alpha."""
    def delta_alpha(y):
        return -sum(d_alpha(y, j, j, inner_h) for j in range(DIM))

    result = np.zeros((DIM, 3))
    for i in range(DIM):
        d_delta = covariant(delta_alpha, x, i, outer_h)
        delta_d = np.zeros(3)
        for j in range(DIM):
            def beta_ji(y, jj=j, ii=i):
                return d_alpha(y, jj, ii, inner_h) - d_alpha(y, ii, jj, inner_h)
            delta_d -= covariant(beta_ji, x, j, outer_h)
        result[i] = d_delta + delta_d
    return result


def rhs_rough_plus_curvature(x, outer_h, inner_h):
    """Assemble rough covariant Laplacian and curvature action independently."""
    alpha = smooth_one_form(x)
    result = np.zeros((DIM, 3))
    for i in range(DIM):
        rough = np.zeros(3)
        curvature_action = np.zeros(3)
        for j in range(DIM):
            def first_cov(y, jj=j, ii=i):
                return d_alpha(y, jj, ii, inner_h)
            rough -= covariant(first_cov, x, j, outer_h)
            curvature_action += curvature(x, j, i, inner_h) @ alpha[j]
        result[i] = rough + curvature_action
    return result


def pointwise_residual(x, h):
    inner_h, outer_h = h, 0.73*h
    lhs = lhs_exterior_codifferential(x, outer_h, inner_h)
    rhs = rhs_rough_plus_curvature(x, outer_h, inner_h)
    absolute = float(np.linalg.norm(lhs-rhs))
    scale = max(float(np.linalg.norm(lhs)), float(np.linalg.norm(rhs)), 1.0)
    return {
        "lhs_norm": float(np.linalg.norm(lhs)),
        "rhs_norm": float(np.linalg.norm(rhs)),
        "absolute_residual": absolute,
        "relative_residual": absolute/scale,
    }


def refinement_report(levels=(8, 16, 32, 64)):
    if len(levels) < 3 or any(int(n) != n or n < 4 for n in levels):
        raise ValueError("at least three integer refinement levels n>=4 are required")
    points = (
        np.array([0.31,0.37,0.43,0.29,0.61,0.53]),
        np.array([0.47,0.23,0.67,0.39,0.71,0.57]),
        np.array([0.63,0.41,0.19,0.73,0.33,0.59]),
    )
    rows = []
    for n in levels:
        h = 1.0/int(n)
        vals = [pointwise_residual(p, h) for p in points]
        rows.append({
            "n": int(n), "h": h, "sample_points": len(points),
            "absolute_residual_max": max(v["absolute_residual"] for v in vals),
            "relative_residual_max": max(v["relative_residual"] for v in vals),
            "lhs_norm_min": min(v["lhs_norm"] for v in vals),
            "rhs_norm_min": min(v["rhs_norm"] for v in vals),
        })
    def order(key):
        a, b = rows[-2][key], rows[-1][key]
        return float(np.log(a/b)/np.log(rows[-2]["h"]/rows[-1]["h"]))
    x = points[0]
    curvature_max = max(
        float(np.linalg.norm(curvature(x, mu, nu, 1e-4)))
        for mu in range(DIM) for nu in range(mu+1, DIM)
    )
    return {
        "status": "NUMERIC_6D_CONTINUUM_WEITZENBOECK_CONSISTENCY",
        "base": "Euclidean non-periodic [0,1]^6; interior point evaluations",
        "bundle": "trivial R^3 bundle with smooth non-Abelian so(3) connection",
        "one_form": "six smooth R^3-valued components",
        "identity": "d_A delta_A + delta_A d_A = nabla_A* nabla_A + curvature action",
        "conventions": {
            "D_mu": "partial_mu + omega_mu acting on R^3",
            "Omega_mu_nu": "partial_mu omega_nu - partial_nu omega_mu + [omega_mu,omega_nu]",
            "codifferential": "delta_A alpha = -sum_j D_j alpha_j",
            "curvature_action": "sum_j Omega_{j i} alpha_j",
        },
        "independence": "LHS assembled from exterior derivative and codifferential; RHS assembled from rough covariant Laplacian and independently differentiated curvature",
        "stencil": "nested central differences; outer step 0.73 times inner step",
        "curvature_component_max_norm": curvature_max,
        "rows": rows,
        "observed_order_last_pair": {
            "absolute_residual": order("absolute_residual_max"),
            "relative_residual": order("relative_residual_max"),
        },
        "epistemic_limits": [
            "The continuum identity is exact for the stated Euclidean metric, bundle connection, and sign conventions.",
            "The finite-difference residual and observed order are NUMERIC evidence for this one smooth field pair.",
            "This is a six-dimensional continuum pointwise audit, not the discrete Q6 cubical/sheaf operator.",
            "No operator-norm, strong-resolvent, Mosco, or spectral convergence result is established.",
            "No Lorentzian, Spin(1,3), or TEGR conclusion follows.",
        ],
    }
