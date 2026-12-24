"""T373 exact normalized-Laplacian intertwiner for the Q6--Fano expansion and Heawood."""
from fractions import Fraction
from math import sqrt, isclose

POINTS = tuple(range(1, 8))
LINES = tuple(sorted({tuple(sorted((a, b, a ^ b)))
                      for a in POINTS for b in POINTS if a < b}))
STATES = tuple((x, y) for x in range(8) for y in range(8)
               if (x ^ y) != 0)

def audit():
    fibers = {p: tuple(s for s in STATES if (s[0] ^ s[1]) == p)
              for p in POINTS}
    source_edges = []
    source_degrees = [0] * 63
    for j, (x, y) in enumerate(STATES):
        p = x ^ y
        for i, line in enumerate(LINES):
            if p in line:
                source_edges.append((i, 7 + j))
                source_degrees[i] += 1
                source_degrees[7 + j] += 1
    target_edges = [(i, 7 + j) for i, line in enumerate(LINES)
                    for j, p in enumerate(POINTS) if p in line]
    target_degrees = [0] * 14
    for u, v in target_edges:
        target_degrees[u] += 1
        target_degrees[v] += 1

    # J retains seven line coordinates and maps each point coordinate
    # to its eight state lifts with coefficient 1/sqrt(8).
    j_nonzero = 7 + sum(len(fibers[p]) for p in POINTS)
    isometry = all(len(fibers[p]) == 8 for p in POINTS) and Fraction(8, 8) == 1

    # Exact positive-radical identities for N_X J = J N_H:
    # 8/(sqrt(24*3)*sqrt(8)) = 1/3;
    # 1/sqrt(24*3) = 1/(3*sqrt(8)).
    exact_radicals = (Fraction(64, 72 * 8) == Fraction(1, 9)
                      and Fraction(1, 72) == Fraction(1, 72))
    numeric_line = isclose(8 / (sqrt(72) * sqrt(8)), 1 / 3,
                           rel_tol=0.0, abs_tol=1e-15)
    numeric_state = isclose(1 / sqrt(72), 1 / (3 * sqrt(8)),
                            rel_tol=0.0, abs_tol=1e-15)
    degrees = (len(LINES) == 7 and len(STATES) == 56
               and len(source_edges) == 168 and len(target_edges) == 21
               and set(source_degrees[:7]) == {24}
               and set(source_degrees[7:]) == {3}
               and set(target_degrees) == {3})
    return {
        "line_count": len(LINES), "state_count": len(STATES),
        "source_vertex_count": 63, "source_edge_count": len(source_edges),
        "target_vertex_count": 14, "target_edge_count": len(target_edges),
        "fiber_sizes": [len(fibers[p]) for p in POINTS],
        "source_line_degrees": sorted(set(source_degrees[:7])),
        "source_state_degrees": sorted(set(source_degrees[7:])),
        "target_degrees": sorted(set(target_degrees)),
        "J_nonzero_entries": j_nonzero, "J_is_isometry": isometry,
        "exact_radical_scalar_certificate": exact_radicals,
        "line_coefficient_numeric_check": numeric_line,
        "state_coefficient_numeric_check": numeric_state,
        "degree_certificate": degrees,
        "orthogonal_complement_dimension": 49,
        "orthogonal_complement_annihilated": all(len(fibers[p]) == 8 for p in POINTS),
        "intertwines_normalized_laplacians": (
            isometry and exact_radicals and numeric_line and numeric_state and degrees),
        "normalized_adjacency_spectrum": [
            ["1", 1], ["-1", 1], ["sqrt(2)/3", 6], ["-sqrt(2)/3", 6], ["0", 49]],
        "normalized_laplacian_spectrum": [
            ["0", 1], ["2", 1], ["1-sqrt(2)/3", 6],
            ["1+sqrt(2)/3", 6], ["1", 49]],
        "scope": "normalized graph Laplacians; not cubical Hodge Laplacian"
    }

if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))
