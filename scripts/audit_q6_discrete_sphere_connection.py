#!/usr/bin/env python3
"""Audit the sampled spherical connection on the 6-cube Q6.

The graph/cell counts and plaquette angle identities are exact combinatorics.
An explicit 8x8 Clifford/Fock realization checks the represented transports.
This is a chosen (theta,phi) chart on two Q6 coordinate axes, not a canonical
map of the whole Q6 complex to the sphere.
"""
from __future__ import annotations

import itertools
import json
import math


N = 6
THETA0 = math.pi / 3
THETA1 = math.pi / 2
DPHI = math.pi / 4


def zeros(n):
    return [[0j for _ in range(n)] for _ in range(n)]


def eye(n):
    out = zeros(n)
    for i in range(n):
        out[i][i] = 1+0j
    return out


def mm(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def kron(a, b):
    out = zeros(len(a)*len(b))
    for i in range(len(a)):
        for j in range(len(a[0])):
            for k in range(len(b)):
                for ell in range(len(b[0])):
                    out[i*len(b)+k][j*len(b[0])+ell] = a[i][j]*b[k][ell]
    return out


def add(a, b):
    return [[a[i][j]+b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def scale(s, a):
    return [[s*a[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def dagger(a):
    return [[a[j][i].conjugate() for j in range(len(a))]
            for i in range(len(a[0]))]


def max_error(a, b):
    return max(abs(a[i][j]-b[i][j])
               for i in range(len(a)) for j in range(len(a[0])))


def pauli():
    I = [[1+0j, 0j], [0j, 1+0j]]
    X = [[0j, 1+0j], [1+0j, 0j]]
    Y = [[0j, -1j], [1j, 0j]]
    Z = [[1+0j, 0j], [0j, -1+0j]]
    return I, X, Y, Z


def clifford6():
    I, X, Y, Z = pauli()
    return [
        kron(kron(X, I), I), kron(kron(Y, I), I),
        kron(kron(Z, X), I), kron(kron(Z, Y), I),
        kron(kron(Z, Z), X), kron(kron(Z, Z), Y),
    ]


def spin_exp(alpha, b12, b45, identity):
    # exp(alpha Lz), Lz=-(b12+b45)/2, commuting bivectors square to -I.
    c, s = math.cos(alpha/2), -math.sin(alpha/2)
    f12 = add(scale(c, identity), scale(s, b12))
    f45 = add(scale(c, identity), scale(s, b45))
    return mm(f12, f45)


def vertex(bits):
    return tuple(bits)


def flip(x, axis):
    y = list(x)
    y[axis] ^= 1
    return tuple(y)


def theta(x):
    return THETA0 if x[0] == 0 else THETA1


def positive_link(x, axis, b12, b45, identity):
    if axis == 1:  # azimuthal segment at the current latitude
        return spin_exp(-DPHI*math.cos(theta(x)), b12, b45, identity)
    return identity


def edge_transport(x, y, b12, b45, identity):
    diff = [i for i in range(N) if x[i] != y[i]]
    if len(diff) != 1:
        raise ValueError("vertices are not adjacent")
    axis = diff[0]
    if x[axis] == 0 and y[axis] == 1:
        return positive_link(x, axis, b12, b45, identity)
    return dagger(positive_link(y, axis, b12, b45, identity))


def plaquette_vertices(base, a, b):
    return (base, flip(base, a), flip(flip(base, a), b),
            flip(base, b))


def plaquette_holonomy(base, a, b, b12, b45, identity):
    v0, v1, v2, v3 = plaquette_vertices(base, a, b)
    return mm(mm(mm(edge_transport(v0, v1, b12, b45, identity),
                     edge_transport(v1, v2, b12, b45, identity)),
                 edge_transport(v2, v3, b12, b45, identity)),
             edge_transport(v3, v0, b12, b45, identity))


def run():
    gamma = clifford6()
    I8 = eye(8)
    b12, b45 = mm(gamma[0], gamma[1]), mm(gamma[3], gamma[4])

    vertices = list(itertools.product((0, 1), repeat=N))
    edges = []
    for x in vertices:
        for a in range(N):
            if x[a] == 0:
                edges.append((x, flip(x, a)))

    plaquettes = []
    for a in range(N):
        for b in range(a+1, N):
            for x in vertices:
                if x[a] == 0 and x[b] == 0:
                    plaquettes.append((x, a, b))

    cubes = []
    for axes in itertools.combinations(range(N), 3):
        for x in vertices:
            if all(x[a] == 0 for a in axes):
                cubes.append((x, axes))

    active = []
    inactive_errors = []
    active_errors = []
    unitary_errors = []
    for x, a, b in plaquettes:
        U = plaquette_holonomy(x, a, b, b12, b45, I8)
        if (a, b) == (0, 1):
            active.append((x, U))
            expected_angle = DPHI*(math.cos(THETA0)-math.cos(THETA1))
            expected = spin_exp(expected_angle, b12, b45, I8)
            active_errors.append(max_error(U, expected))
        else:
            inactive_errors.append(max_error(U, I8))
        unitary_errors.append(max_error(mm(dagger(U), U), I8))

    # Each cube has six face holonomies. In this Abelian subgroup they commute;
    # use the oriented boundary product and check identity for all 160 cubes.
    cube_errors = []
    for x, axes in cubes:
        a, b, c = axes
        # Boundary of [a,b,c]: P_bc(x+e_a) P_bc(x)^-1
        # times P_ac(x)^-1 P_ac(x+e_b)
        # times P_ab(x+e_c) P_ab(x)^-1.
        p_bc_a = plaquette_holonomy(flip(x, a), b, c, b12, b45, I8)
        p_bc = plaquette_holonomy(x, b, c, b12, b45, I8)
        p_ac = plaquette_holonomy(x, a, c, b12, b45, I8)
        p_ac_b = plaquette_holonomy(flip(x, b), a, c, b12, b45, I8)
        p_ab_c = plaquette_holonomy(flip(x, c), a, b, b12, b45, I8)
        p_ab = plaquette_holonomy(x, a, b, b12, b45, I8)
        boundary = mm(mm(mm(mm(mm(p_bc_a, dagger(p_bc)),
                                  dagger(p_ac)), p_ac_b),
                              p_ab_c), dagger(p_ab))
        cube_errors.append(max_error(boundary, I8))

    expected_angle = DPHI*(math.cos(THETA0)-math.cos(THETA1))
    # Integral of curvature F=-sin(theta)Lz dtheta wedge dphi:
    # - integral F = DPHI*(cos(theta0)-cos(theta1))*Lz.
    result = {
        "q6_vertices": len(vertices),
        "q6_edges": len(edges),
        "q6_square_plaquettes": len(plaquettes),
        "q6_three_cubes": len(cubes),
        "active_theta_phi_plaquettes": len(active),
        "inactive_plaquettes": len(plaquettes)-len(active),
        "theta0": THETA0,
        "theta1": THETA1,
        "delta_phi": DPHI,
        "active_plaquette_exponent_coefficient": expected_angle,
        "active_plaquette_flux_max_error": max(active_errors),
        "inactive_plaquette_identity_max_error": max(inactive_errors),
        "plaquette_unitarity_max_error": max(unitary_errors),
        "cubical_bianchi_max_error": max(cube_errors),
        "active_holonomy_nontrivial_distance": max_error(
            active[0][1], I8
        ) if active else 0.0,
        "connection_generator": "Lz = -(gamma1 gamma2 + gamma4 gamma5)/2",
        "chart_axes": {"theta": 0, "phi": 1, "spectators": [2, 3, 4, 5]},
        "canonical_q6_to_sphere_map_claimed": False,
    }
    assert len(vertices) == 64
    assert len(edges) == 192
    assert len(plaquettes) == 240
    assert len(cubes) == 160
    assert len(active) == 16
    assert result["active_plaquette_flux_max_error"] < 1e-10
    assert result["inactive_plaquette_identity_max_error"] < 1e-10
    assert result["plaquette_unitarity_max_error"] < 1e-10
    assert result["cubical_bianchi_max_error"] < 1e-10
    assert result["active_holonomy_nontrivial_distance"] > 1e-6
    return result


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
