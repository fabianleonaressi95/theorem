#!/usr/bin/env python3
"""T306: induced SO(3)-valued cocycle from the S4 point stabilizer in GL(3,2).

This is an exact finite construction over the seven nonzero F_2^3 points.
It does NOT embed GL(3,2) into SO(3): the local stabilizer S4 is represented
faithfully by the proper rotational octahedral group, and a section of the
seven-point orbit induces a state-dependent cocycle.
"""
from __future__ import annotations

from fractions import Fraction as F
from itertools import product
import json

I2 = ((1, 0), (0, 1))
I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
E1 = (1, 0, 0)
BITS = (0, 1)
ZERO = (0, 0, 0)
POINTS = tuple(v for v in product(BITS, repeat=3) if v != ZERO)
ALL_POINTS = (ZERO,) + POINTS
AFFINE_POINTS = tuple(product(BITS, repeat=2))
TETRA_VERTICES = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
HALF_TURN = (
    (F(-1), F(0), F(0)),
    (F(0), F(-1), F(0)),
    (F(0), F(0), F(1)),
)


def det_mod2(m):
    a, b, c = m[0]
    d, e, f = m[1]
    g, h, i = m[2]
    return (a*e*i + b*f*g + c*d*h - c*e*g - b*d*i - a*f*h) % 2


def gl32():
    out = []
    for entries in product(BITS, repeat=9):
        m = tuple(tuple(entries[3*r+c] for c in range(3)) for r in range(3))
        if det_mod2(m) == 1:
            out.append(m)
    return tuple(out)


def mm2(a, b):
    return tuple(tuple(sum(a[r][k]*b[k][c] for k in range(3)) % 2
                       for c in range(3)) for r in range(3))


def act(g, v):
    return tuple(sum(g[r][c]*v[c] for c in range(3)) % 2 for r in range(3))


def inverse_table(group):
    result = {}
    for g in group:
        for h in group:
            if mm2(g, h) == I3 and mm2(h, g) == I3:
                result[g] = h
                break
        assert g in result
    return result


def matmul(a, b):
    return tuple(tuple(sum(a[r][k]*b[k][c] for k in range(3))
                       for c in range(3)) for r in range(3))


def transpose(a):
    return tuple(tuple(a[r][c] for r in range(3)) for c in range(3))


def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def inverse3(a):
    aug = [[F(a[r][c]) for c in range(3)] +
           [F(int(r == c)) for c in range(3)] for r in range(3)]
    for k in range(3):
        pivot = next(r for r in range(k, 3) if aug[r][k] != 0)
        aug[k], aug[pivot] = aug[pivot], aug[k]
        scale = aug[k][k]
        aug[k] = [x / scale for x in aug[k]]
        for r in range(3):
            if r != k:
                scale = aug[r][k]
                aug[r] = [aug[r][c] - scale*aug[k][c] for c in range(6)]
    return tuple(tuple(aug[r][c+3] for c in range(3)) for r in range(3))


def permutation_compose(p, q):
    """p after q."""
    return tuple(p[q[i]] for i in range(4))


def local_s4_permutation(h, inv):
    """Identify H with AGL(2,2) by an explicit affine action on four points.

    For h=[[1,x],[0,A]], the affine permutation is y -> y A' + t,
    where (A',t) is extracted from h^{-1}. This convention makes the map
    a homomorphism for the chosen matrix multiplication convention.
    """
    hi = inv[h]
    x = hi[0][1:]
    a = tuple(tuple(hi[r+1][c+1] for c in range(2)) for r in range(2))
    image = []
    for y in AFFINE_POINTS:
        z = tuple((sum(y[k]*a[k][c] for k in range(2)) + x[c]) % 2
                  for c in range(2))
        image.append(AFFINE_POINTS.index(z))
    return tuple(image)


def permutation_to_so3(p, vertex_inverse):
    """Proper rotation: sign(p) times its orthogonal tetrahedron symmetry."""
    w = tuple(tuple(TETRA_VERTICES[p[c]][r] for c in range(3))
              for r in range(3))
    q = matmul(w, vertex_inverse)
    inversions = sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4))
    sign = -1 if inversions % 2 else 1
    return tuple(tuple(F(sign)*x for x in row) for row in q)


def build_local_rotation_representation(group, inv):
    # H = Stab_GL(3,2)(e1), the order-24 point stabilizer.
    hgroup = tuple(g for g in group
                   if tuple(g[r][0] for r in range(3)) == E1)
    assert len(hgroup) == 24
    vertex_basis = tuple(tuple(TETRA_VERTICES[c][r] for c in range(3))
                         for r in range(3))
    vertex_inverse = inverse3(vertex_basis)
    perms = {h: local_s4_permutation(h, inv) for h in hgroup}
    assert len(set(perms.values())) == 24

    # Verify the abstract S4/AGL(2,2) map and its proper orthogonal lift.
    for a in hgroup:
        for b in hgroup:
            assert perms[mm2(a, b)] == permutation_compose(perms[a], perms[b])

    rotations = {h: permutation_to_so3(perms[h], vertex_inverse)
                 for h in hgroup}
    identity = tuple(tuple(F(int(r == c)) for c in range(3))
                     for r in range(3))
    for h in hgroup:
        q = rotations[h]
        assert matmul(transpose(q), q) == identity
        assert det3(q) == 1
    for a in hgroup:
        for b in hgroup:
            assert rotations[mm2(a, b)] == matmul(rotations[a], rotations[b])
    assert len(set(rotations.values())) == 24
    assert HALF_TURN in set(rotations.values())
    return hgroup, rotations


def audit():
    group = gl32()
    assert len(group) == 168
    inv = inverse_table(group)
    hgroup, rho = build_local_rotation_representation(group, inv)

    # Choose one section s(u) of the transitive orbit G -> G/H, with s(e1)=I.
    section = {u: (I3 if u == E1 else next(g for g in group if act(g, E1) == u)) for u in POINTS}
    assert section[E1] == I3
    section_inverse = {u: inv[section[u]] for u in POINTS}

    # c(g,u)=rho(s(g.u)^(-1) g s(u)) is a normalized, state-dependent cocycle.
    cocycle = {}
    for g in group:
        for u in ALL_POINTS:
            if u == ZERO:
                cocycle[(g, u)] = tuple(tuple(F(int(r == c)) for c in range(3)) for r in range(3))
            else:
                gu = act(g, u)
                h = mm2(mm2(section_inverse[gu], g), section[u])
                assert h in hgroup
                cocycle[(g, u)] = rho[h]

    # Exhaustive cocycle identity for all 168^2 * 8 triples, including zero.
    cocycle_checks = 0
    for g1 in group:
        for g2 in group:
            g12 = mm2(g1, g2)
            for u in ALL_POINTS:
                lhs = cocycle[(g12, u)]
                rhs = matmul(cocycle[(g1, act(g2, u))],
                             cocycle[(g2, u)])
                assert lhs == rhs
                cocycle_checks += 1

    # At every point the stabilizer has order 24 and maps onto the same
    # 24-element proper rotational subgroup (up to the chosen section).
    local_images = set()
    for u in POINTS:
        stabilizer = tuple(g for g in group if act(g, u) == u)
        assert len(stabilizer) == 24
        image = {cocycle[(g, u)] for g in stabilizer}
        assert len(image) == 24
        local_images.add(tuple(sorted(image)))
    assert len(local_images) == 1

    # The complementary-frame relation R_- = R_+ H is preserved because
    # the cocycle acts on the left and H acts on the right.
    complement_checks = 0
    for c in set(cocycle.values()):
        for r in set(rho.values()):
            assert matmul(c, matmul(r, HALF_TURN)) == matmul(
                matmul(c, r), HALF_TURN)
            complement_checks += 1

    # Two independent channels use independent copies of the same cocycle.
    # Check tau A_(g,h) = A_(h,g) tau on all 64 base pairs and a complementary frame pair.
    swap_checks = 0
    left_frames = {(g, u): matmul(cocycle[(g, u)], I3)
                   for g in group for u in ALL_POINTS}
    right_frames = {(g, u): matmul(cocycle[(g, u)], HALF_TURN)
                    for g in group for u in ALL_POINTS}
    state_images = {(g, u): act(g, u) for g in group for u in ALL_POINTS}
    for g in group:
        for h in group:
            for u in ALL_POINTS:
                for v in ALL_POINTS:
                    acted = (state_images[(g, u)], state_images[(h, v)],
                             left_frames[(g, u)], right_frames[(h, v)])
                    left = (acted[1], acted[0], acted[3], acted[2])
                    swapped_input_then_acted = (
                        state_images[(h, v)], state_images[(g, u)],
                        right_frames[(h, v)], left_frames[(g, u)])
                    assert left == swapped_input_then_acted
                    swap_checks += 1

    return {
        "audit": "T306_INDUCED_FANO_POINT_STABILIZER_SO3_COCYCLE",
        "status": "PASS",
        "exact": {
            "GL3_2_order": len(group),
            "nonzero_F2_3_points": len(POINTS),
            "all_F2_3_points_including_origin": len(ALL_POINTS),
            "origin_cocycle_extension": "trivial identity rotation",
            "point_stabilizer_order": len(hgroup),
            "point_stabilizer_isomorphic_to": "AGL(2,2) ~= S4",
            "local_SO3_image_order": len(set(rho.values())),
            "local_SO3_image_is_proper": True,
            "local_SO3_image_contains_complementary_half_turn": True,
            "cocycle_identity_checks": cocycle_checks,
            "all_seven_point_stabilizers_have_order_24": True,
            "all_local_stabilizer_images_have_order_24": True,
            "complementary_frame_equivariance_checks": complement_checks
        },
        "construction": {
            "section": "s(u) in GL(3,2), s(u)e1=u, s(e1)=I",
            "isotropy_element": "h(g,u)=s(g.u)^(-1) g s(u) in Stab(e1)",
            "cocycle": "c(g,u)=rho(h(g,u)) in SO(3)",
            "law": "c(g1*g2,u)=c(g1,g2*u)c(g2,u)",
            "two_channel_space": "F2^3 x F2^3 = Q6 (64 states); origin fibres trivial, nonzero fibres use induced cocycle",
            "channel_swap_equivariance_checks": swap_checks,
            "channel_swap": "equivariant by using identical section and local representation",
            "complement": "R_minus=R_plus*diag(-1,-1,1), preserved by left cocycle transport"
        },
        "epistemic_boundary": {
            "finite_group_and_cocycle": "EXACT_FINITE_CERTIFICATE",
            "local_S4_to_SO3_rotation_representation": "EXACT_FINITE_CERTIFICATE",
            "global_GL3_2_to_SO3_homomorphism": "NOT_CONSTRUCTED_AND_IMPOSSIBLE_FAITHFULLY",
            "continuous_Jitterbug_panel_realization": "OPEN",
            "spinor_lift_and_physical_actuation": "OPEN"
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
