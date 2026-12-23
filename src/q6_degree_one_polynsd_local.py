"""PolyNSD-style polynomial filtering for the Q6 degree-one sheaf Hodge operator.

The recurrence uses the matrix-free local operator from
q6_degree_one_local_hodge. For orthogonal rank-two transports, a conservative
spectral upper bound is 32:
  ||D0||^2 <= 2*6 = 12,
  ||D1||^2 <= 4*5 = 20,
because every Q6 edge lies in five square faces. Hence
  ||D0 D0* + D1* D1|| <= 32.
The bound is checked against the actual edge transports before use.
"""
from __future__ import annotations

from typing import Sequence
import numpy as np

from src.q6_degree_one_local_hodge import apply_q6_degree_one_hodge_local
from src.q6_sheaf_vision import Q6BinocularSheaf, q6_edges

Q6_DEGREE_ONE_LAMBDA_MAX_BOUND = 32.0


def certified_q6_degree_one_lambda_max(
    sheaf: Q6BinocularSheaf, *, atol: float = 1e-10
) -> float:
    """Return the conservative bound 32 after checking orthogonal links.

    The combinatorial factors are max vertex degree 6, two endpoints per
    edge, four edges per square, and five squares per edge. Non-orthogonal
    transports are rejected because this proof of the bound would not apply.
    """
    if not np.isfinite(atol) or atol <= 0:
        raise ValueError("atol must be finite and positive")
    for u, v, _axis in q6_edges():
        T = np.asarray(sheaf.transport(u, v), dtype=float)
        if T.shape != (2, 2) or not np.all(np.isfinite(T)):
            raise ValueError("all edge transports must be finite 2x2 matrices")
        if not np.allclose(T.T @ T, np.eye(2), atol=atol, rtol=atol):
            raise ValueError("the certified bound requires orthogonal transports")
    return Q6_DEGREE_ONE_LAMBDA_MAX_BOUND


def q6_degree_one_chebyshev_filter_local(
    edge_cochain: np.ndarray,
    sheaf: Q6BinocularSheaf,
    coefficients: Sequence[float] | np.ndarray,
    *,
    lambda_max: float | None = None,
) -> np.ndarray:
    """Apply sum_k theta_k T_k(2*Delta_1/lambda_max - I) locally.

    If lambda_max is omitted, use the conservative bound 32 after validating
    orthogonality of every link. An explicitly supplied positive bound is the
    caller's responsibility; it is not certified by this function.
    """
    theta = np.asarray(coefficients, dtype=float)
    if theta.ndim != 1 or theta.size == 0 or not np.all(np.isfinite(theta)):
        raise ValueError("coefficients must be a nonempty finite vector")
    bound = (certified_q6_degree_one_lambda_max(sheaf)
             if lambda_max is None else float(lambda_max))
    if not np.isfinite(bound) or bound <= 0:
        raise ValueError("lambda_max must be finite and strictly positive")

    z0 = np.asarray(edge_cochain, dtype=float)
    out = theta[0] * z0
    if theta.size == 1:
        return out

    def scaled(z: np.ndarray) -> np.ndarray:
        return (2.0 / bound) * apply_q6_degree_one_hodge_local(z, sheaf) - z

    z1 = scaled(z0)
    out = out + theta[1] * z1
    for k in range(2, theta.size):
        z2 = 2.0 * scaled(z1) - z0
        out = out + theta[k] * z2
        z0, z1 = z1, z2
    return out
