#!/usr/bin/env python3
"""Finite audit of the pure-gauge U(1) connection induced by T143 phases."""

import cmath
import math

N = 64
MASK = 7
FIXED = {
    2: cmath.exp(5j * math.pi / 3),
    3: 1.0 + 0.0j,
    9: cmath.exp(4j * math.pi / 3),
}
VESICA_CYCLE = (3, 14, 5, 4, 9, 2)


def representatives():
    return tuple(g for g in range(N) if g < (g ^ MASK))


def build_phase_field():
    reps = representatives()
    free = [r for r in reps if r not in FIXED]
    # Deterministic non-special values; flatness must hold for all choices.
    angles = {r: 0.173 * (k + 1) for k, r in enumerate(free)}
    u = [0j] * N
    for r in reps:
        if r in FIXED:
            value = FIXED[r]
        else:
            value = cmath.exp(1j * angles[r])
        u[r] = value
        u[r ^ MASK] = -value
    return u, angles


def edge_transport(u, g, h):
    return u[g].conjugate() * u[h]


def q6_edges_directed():
    for g in range(N):
        for i in range(6):
            yield g, g ^ (1 << i)


def square_faces():
    # One representative per square, with the two varying bits set to zero.
    for i in range(6):
        for j in range(i + 1, 6):
            for g in range(N):
                if (g & (1 << i)) == 0 and (g & (1 << j)) == 0:
                    yield g, i, j


def square_holonomy(u, g, i, j):
    gi, gj, gij = g ^ (1 << i), g ^ (1 << j), g ^ (1 << i) ^ (1 << j)
    return (
        edge_transport(u, g, gi)
        * edge_transport(u, gi, gij)
        * edge_transport(u, gij, gj)
        * edge_transport(u, gj, g)
    )


def cycle_holonomy(u):
    product = 1.0 + 0.0j
    edge_values = []
    for j, g in enumerate(VESICA_CYCLE):
        h = VESICA_CYCLE[(j + 1) % len(VESICA_CYCLE)]
        value = edge_transport(u, g, h)
        edge_values.append(value)
        product *= value
    return edge_values, product


def run_audit():
    u, angles = build_phase_field()
    edge_count = 0
    anti_twin_error = 0.0
    for g, h in q6_edges_directed():
        edge_count += 1
        anti_twin_error = max(
            anti_twin_error,
            abs(edge_transport(u, g ^ MASK, h ^ MASK) - edge_transport(u, g, h)),
        )

    faces = list(square_faces())
    square_errors = [abs(square_holonomy(u, g, i, j) - 1) for g, i, j in faces]
    vesica_edges, vesica_holonomy = cycle_holonomy(u)
    expected_edge = cmath.exp(1j * math.pi / 3)
    vesica_edge_error = max(abs(value - expected_edge) for value in vesica_edges)

    result = {
        "anti_twin_representative_count": len(representatives()),
        "free_phase_count": len(angles),
        "directed_q6_edge_count": edge_count,
        "q6_square_count": len(faces),
        "anti_twin_transport_invariance_max_error": anti_twin_error,
        "max_square_holonomy_error_from_one": max(square_errors),
        "vesica_cycle": VESICA_CYCLE,
        "vesica_edge_transport_max_error_from_exp_i_pi_over_3": vesica_edge_error,
        "vesica_cycle_holonomy": [vesica_holonomy.real, vesica_holonomy.imag],
        "classification": "EXACT_CERTIFICATE (algebraic identity; floating audit)",
    }
    assert len(representatives()) == 32
    assert len(angles) == 29
    assert edge_count == 384
    assert len(faces) == 240
    assert anti_twin_error < 1e-10
    assert max(square_errors) < 1e-10
    assert vesica_edge_error < 1e-10
    assert abs(vesica_holonomy - 1) < 1e-10
    return result


if __name__ == "__main__":
    for key, value in run_audit().items():
        print(f"{key}: {value}")
