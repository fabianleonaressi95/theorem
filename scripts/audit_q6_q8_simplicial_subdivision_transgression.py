#!/usr/bin/env python3
"""GEOM-BB-28: simplicial subdivision transgression of the Q8 -> V4 extension."""
from __future__ import annotations
from itertools import combinations, permutations
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_quaternion_q8_central_bianchi import (
    I, NEG_I, Q_I, Q_J, Q_K, CUBES, FACES, link, plaquette,
    central_2cochain, mul, inv,
)
from scripts.audit_q6_extension_cubical_transgression import project_q8
from scripts.audits.q6_b7_q6_equivariant_chain_map import audit_equivariant_chain_map

S0 = {0: I, 1: Q_I, 2: Q_J, 3: Q_K}


def _prod(items):
    out = I
    for item in items:
        out = mul(out, item)
    return out


def section(mask):
    """All eight normalized set-theoretic sections Q8 -> V4."""
    return {
        0: I,
        1: mul(NEG_I if mask & 1 else I, Q_I),
        2: mul(NEG_I if mask & 2 else I, Q_J),
        3: mul(NEG_I if mask & 4 else I, Q_K),
    }


def q_edge(channel, u, v):
    """Canonical Q8 lift on a monotone simplex edge, using increasing axes."""
    if u == v:
        return I
    if (u & ~v) == 0:
        current = u
        factors = []
        for d in range(6):
            if ((v >> d) & 1) and not ((u >> d) & 1):
                factors.append(link(channel, d, current))
                current |= 1 << d
        return _prod(factors)
    if (v & ~u) == 0:
        return inv(q_edge(channel, v, u))
    raise AssertionError(("non-comparable simplex edge", channel, u, v))


def triangle_holonomy(channel, tri):
    a, b, c = tri
    return mul(mul(q_edge(channel, a, b), q_edge(channel, b, c)),
               inv(q_edge(channel, a, c)))


def eta_triangle(channel, tri, section_map):
    """Central triangle defect H_Q8 * s(proj(H_Q8))^(-1)."""
    h = triangle_holonomy(channel, tri)
    p = project_q8(h)
    eta = mul(h, inv(section_map[p]))
    assert eta in (I, NEG_I)
    return eta


def eta_square(channel, base, a, b, section_map):
    h = plaquette(channel, base, a, b)
    return mul(h, inv(section_map[project_q8(h)]))


def b_square(channel, base, a, b):
    return central_2cochain(channel, base, a, b)


def b_triangle(channel, tri):
    """Subdivision of cubical B, supported on the second triangle of each square."""
    st = tuple(sorted(tri))
    varying = set()
    for x, y in combinations(st, 2):
        varying.update(d for d in range(6) if ((x >> d) & 1) != ((y >> d) & 1))
    if len(varying) != 2:
        return I
    a, b = sorted(varying)
    base = st[0] & st[1] & st[2]
    v0, v2, v3 = base, base | (1 << b), base | (1 << a) | (1 << b)
    if st == (v0, v2, v3):
        return b_square(channel, base, a, b)
    return I


def d2_simplicial(cochain, tetra):
    a, b, c, d = tetra
    faces = ((b, c, d), (a, c, d), (a, b, d), (a, b, c))
    signs = (1, -1, 1, -1)
    out = I
    for face, sign in zip(faces, signs):
        value = cochain(face)
        out = mul(out, value if sign == 1 else inv(value))
    return out


def d2_cubical(face_cochain, base, axes):
    out = I
    for position, missing in enumerate(axes):
        a, b = tuple(d for d in axes if d != missing)
        for upper in (False, True):
            face_base = base | ((1 << missing) if upper else 0)
            value = face_cochain(face_base, a, b)
            sign = ((-1) ** position) if upper else -((-1) ** position)
            out = mul(out, value if sign == 1 else inv(value))
    return out


def permutation_sign(seq):
    inversions = sum(seq[i] > seq[j] for i in range(len(seq)) for j in range(i + 1, len(seq)))
    return -1 if inversions % 2 else 1


def cube_tetrahedra(base, axes):
    out = []
    for perm in permutations(axes):
        vertices = [base]
        current = base
        for d in perm:
            current |= 1 << d
            vertices.append(current)
        out.append((tuple(vertices), permutation_sign(perm)))
    return out


def add_simplex(chain, ordered_vertices, coefficient):
    key = tuple(sorted(ordered_vertices))
    chain[key] = chain.get(key, 0) + coefficient * permutation_sign(ordered_vertices)
    if chain[key] == 0:
        del chain[key]


def boundary_of_simplicial_chain(chain, degree):
    out = {}
    for simplex, coefficient in chain.items():
        for i in range(degree + 1):
            face = simplex[:i] + simplex[i + 1:]
            add_simplex(out, face, coefficient * ((-1) ** i))
    return out


def subdivision_square(base, axes):
    a, b = axes
    v0 = base
    v1 = base | (1 << a)
    v2 = base | (1 << b)
    v3 = base | (1 << a) | (1 << b)
    out = {}
    add_simplex(out, (v0, v1, v3), 1)
    add_simplex(out, (v0, v3, v2), 1)
    return out


def subdivision_cube(base, axes):
    out = {}
    for perm in permutations(axes):
        vertices = [base]
        current = base
        for d in perm:
            current |= 1 << d
            vertices.append(current)
        add_simplex(out, tuple(vertices), permutation_sign(perm))
    return out


def cubical_boundary_subdivided(base, axes):
    out = {}
    for position, missing in enumerate(axes):
        rest = tuple(d for d in axes if d != missing)
        sign = (-1) ** position
        for face, coeff in subdivision_square(base | (1 << missing), rest).items():
            out[face] = out.get(face, 0) + sign * coeff
        for face, coeff in subdivision_square(base, rest).items():
            out[face] = out.get(face, 0) - sign * coeff
    return {k: v for k, v in out.items() if v}


def pushforward_2(cochain, base, axes):
    """Evaluate a simplicial 2-cochain on the oriented two-triangle subdivision."""
    a, b = axes
    v0, v1 = base, base | (1 << a)
    v2, v3 = base | (1 << b), base | (1 << a) | (1 << b)
    return mul(cochain((v0, v1, v3)), cochain((v0, v3, v2)))


def pushforward_3_of_d(cochain, base, axes):
    """Evaluate d(cochain) on the signed staircase subdivision of a cube."""
    out = I
    for tetra, orientation in cube_tetrahedra(base, axes):
        value = d2_simplicial(cochain, tetra)
        out = mul(out, value if orientation == 1 else inv(value))
    return out


def cube_boundary_faces(base, axes):
    a, b, c = axes
    return (
        (base | (1 << a), (b, c), 1),
        (base, (b, c), -1),
        (base | (1 << b), (a, c), -1),
        (base, (a, c), 1),
        (base | (1 << c), (a, b), 1),
        (base, (a, b), -1),
    )


def b7_image_cycle_faces():
    return cube_boundary_faces(0, (0, 1, 2)) + tuple(
        (base, axes, -sign)
        for base, axes, sign in cube_boundary_faces(0, (3, 4, 5))
    )


def audit():
    chain_map_checks = face_subdivision_checks = 0
    cube_eta_checks = cube_b_checks = 0
    tetra_checks = tetra_eta_b_disagreements = 0
    b7_pairing_checks = 0
    pairing = {}

    # Integer chain identity: boundary(Sd_3 cube) = Sd_2(boundary cube).
    for base, axes in CUBES:
        lhs = boundary_of_simplicial_chain(subdivision_cube(base, axes), 3)
        rhs = cubical_boundary_subdivided(base, axes)
        assert lhs == rhs
        chain_map_checks += 1

    # Factor-set transgression on all eight sections, both Q8 channels.
    for mask in range(8):
        sec = section(mask)
        for channel in ("L", "R"):
            tri_eta = lambda tri, ch=channel, s=sec: eta_triangle(ch, tri, s)
            tri_b = lambda tri, ch=channel: b_triangle(ch, tri)

            for base, axes in FACES:
                projected = pushforward_2(tri_eta, base, axes)
                direct = eta_square(channel, base, axes[0], axes[1], sec)
                assert projected == direct
                face_subdivision_checks += 1

            for base, axes in CUBES:
                p3_eta = pushforward_3_of_d(tri_eta, base, axes)
                cube_eta = d2_cubical(
                    lambda x, a, b, ch=channel, s=sec: eta_square(ch, x, a, b, s),
                    base, axes
                )
                assert p3_eta == cube_eta
                cube_eta_checks += 1

                p3_b = pushforward_3_of_d(tri_b, base, axes)
                cube_b = d2_cubical(
                    lambda x, a, b, ch=channel: b_square(ch, x, a, b),
                    base, axes
                )
                assert p3_b == cube_b
                assert p3_eta == p3_b
                cube_b_checks += 1

                for tetra, orientation in cube_tetrahedra(base, axes):
                    de = d2_simplicial(tri_eta, tetra)
                    db = d2_simplicial(tri_b, tetra)
                    tetra_checks += 1
                    if de != db:
                        tetra_eta_b_disagreements += 1

    # T386.7: the weighted B7 fundamental class maps to z = d[c012]-d[c345].
    b7_chain = audit_equivariant_chain_map()
    assert b7_chain["chain_map"] and b7_chain["exchange_equivariant"]
    z_faces = b7_image_cycle_faces()
    for mask in range(8):
        sec = section(mask)
        parity = 0
        nontrivial = 0
        for base, axes, coefficient in z_faces:
            channel = "L" if axes[0] < 3 else "R"
            value = eta_square(channel, base, axes[0], axes[1], sec)
            bit = int(value == NEG_I)
            parity = (parity + coefficient * bit) % 2
            nontrivial += bit
        assert parity == 0
        pairing[str(mask)] = {
            "nontrivial_face_values_on_z": nontrivial,
            "pairing_mod2": parity
        }
        b7_pairing_checks += 1

    assert chain_map_checks == 160
    assert face_subdivision_checks == 3840
    assert cube_eta_checks == 2560
    assert cube_b_checks == 2560
    assert tetra_checks == 15360
    assert tetra_eta_b_disagreements == 640
    assert b7_pairing_checks == 8

    return {
        "audit": "GEOM_BB_28_Q8_SIMPLICIAL_SUBDIVISION_TRANSGRESSION",
        "status": "PASS",
        "subdivision": {
            "square": "each oriented square -> [v0,v1,v3] + [v0,v3,v2]",
            "cube": "each oriented cube -> signed sum of 6 staircase tetrahedra",
            "boundary_chain_map_checks": chain_map_checks,
            "face_cochain_pushforward_checks_all_sections_channels": face_subdivision_checks,
            "tetrahedron_d_eta_pushforward_equals_cubical_d_eta": cube_eta_checks,
            "tetrahedron_dB_pushforward_equals_cubical_dB": cube_b_checks,
            "section_independent_3_defect_pushforward_checks": cube_eta_checks,
            "tetrahedron_d_eta_vs_dB_local_disagreements": tetra_eta_b_disagreements,
            "tetrahedron_face_boundary_evaluations": tetra_checks,
            "status": "EXACT_CERTIFICATE"
        },
        "B7_T386_7_chain_bridge": {
            "existing_chain_map_audit": b7_chain,
            "image_of_weighted_fundamental_cycle": "z = boundary(cube_012) - boundary(cube_345)",
            "section_pairing_checks": b7_pairing_checks,
            "pairing_by_normalized_section": pairing,
            "conclusion": "the Z2 face obstruction pairs trivially with the B7 fundamental-class image for all eight normalized sections",
            "status": "EXACT_CERTIFICATE"
        },
        "epistemic": {
            "simplicial_subdivision_cochain_map": "EXACT_CERTIFICATE",
            "Q8_factor_set_face_transgression": "EXACT_CERTIFICATE (GEOM-BB-27)",
            "section_independent_cubical_3_obstruction": "EXACT_CERTIFICATE for this Q6 connection",
            "B7_fundamental_class_obstruction_pairing": "EXACT_CERTIFICATE",
            "B7_Cartan_R2_torsion_operator_identification": "OPEN: coefficient systems and degrees differ; no canonical comparison map supplied",
            "B7_T381": "OPEN: exact operator/domain/codomain definition not identified in the source dossier"
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
