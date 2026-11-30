"""Poisson Green-function audit on the dodecahedral H3 flag graph.

The Coxeter realization is enumerated numerically (rounded matrix keys), then
its finite adjacency permutations and integer Laplacian are treated exactly
as combinatorial data. The Poisson solve below is floating-point; the
mathematical compatibility/uniqueness statements are documented separately.
"""
from collections import Counter, deque
import numpy as np


def _flag_graph_permutations():
    gram = np.array([
        [1.0, -np.cos(np.pi / 5), 0.0],
        [-np.cos(np.pi / 5), 1.0, -0.5],
        [0.0, -0.5, 1.0],
    ])
    roots = np.linalg.cholesky(gram).T
    reflections = []
    for i in range(3):
        v = roots[:, i]
        reflections.append(np.eye(3) - 2.0 * np.outer(v, v))

    def key(matrix):
        return tuple(np.round(matrix, 8).ravel())

    identity = np.eye(3)
    elements = {key(identity): identity}
    frontier = [identity]
    while frontier:
        current = frontier.pop()
        for reflection in reflections:
            candidate = current @ reflection
            candidate_key = key(candidate)
            if candidate_key not in elements:
                elements[candidate_key] = candidate
                frontier.append(candidate)

    matrices = list(elements.values())
    index = {key(matrix): i for i, matrix in enumerate(matrices)}
    permutations = [
        np.asarray([index[key(matrix @ reflection)] for matrix in matrices],
                   dtype=int)
        for reflection in reflections
    ]
    return permutations


def flag_graph_poisson_audit():
    """Solve L G = delta_0 - 1/120 with mean(G)=0.

    Returns the graph shell profile, shellwise potential ranges, and
    numerical residual. A nonzero within-shell range proves that the
    Green potential is not radial in graph distance from the base flag.
    """
    permutations = _flag_graph_permutations()
    n = len(permutations[0])
    if n != 120:
        raise AssertionError(f"expected 120 flags, got {n}")

    adjacency = np.zeros((n, n), dtype=float)
    for permutation in permutations:
        for vertex, target in enumerate(permutation):
            adjacency[vertex, target] += 1.0

    if not np.allclose(adjacency, adjacency.T):
        raise AssertionError("flag adjacency is not symmetric")
    if not np.array_equal(adjacency.sum(axis=1), np.full(n, 3.0)):
        raise AssertionError("flag graph is not 3-regular")

    laplacian = 3.0 * np.eye(n) - adjacency
    distances = [-1] * n
    distances[0] = 0
    queue = deque([0])
    while queue:
        source = queue.popleft()
        for permutation in permutations:
            target = int(permutation[source])
            if distances[target] < 0:
                distances[target] = distances[source] + 1
                queue.append(target)
    if any(distance < 0 for distance in distances):
        raise AssertionError("flag graph is disconnected")

    source_rhs = np.full(n, -1.0 / n)
    source_rhs[0] += 1.0
    # Ground one vertex to remove the constant kernel, solve the remaining
    # equations, then shift the solution to zero mean.
    grounded = laplacian[1:, 1:]
    potential = np.zeros(n)
    potential[1:] = np.linalg.solve(grounded, source_rhs[1:])
    potential -= potential.mean()

    residual = float(np.linalg.norm(laplacian @ potential - source_rhs, ord=np.inf))
    shell_sizes = Counter(distances)
    shell_ranges = {}
    shell_means = {}
    shell_spreads = {}
    for shell in range(max(distances) + 1):
        values = potential[np.asarray(distances) == shell]
        shell_ranges[shell] = (float(values.min()), float(values.max()))
        shell_means[shell] = float(values.mean())
        shell_spreads[shell] = float(values.max() - values.min())

    return {
        "flag_count": n,
        "degree": 3,
        "source": "delta_base_minus_uniform_1_over_120",
        "source_sum": float(source_rhs.sum()),
        "potential_mean": float(potential.mean()),
        "poisson_residual_inf": residual,
        "connected": True,
        "diameter": max(distances),
        "shell_sizes": tuple(shell_sizes[k] for k in range(max(shell_sizes) + 1)),
        "shell_ranges": shell_ranges,
        "shell_means": shell_means,
        "shell_spreads": shell_spreads,
        "potential_is_radial": all(
            spread < 1e-10 for spread in shell_spreads.values()
        ),
        "quadratic_radial_ansatz": "1/2 + k/120 + k^2/240",
        "quadratic_ansatz_is_poisson_solution": False,
        "construction_precision":
            "FLOATING_POINT_H3_ENUMERATION_AND_NUMERICAL_POISSON_SOLVE",
    }


if __name__ == "__main__":
    print(flag_graph_poisson_audit())
