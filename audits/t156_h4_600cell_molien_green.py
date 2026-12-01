#!/usr/bin/env python3
"""Numerical audit of the 600-cell vertex graph against the 2I Molien comparator.

The H4 orbit is generated in simple-root coordinates from the first
fundamental weight.  The 600-cell graph is obtained from the exact geometric
criterion (nearest-neighbour inner product phi/2), implemented in float64.
The Laplacian Green solve and residuals are numerical, not exact certificates.

Important: the Molien comparison polynomial is proved on odd degree classes.
Evaluating it at graph distance is only a deliberately labelled test
extension, not an identification of degree with graph distance.
"""
from collections import deque
import math
import numpy as np

PHI = (1.0 + math.sqrt(5.0)) / 2.0
G = np.array([
    [1.0, -math.cos(math.pi / 5.0), 0.0, 0.0],
    [-math.cos(math.pi / 5.0), 1.0, -0.5, 0.0],
    [0.0, -0.5, 1.0, -0.5],
    [0.0, 0.0, -0.5, 1.0],
])
I4 = np.eye(4)
REFLECTIONS = []
for i in range(4):
    e = np.eye(4)[:, i]
    REFLECTIONS.append(I4 - 2.0 * np.outer(e, G[i, :]))


def metric_key(v, digits=10):
    return tuple(np.round(v, digits))


def h4_vertex_orbit():
    """Orbit of fundamental weight omega_4; expected 120 vertices."""
    omega = np.linalg.solve(G, np.array([0.0, 0.0, 0.0, 1.0]))
    norm2 = float(omega @ G @ omega)
    omega = omega / math.sqrt(norm2)
    vertices = {metric_key(omega): omega}
    queue = deque([omega])
    while queue:
        v = queue.popleft()
        for reflection in REFLECTIONS:
            w = reflection @ v
            key = metric_key(w)
            if key not in vertices:
                vertices[key] = w
                queue.append(w)
    result = np.asarray(list(vertices.values()))
    if len(result) != 120:
        raise AssertionError(
            f"fundamental-weight orbit should have 120 vertices, got {len(result)}"
        )
    return result


def build_600_cell_graph(vertices):
    gram = vertices @ G @ vertices.T
    # Unit vertices of the 600-cell are adjacent exactly when their inner
    # product is cos(pi/5)=phi/2.
    adjacency = np.isclose(gram, PHI / 2.0, atol=2e-8, rtol=0.0)
    np.fill_diagonal(adjacency, False)
    degrees = adjacency.sum(axis=1)
    if not np.array_equal(degrees, np.full(120, 12)):
        raise AssertionError(f"expected degree 12 at every vertex, got {degrees}")
    if not np.array_equal(adjacency, adjacency.T):
        raise AssertionError("adjacency must be symmetric")
    return adjacency.astype(float), gram


def graph_distances(adjacency, source=0):
    n = len(adjacency)
    distances = [-1] * n
    distances[source] = 0
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in np.flatnonzero(adjacency[u]):
            v = int(v)
            if distances[v] < 0:
                distances[v] = distances[u] + 1
                queue.append(v)
    if any(d < 0 for d in distances):
        raise AssertionError("600-cell vertex graph is disconnected")
    return np.asarray(distances, dtype=int)


def green_pseudoinverse(laplacian):
    eigenvalues, eigenvectors = np.linalg.eigh(laplacian)
    if np.count_nonzero(np.abs(eigenvalues) < 1e-8) != 1:
        raise AssertionError("connected graph Laplacian must have one zero mode")
    inverse = np.zeros_like(eigenvalues)
    inverse[eigenvalues > 1e-8] = 1.0 / eigenvalues[eigenvalues > 1e-8]
    green = (eigenvectors * inverse) @ eigenvectors.T
    return green, eigenvalues


def molien_comparison(m):
    return m * m / 240.0 + m / 120.0 + 0.5


def audit():
    vertices = h4_vertex_orbit()
    adjacency, geometric_gram = build_600_cell_graph(vertices)
    n = len(vertices)
    laplacian = 12.0 * np.eye(n) - adjacency
    distances = graph_distances(adjacency)
    green, eigenvalues = green_pseudoinverse(laplacian)

    rhs = np.zeros(n)
    rhs[0] = 1.0
    rhs -= 1.0 / n
    green_column = green[:, 0]
    green_residual = float(np.linalg.norm(laplacian @ green_column - rhs, ord=np.inf))
    green_mean = float(green_column.mean())

    # Test extension only: use graph distance as the argument of f.
    # This is not implied by T144, whose comparison is an odd-degree branch.
    f_distance = np.asarray([molien_comparison(int(d)) for d in distances])
    f_distance -= f_distance.mean()
    f_residual = float(np.linalg.norm(laplacian @ f_distance - rhs, ord=np.inf))

    shell_data = {}
    for shell in range(int(distances.max()) + 1):
        mask = distances == shell
        gv = green_column[mask]
        fv = f_distance[mask]
        shell_data[shell] = {
            "size": int(mask.sum()),
            "green_min": float(gv.min()),
            "green_max": float(gv.max()),
            "green_spread": float(gv.max() - gv.min()),
            "green_mean": float(gv.mean()),
            "f_distance_value_before_centering": molien_comparison(shell),
            "f_centered_mean": float(fv.mean()),
        }

    # Best affine fit of f(distance) to the exact Green column.  This is a
    # diagnostic only; it cannot establish a representation-theoretic map.
    design = np.column_stack([f_distance, np.ones(n)])
    coeffs, *_ = np.linalg.lstsq(design, green_column, rcond=None)
    fitted = design @ coeffs
    fit_relative_error = float(
        np.linalg.norm(green_column - fitted) /
        max(np.linalg.norm(green_column), np.finfo(float).tiny)
    )

    result = {
        "vertex_count": n,
        "edge_count": int(adjacency.sum() // 2),
        "degree": int(adjacency.sum(axis=1)[0]),
        "cell_type": "600-cell vertex graph (H4 orbit of omega_1)",
        "connected": True,
        "diameter": int(distances.max()),
        "shell_sizes": [int(np.sum(distances == k))
                        for k in range(int(distances.max()) + 1)],
        "laplacian_zero_modes": int(np.count_nonzero(np.abs(eigenvalues) < 1e-8)),
        "laplacian_smallest_positive_eigenvalue": float(
            eigenvalues[eigenvalues > 1e-8][0]
        ),
        "green_poisson_residual_inf": green_residual,
        "green_mean": green_mean,
        "green_is_radial_on_vertex_shells": all(
            item["green_spread"] < 1e-8 for item in shell_data.values()
        ),
        "molien_f_distance_poisson_residual_inf": f_residual,
        "molien_f_distance_is_green_solution": f_residual < 1e-8,
        "best_affine_fit_relative_error": fit_relative_error,
        "best_affine_fit_coefficients": [float(x) for x in coeffs],
        "shell_data": shell_data,
        "scope_warning": (
            "f(m) is a T144 odd-degree comparison polynomial. Substituting "
            "graph distance is an exploratory extension, not a theorem."
        ),
        "numerics": "float64 H4 orbit, adjacency threshold, eigensolve and least squares",
    }
    return result


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
