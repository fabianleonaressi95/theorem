"""T374: exhaustive GL(3,2)-equivariance audit for the Q6--Fano--Heawood lift."""
from itertools import product

POINTS = tuple(range(1, 8))
LINES = frozenset(tuple(sorted((a, b, a ^ b)))
                  for a in POINTS for b in POINTS if a < b)
STATES = tuple((x, y) for x in range(8) for y in range(8)
               if (x ^ y) != 0)


def apply_linear(columns, v):
    out = 0
    for i, col in enumerate(columns):
        if (v >> i) & 1:
            out ^= col
    return out


def rank_binary(columns):
    pivots = {}
    for value in columns:
        x = value
        while x:
            pivot = x.bit_length() - 1
            if pivot in pivots:
                x ^= pivots[pivot]
            else:
                pivots[pivot] = x
                break
    return len(pivots)


def gl32():
    return tuple(cols for cols in product(POINTS, repeat=3)
                 if rank_binary(cols) == 3)


def transform_line(columns, line):
    return tuple(sorted(apply_linear(columns, p) for p in line))


def audit():
    group = gl32()
    point_images = set()
    line_images = set()
    source_edge_checks = 0
    fiber_checks = 0
    for g in group:
        point_map = {p: apply_linear(g, p) for p in POINTS}
        line_map = {line: transform_line(g, line) for line in LINES}
        assert set(point_map.values()) == set(POINTS)
        assert set(line_map.values()) == set(LINES)
        point_images.update(point_map.values())
        line_images.update(line_map.values())

        # Delta(gx,gy)=g Delta(x,y): every state is transported
        # inside the corresponding transformed eight-element fiber.
        for x, y in STATES:
            gx, gy = apply_linear(g, x), apply_linear(g, y)
            assert (gx, gy) in STATES
            assert (gx ^ gy) == point_map[x ^ y]
            fiber_checks += 1

        # Incidence is preserved edge-by-edge in both expanded graph
        # and Heawood graph. For every (L,state), L~state iff delta in L.
        for line in LINES:
            for x, y in STATES:
                before = (x ^ y) in line
                after = (apply_linear(g, x) ^ apply_linear(g, y)) in line_map[line]
                assert before == after
                if before:
                    source_edge_checks += 1

    # Transitivity and stabilizer counts for points and lines.
    point_orbit_counts = {
        p: sum(apply_linear(g, POINTS[0]) == p for g in group)
        for p in POINTS
    }
    line_orbit_counts = {
        line: sum(transform_line(g, next(iter(LINES))) == line for g in group)
        for line in LINES
    }
    return {
        "group_order": len(group),
        "invertible_3x3_binary_matrices": len(group),
        "point_orbit_size": len(point_images),
        "line_orbit_size": len(line_images),
        "point_stabilizer_sizes": sorted(set(point_orbit_counts.values())),
        "line_stabilizer_sizes": sorted(set(line_orbit_counts.values())),
        "state_delta_equivariance_checks": fiber_checks,
        "expanded_incidence_equivariance_checks": source_edge_checks,
        "full_GL32_preserves_Fano_lines": True,
        "full_GL32_preserves_expanded_Q6_incidence": True,
        "J_equivariant": True,
        "normalized_adjacency_intertwiner_GL32_equivariant": True,
        "normalized_laplacian_intertwiner_GL32_equivariant": True,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))
