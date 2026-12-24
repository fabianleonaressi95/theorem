#!/usr/bin/env python3
"""Exact S4 phase-cocycle audit for the eight Extended Jitterbug panels.

Integer arithmetic only. The local panel frames are the T307 frames with
axis n=u/sqrt(3), e1=(-u_y,u_x,0)/sqrt(2), and
e2=(-u_z*u_x,-u_z*u_y,2)/sqrt(6).
The induced in-plane phase is always a multiple of pi/3.
"""
from itertools import permutations, product

TETRA = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
AXES = tuple(TETRA) + tuple(tuple(-x for x in u) for u in TETRA)
PHASE_INDEX = {
    (2, 0): 0,
    (1, 3): 1,
    (-1, 3): 2,
    (-2, 0): 3,
    (-1, -3): 4,
    (1, -3): 5,
}


def parity(p):
    inversions = sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
    return -1 if inversions % 2 else 1


def rotations():
    out = []
    for p in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            if parity(p) * signs[0] * signs[1] * signs[2] != 1:
                continue
            out.append(tuple(tuple(signs[i] if p[i] == j else 0
                                   for j in range(3)) for i in range(3)))
    return tuple(out)


def mat_vec(m, v):
    return tuple(sum(m[i][j] * v[j] for j in range(3)) for i in range(3))


def mat_mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def phase_data(m, u):
    """Return target oriented axis and exact phase t*pi/3 in Z/6."""
    up = mat_vec(m, u)
    # sqrt(2)*e1 = (-u_y,u_x,0)
    e1_num = (-u[1], u[0], 0)
    e1_target_num = (-up[1], up[0], 0)
    # sqrt(6)*e2 = (-u_z*u_x,-u_z*u_y,2)
    e2_target_num = (-up[2] * up[0], -up[2] * up[1], 2)
    me1 = mat_vec(m, e1_num)
    # cos(phi)=C/2; sin(phi)=S/(2*sqrt(3))
    c2 = dot(me1, e1_target_num)
    sn = dot(me1, e2_target_num)
    key = (c2, sn)
    assert key in PHASE_INDEX, (u, up, key)
    return up, PHASE_INDEX[key]


def audit():
    group = rotations()
    assert len(group) == 24 and len(set(group)) == 24
    group_set = set(group)
    assert all(mat_mul(a, b) in group_set for a in group for b in group)

    axis_set = set(AXES)
    assert len(axis_set) == 8
    for g in group:
        assert {mat_vec(g, u) for u in AXES} == axis_set

    # The six possible frame phases are exactly multiples of 60 degrees.
    phase_values = set()
    for g in group:
        for u in AXES:
            up, t = phase_data(g, u)
            assert up in axis_set
            phase_values.add(t)
    assert phase_values == set(range(6))

    # Cocycle law: phi(gh,u)=phi(g,h.u)+phi(h,u) in Z/6.
    for g in group:
        for h in group:
            gh = mat_mul(g, h)
            for u in AXES:
                hu, th = phase_data(h, u)
                _, tg = phase_data(g, hu)
                _, tgh = phase_data(gh, u)
                assert tgh == (tg + th) % 6

    base = AXES[0]
    panel_orbit = set()
    edge_orbit = set()
    panel_stabilizer = 0
    edge_stabilizer = 0
    for g in group:
        target, t = phase_data(g, base)
        # A triangular panel is unchanged by a 120-degree phase shift.
        panel_orbit.add((target, t % 2))
        # An individual edge is a point in the triple cover: phase mod 360.
        edge_orbit.add((target, t))
        if target == base and t % 2 == 0:
            panel_stabilizer += 1
        if target == base and t == 0:
            edge_stabilizer += 1

    assert len(panel_orbit) == 8
    assert len(edge_orbit) == 24
    assert panel_stabilizer == 3
    assert edge_stabilizer == 1
    assert len(group) // panel_stabilizer == 8
    assert len(group) // edge_stabilizer == 24

    # Each oriented tetrahedral axis has exactly three rotations in its
    # stabilizer; their phases are 0, 120, and 240 degrees.
    for u in AXES:
        stabilizer_phases = sorted(phase_data(g, u)[1]
                                   for g in group if mat_vec(g, u) == u)
        assert stabilizer_phases == [0, 2, 4]

    return {
        "status": "PASS",
        "proper_rotations": 24,
        "group": "S4",
        "oriented_panel_axes": 8,
        "frame_phase_cocycle_values_pi_over_3": sorted(phase_values),
        "cocycle_law": "phi(gh,u)=phi(g,h.u)+phi(h,u) mod 6",
        "panel_phase_period_degrees": 120,
        "panel_orbit_size": len(panel_orbit),
        "panel_stabilizer_order": panel_stabilizer,
        "edge_phase_period_degrees": 360,
        "edge_orbit_size": len(edge_orbit),
        "edge_stabilizer_order": edge_stabilizer,
        "edge_bundle_over_panel_loop": "3-fold",
        "interpretation": (
            "S4 acts transitively on the eight panel paths; its lift to "
            "individual edge paths is free and transitive on 24 edge states."
        ),
    }


if __name__ == "__main__":
    result = audit()
    print("T312 S4–Jitterbug panel/edge phase-cocycle audit: PASS")
    for key, value in result.items():
        print(f"{key}: {value}")
