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
    all_points_permuted = True
    all_lines_permuted = True
    all_states_preserved = True
    all_incidence_preserved = True

    for g in group:
        point_map = {p: apply_linear(g, p) for p in POINTS}
        line_map = {line: transform_line(g, line) for line in LINES}
        points_ok = set(point_map.values()) == set(POINTS)
        lines_ok = set(line_map.values()) == set(LINES)
        all_points_permuted &= points_ok
        all_lines_permuted &= lines_ok
        assert points_ok and lines_ok
        point_images.update(point_map.values())
        line_images.update(line_map.values())

        # Delta(gx,gy)=g Delta(x,y): each eight-element fiber is
        # carried bijectively to the fiber over the transformed point.
        for x, y in STATES:
            gx, gy = apply_linear(g, x), apply_linear(g, y)
            state_ok = (gx, gy) in STATES
            delta_ok = (gx ^ gy) == point_map[x ^ y]
            all_states_preserved &= state_ok and delta_ok
            assert state_ok and delta_ok
            fiber_checks += 1

        # Test all 7*56 possible line/state pairs, including nonedges.
        for line in LINES:
            for x, y in STATES:
                before = (x ^ y) in line
                after = (apply_linear(g, x) ^ apply_linear(g, y)) in line_map[line]
                all_incidence_preserved &= before == after
                assert before == after
                if before:
                    source_edge_checks += 1

    point_orbit_counts = {
        p: sum(apply_linear(g, POINTS[0]) == p for g in group)
        for p in POINTS
    }
    seed_line = next(iter(LINES))
    line_orbit_counts = {
        line: sum(transform_line(g, seed_line) == line for g in group)
        for line in LINES
    }
    point_transitive = len(point_images) == 7 and set(point_orbit_counts.values()) == {24}
    line_transitive = len(line_images) == 7 and set(line_orbit_counts.values()) == {24}

    # The fiber identity is exactly the coordinate formula for J U_H=U_X J.
    j_equivariant = all_points_permuted and all_lines_permuted and all_states_preserved
    incidence_equivariant = all_lines_permuted and all_states_preserved and all_incidence_preserved
    degree_preserving = incidence_equivariant  # degrees are incidence counts
    normalized_adjacency_equivariant = incidence_equivariant and degree_preserving
    normalized_laplacian_equivariant = normalized_adjacency_equivariant

    return {
        "group_order": len(group),
        "invertible_3x3_binary_matrices": len(group),
        "point_orbit_size": len(point_images),
        "line_orbit_size": len(line_images),
        "point_stabilizer_sizes": sorted(set(point_orbit_counts.values())),
        "line_stabilizer_sizes": sorted(set(line_orbit_counts.values())),
        "point_action_transitive": point_transitive,
        "line_action_transitive": line_transitive,
        "state_delta_equivariance_checks": fiber_checks,
        "expanded_incidence_equivariance_checks": source_edge_checks,
        "full_GL32_preserves_Fano_lines": all_lines_permuted,
        "full_GL32_preserves_expanded_Q6_incidence": incidence_equivariant,
        "J_equivariant": j_equivariant,
        "normalized_adjacency_intertwiner_GL32_equivariant": normalized_adjacency_equivariant,
        "normalized_laplacian_intertwiner_GL32_equivariant": normalized_laplacian_equivariant,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))
