#!/usr/bin/env python3
"""Exact H3-in-D6, Q6-corner orbit, and Lorentzian representation audit.

The generators follow Al-Siyabi, Koca & Koca (2020), Symmetry 12, 1983,
eqs. (1), (3), (5)-(7): R1=r1*r5, R2=r2*r4, R3=r3*r6.
"""
from __future__ import annotations

import collections
import itertools
import json

import sympy as sp

TAU = sp.Symbol("tau")
SIGMA = 1 - TAU


def signed_adjacent_swap(i: int, signed: bool = False) -> sp.Matrix:
    m = sp.eye(6)
    m[i - 1, i - 1] = m[i, i] = 0
    m[i - 1, i] = m[i, i - 1] = -1 if signed else 1
    return m


def h3_d6_generators() -> list[sp.Matrix]:
    r = [None] + [signed_adjacent_swap(i) for i in range(1, 6)]
    r6 = signed_adjacent_swap(5, signed=True)
    return [r[1] * r[5], r[2] * r[4], r[3] * r6]


def qtau_reduce(x):
    x = sp.cancel(x)
    num, den = sp.fraction(x)
    poly = TAU**2 - TAU - 1
    return sp.cancel(sp.rem(num, poly, TAU) / sp.rem(den, poly, TAU))


def qtau_zero(m: sp.Matrix) -> bool:
    return all(qtau_reduce(x) == 0 for x in m)


def qtau_key(m: sp.Matrix) -> tuple[str, ...]:
    return tuple(str(qtau_reduce(x)) for x in m)


def h3_parallel_generators() -> list[sp.Matrix]:
    # The golden 3D representation, eq. (6) of the cited paper.
    return [
        sp.diag(-1, 1, 1),
        sp.Rational(1, 2) * sp.Matrix([
            [1, -SIGMA, -TAU],
            [-SIGMA, TAU, 1],
            [-TAU, 1, SIGMA],
        ]),
        sp.diag(1, 1, -1),
    ]


def parallel_projection() -> sp.Matrix:
    # First three columns of the D6 orthogonal decomposition matrix, eq. (5).
    m = sp.Matrix([
        [1, TAU, 0, TAU, -1, 0],
        [-1, TAU, 0, -TAU, -1, 0],
        [0, 1, TAU, 0, TAU, -1],
        [0, 1, -TAU, 0, TAU, 1],
        [TAU, 0, 1, -1, 0, TAU],
        [-TAU, 0, 1, 1, 0, TAU],
    ])
    return m[:, :3].T


def closure(generators: list[sp.Matrix], algebraic: bool = False) -> dict:
    ident = sp.eye(generators[0].rows)
    key = qtau_key if algebraic else lambda m: tuple(int(x) for x in m)
    found = {key(ident): ident}
    queue = collections.deque([ident])
    while queue:
        g = queue.popleft()
        for h in generators:
            z = g * h
            if algebraic:
                z = z.applyfunc(qtau_reduce)
            k = key(z)
            if k not in found:
                found[k] = z
                queue.append(z)
    return found


def d6_root_basis() -> sp.Matrix:
    # Columns alpha_i=e_i-e_{i+1}, i=1,...,5, and alpha_6=e_5+e_6.
    l = sp.zeros(6)
    for i in range(5):
        l[i, i] = 1
        l[i + 1, i] = -1
    l[4, 5] = l[5, 5] = 1
    return l


def e10_gram() -> sp.Matrix:
    s = 2 * sp.eye(10)
    for i in range(7):
        s[i, i + 1] = s[i + 1, i] = -1
    s[1, 8] = s[8, 1] = -1
    s[8, 9] = s[9, 8] = -1
    return s


def reflection(g: sp.Matrix, i: int) -> sp.Matrix:
    r = sp.eye(g.rows)
    r[i, :] -= g[i, :]
    return r


def run_audit() -> dict:
    g6 = h3_d6_generators()
    gp = h3_parallel_generators()
    p = parallel_projection()
    l = d6_root_basis()

    # H3 Coxeter relations: edge labels 3, 5, 2.
    relations = (
        all(g*g == sp.eye(6) for g in g6)
        and (g6[0]*g6[1])**3 == sp.eye(6)
        and (g6[1]*g6[2])**5 == sp.eye(6)
        and (g6[2]*g6[0])**2 == sp.eye(6)
    )
    golden_intertwiner = all(
        qtau_zero(p*g-h*p) for g, h in zip(g6, gp)
    )
    p_perp = p.applyfunc(lambda x: x.subs(TAU, SIGMA))
    gp_perp = [h.applyfunc(lambda x: x.subs(TAU, SIGMA)) for h in gp]
    conjugate_intertwiner = all(
        qtau_zero(p_perp*g-h*p_perp) for g, h in zip(g6, gp_perp)
    )

    group6 = closure(g6)
    group3 = closure(gp, algebraic=True)
    signed_permutations = all(
        all(sum(x != 0 for x in row) == 1 for row in h.tolist())
        and all(sum(x != 0 for x in col) == 1 for col in h.T.tolist())
        and sum(x == -1 for x in h) % 2 == 0
        for h in group6.values()
    )

    # The 64 Q6 corners (±1)^6 are in D6 and decompose into four H3 orbits.
    corners = list(itertools.product([-1, 1], repeat=6))
    unseen = set(corners)
    orbit_sizes = []
    while unseen:
        v = min(unseen)
        orbit = {
            tuple(int(x) for x in h*sp.Matrix(v))
            for h in group6.values()
        }
        orbit_sizes.append(len(orbit))
        unseen -= orbit
    orbit_sizes.sort()

    # Embed the standard D6 simple roots into E10 on nodes [4,3,2,1,0,8].
    s = e10_gram()
    a = sp.eye(10)[:, [4, 3, 2, 1, 0, 8]]
    b = sp.Matrix([
        [0, 0, 1, -1], [0, 0, 2, -2], [0, 0, 2, -3],
        [0, 0, 2, -4], [0, 0, 2, -5], [0, 0, 2, -6],
        [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 2],
    ])
    g_d6 = a.T*s*a
    e10_simple = [reflection(s, i) for i in [4, 3, 2, 1, 0, 8]]
    ge10 = [
        e10_simple[0]*e10_simple[4],
        e10_simple[1]*e10_simple[3],
        e10_simple[2]*e10_simple[5],
    ]
    d6_simple = [reflection(g_d6, i) for i in range(6)]
    coeff_generators = [
        d6_simple[0]*d6_simple[4],
        d6_simple[1]*d6_simple[3],
        d6_simple[2]*d6_simple[5],
    ]
    # The orthonormal-coordinate signed permutations and simple-root matrices agree.
    d6_action_matches = all(
        c == l.inv()*g*l for c, g in zip(coeff_generators, g6)
    )
    e10_action_matches = all(
        h*a == a*c for h, c in zip(ge10, coeff_generators)
    )
    fixes_minkowski = all(h*b == b for h in ge10)

    corner_integral = True
    corner_equivariant = True
    embedded = set()
    for v0 in corners:
        v = sp.Matrix(v0)
        c = l.inv()*v
        corner_integral &= all(x.q == 1 for x in c)
        x10 = a*c
        embedded.add(tuple(int(x) for x in x10))
        for g, h in zip(g6, ge10):
            corner_equivariant &= h*x10 == a*(l.inv()*(g*v))

    # H3's orientation-preserving subgroup is A5 (60 elements).
    det_plus = [
        h for h in group3.values() if qtau_reduce(h.det()) == 1
    ]
    eta = sp.diag(1, 1, 1, -1)
    lorentz = all(
        qtau_zero(sp.diag(h, 1).T*eta*sp.diag(h, 1)-eta)
        and qtau_reduce(sp.diag(h, 1).det()) == 1
        for h in det_plus
    )
    stacked = (gp[0]-sp.eye(3)).col_join(
        (gp[1]-sp.eye(3)).col_join(gp[2]-sp.eye(3))
    )

    checks = {
        "H3_Coxeter_relations_exact": relations,
        "H3_embeds_in_W_D6_with_order_120": len(group6) == 120,
        "all_H3_6D_matrices_are_even_signed_permutations": signed_permutations,
        "golden_3D_representation_has_order_120": len(group3) == 120,
        "golden_projection_is_exact_intertwiner": golden_intertwiner,
        "Galois_conjugate_projection_is_exact_intertwiner": conjugate_intertwiner,
        "Q6_corners_all_belong_to_D6": corner_integral,
        "Q6_corners_embed_equivariantly_in_E10_D6_parabolic": (
            len(embedded) == 64 and corner_equivariant
        ),
        "Q6_H3_orbit_sizes_are_12_12_20_20": orbit_sizes == [12, 12, 20, 20],
        "E10_parabolic_H3_action_fixes_Minkowski_complement": (
            d6_action_matches and e10_action_matches and fixes_minkowski
        ),
        "orientation_preserving_lorentz_subgroup_order_60": len(det_plus) == 60,
        "A5_embeds_in_SO_plus_3_1": lorentz,
        "no_nonzero_intertwiner_to_trivial_parabolic_action": stacked.rank() == 3,
    }
    return {
        "checks": checks,
        "all_exact_checks_pass": all(checks.values()),
        "group_order_H3": len(group6),
        "Q6_corner_H3_orbit_sizes": orbit_sizes,
        "D6_parabolic_E10_nodes_in_standard_D6_order": [4, 3, 2, 1, 0, 8],
        "H3_generator_words_in_D6_reflections": ["r1*r5", "r2*r4", "r3*r6"],
        "H3_relations": ["R_i^2=1", "(R1 R2)^3=1", "(R2 R3)^5=1", "(R3 R1)^2=1"],
        "golden_field": "Q(sqrt(5)); tau=(1+sqrt(5))/2; sigma=1-tau",
        "orientation_preserving_subgroup": "A5, order 60",
        "Lorentz_metric": "diag(1,1,1,-1)",
        "interpretation": {
            "exact": "H3 of order 120 embeds in W(D6); the golden and Galois-conjugate 3D representations are exact intertwiners; the 64 Q6 sign-corners embed equivariantly in the E10 D6 parabolic and split into H3 orbits 12+12+20+20.",
            "Lorentzian": "A5 acts faithfully in SO+(3,1) by adjoining a fixed timelike coordinate to the golden 3D rotation representation; this induces the icosahedral action on S2.",
            "scope": "The specific parabolic W(D6) inside W(E10) fixes the Lorentzian complement pointwise. Thus this nontrivial A5 Lorentz representation is an abstract/induced representation, not the action inherited from that parabolic subgroup. The common fixed space of the golden 3D H3 representation is zero, so no nonzero spatial intertwiner to the trivial parabolic action exists.",
            "Q6_decomposition": "The orbit split 12+12+20+20 is distinct from the separate 1+7+7+49 graded decomposition."
        }
    }


def main() -> None:
    result = run_audit()
    print(json.dumps(result, indent=2))
    if not result["all_exact_checks_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
