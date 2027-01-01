#!/usr/bin/env python3
"""GEOM-BB-32 exact Q6 link transport of the binocular invariant 4-form.

Uses the already documented two-axis spherical chart on the 6-cube. The
right-channel link is conjugated by M so every link commutes with the
order-four exchange E. This is an exchange-compatible connection, not the
original diagonal R+R connection unless the rotation commutes with M.
"""
from itertools import combinations, product
import sympy as sp

N = 6
I3 = sp.eye(3)
I6 = sp.eye(6)
M = sp.Matrix([[-1, -4, 8], [-4, -7, -4], [8, -4, -1]]) / 9
Z3 = sp.zeros(3)
E = Z3.row_join(M).col_join((-M).row_join(Z3))
I2 = sp.eye(2)

# Exact sample from the existing Q6 spherical chart:
# theta_0=pi/3, theta_1=pi/2, delta_phi=pi/4.
ALPHA = -sp.pi / 8


def mat_equal(A, B):
    return A.shape == B.shape and all(sp.simplify(A[i, j] - B[i, j]) == 0
                                      for i in range(A.rows) for j in range(A.cols))


def rot_z(angle):
    c, s = sp.cos(angle), sp.sin(angle)
    return sp.Matrix([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def block_transport(left):
    right = M * left * M
    return left.row_join(Z3).col_join(Z3.row_join(right))


def flip(x, axis):
    y = list(x)
    y[axis] ^= 1
    return tuple(y)


def positive_left_link(x, axis):
    if axis == 1 and x[0] == 0:
        return rot_z(ALPHA)
    return I3


def edge_transport(x, y):
    diff = [i for i in range(N) if x[i] != y[i]]
    if len(diff) != 1:
        raise ValueError("vertices are not adjacent")
    axis = diff[0]
    if x[axis] == 0 and y[axis] == 1:
        left = positive_left_link(x, axis)
    else:
        left = positive_left_link(y, axis).T
    return block_transport(left)


def path_product(edges):
    out = I6
    for U in edges:
        out = out * U
    return out


def plaquette_vertices(base, a, b):
    return (base, flip(base, a), flip(flip(base, a), b),
            flip(base, b))


def plaquette_holonomy(base, a, b):
    v0, v1, v2, v3 = plaquette_vertices(base, a, b)
    return path_product([
        edge_transport(v0, v1), edge_transport(v1, v2),
        edge_transport(v2, v3), edge_transport(v3, v0)
    ])


def cube_boundary(base, a, b, c):
    # Oriented cubical boundary, with the same convention as the existing
    # Q6 discrete-sphere audit.
    p_bc_a = plaquette_holonomy(flip(base, a), b, c)
    p_bc = plaquette_holonomy(base, b, c)
    p_ac = plaquette_holonomy(base, a, c)
    p_ac_b = plaquette_holonomy(flip(base, b), a, c)
    p_ab_c = plaquette_holonomy(flip(base, c), a, b)
    p_ab = plaquette_holonomy(base, a, b)
    return (p_bc_a * p_bc.T * p_ac.T * p_ac_b * p_ab_c * p_ab.T)


def xi_form():
    return {
        (0, 1, 2, 3): sp.Rational(1, 9),
        (0, 1, 2, 4): sp.Rational(4, 9),
        (0, 1, 2, 5): sp.Rational(-8, 9),
        (0, 3, 4, 5): sp.Integer(-1),
    }


def exterior_form_action(U, form):
    degree = len(next(iter(form)))
    out = {}
    basis = list(combinations(range(6), degree))
    for source, coeff in form.items():
        cols = list(source)
        for target in basis:
            rows = list(target)
            minor = U.extract(rows, cols).det()
            if minor:
                out[target] = sp.simplify(out.get(target, 0) + coeff * minor)
    return {k: v for k, v in out.items() if v != 0}


def form_sub(a, b):
    keys = set(a) | set(b)
    return {k: sp.simplify(a.get(k, 0) - b.get(k, 0))
            for k in keys if sp.simplify(a.get(k, 0) - b.get(k, 0)) != 0}


def run():
    vertices = list(product((0, 1), repeat=N))
    edges = [(x, flip(x, a)) for x in vertices for a in range(N)
             if x[a] == 0]
    squares = [(x, a, b) for a, b in combinations(range(N), 2)
               for x in vertices if x[a] == 0 and x[b] == 0]
    cubes = [(x, axes) for axes in combinations(range(N), 3)
             for x in vertices if all(x[a] == 0 for a in axes)]

    assert M.T == M and M * M == I3 and M.det() == 1
    assert E.T == -E and E * E == -I6 and E.det() == 1
    Xi = xi_form()
    assert exterior_form_action(E, Xi) == Xi

    link_exchange_errors = 0
    link_unitarity_errors = 0
    nontrivial_link_defects = 0
    max_link_form_defect_terms = 0
    for x, y in edges:
        U = edge_transport(x, y)
        if not mat_equal(U * E, E * U):
            link_exchange_errors += 1
        if not mat_equal(U.T * U, I6) or sp.simplify(U.det() - 1) != 0:
            link_unitarity_errors += 1
        transported = exterior_form_action(U, Xi)
        defect = form_sub(transported, Xi)
        if defect:
            nontrivial_link_defects += 1
            max_link_form_defect_terms = max(max_link_form_defect_terms,
                                             len(defect))

    square_identity = 0
    square_nontrivial = 0
    square_exchange_errors = 0
    active_axes = {}
    max_square_form_defect_terms = 0
    for x, a, b in squares:
        H = plaquette_holonomy(x, a, b)
        if mat_equal(H, I6):
            square_identity += 1
        else:
            square_nontrivial += 1
            active_axes[(a, b)] = active_axes.get((a, b), 0) + 1
            defect = form_sub(exterior_form_action(H, Xi), Xi)
            max_square_form_defect_terms = max(max_square_form_defect_terms,
                                               len(defect))
        if not mat_equal(H * E, E * H):
            square_exchange_errors += 1

    cube_errors = 0
    for x, axes in cubes:
        if not mat_equal(cube_boundary(x, *axes), I6):
            cube_errors += 1

    # A concrete obstruction to a globally parallel baseline section:
    # one active (0,1)-plaquette has holonomy Rz(pi/4) in the left channel,
    # and this does not fix the baseline e1. Hence no nonzero vector in that
    # chosen baseline line can be parallel around every loop.
    H_active = plaquette_holonomy((0, 0, 0, 0, 0, 0), 0, 1)
    baseline = sp.Matrix([1, 0, 0, 0, 0, 0])
    baseline_holonomy_defect = H_active * baseline - baseline

    # The original diagonal R+R link does not generally commute with E.
    R_active = rot_z(ALPHA)
    original_diagonal = block_transport(R_active)  # replaced below by R+R
    original_diagonal = R_active.row_join(Z3).col_join(Z3.row_join(R_active))
    original_connection_exchange_compatible = (
        mat_equal(original_diagonal * E, E * original_diagonal)
    )

    result = {
        "status": "PASS",
        "q6_vertices": len(vertices),
        "q6_edges": len(edges),
        "q6_square_plaquettes": len(squares),
        "q6_three_cubes": len(cubes),
        "link_transports": "U_e = diag(R_L, M R_L M)",
        "exchange_intertwining_link_failures": link_exchange_errors,
        "SO6_link_failures": link_unitarity_errors,
        "links_with_nonzero_constant_Xi_covariant_difference": nontrivial_link_defects,
        "plaquette_identity_count": square_identity,
        "plaquette_nontrivial_count": square_nontrivial,
        "nontrivial_plaquette_axes": {str(k): v for k, v in active_axes.items()},
        "plaquette_exchange_intertwining_failures": square_exchange_errors,
        "cubical_bianchi_boundary_failures": cube_errors,
        "active_plaquette_moves_baseline": not mat_equal(baseline_holonomy_defect, sp.zeros(6, 1)),
        "active_plaquette_baseline_defect_exact": [str(v) for v in baseline_holonomy_defect],
        "original_diagonal_R_plus_R_link_commutes_with_E": original_connection_exchange_compatible,
        "global_parallel_baseline_section_for_this_connection": False,
        "fano_GL32_equivariance_claimed": False,
        "interpretation": (
            "The link connection is exactly exchange-compatible and has "
            "16 nontrivial sampled curvature plaquettes. The constant "
            "binocular 4-form is not parallel; the active holonomy moves "
            "its baseline. A globally parallel baseline section is obstructed."
        ),
        "arithmetic": "exact SymPy algebraic numbers",
    }
    assert len(vertices) == 64 and len(edges) == 192
    assert len(squares) == 240 and len(cubes) == 160
    assert link_exchange_errors == 0 and link_unitarity_errors == 0
    assert nontrivial_link_defects == 16
    assert square_identity == 224 and square_nontrivial == 16
    assert active_axes == {(0, 1): 16}
    assert square_exchange_errors == 0 and cube_errors == 0
    assert not mat_equal(baseline_holonomy_defect, sp.zeros(6, 1))
    assert not original_connection_exchange_compatible
    return result


if __name__ == "__main__":
    print(run())
