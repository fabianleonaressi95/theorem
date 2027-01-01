#!/usr/bin/env python3
"""GEOM-BB-18 exact audit of discrete binocular associated-bundle transport.

Uses the existing T306 exact S4 subset of SO(3). It does not construct a
canonical Q6-to-Fano edge labelling or claim a full GL(3,2) representation.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "audits"))
from audit_t306_fano_stabilizer_frame_cocycle import (
    gl32, inverse_table, build_local_rotation_representation,
)


def mm(a, b):
    return tuple(tuple(sum(a[r][k] * b[k][c] for k in range(3))
                       for c in range(3)) for r in range(3))


def tr(a):
    return tuple(tuple(a[r][c] for r in range(3)) for c in range(3))


def add(a, b):
    return tuple(tuple(a[r][c] + b[r][c] for c in range(3))
                 for r in range(3))


def sub(a, b):
    return tuple(tuple(a[r][c] - b[r][c] for c in range(3))
                 for r in range(3))


def neg(a):
    return tuple(tuple(-x for x in row) for row in a)


def zero():
    return ((0, 0, 0), (0, 0, 0), (0, 0, 0))


def eye():
    return ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def skew(x, y, z):
    return ((0, -z, y), (z, 0, -x), (-y, x, 0))


def comm(a, b):
    return sub(mm(a, b), mm(b, a))


def curvature(Ai, Aj, dAi_Aj, dAj_Ai):
    return add(sub(dAi_Aj, dAj_Ai), comm(Ai, Aj))


def bianchi_certificate():
    # Exact rational so(3)-valued jet at one point. The second derivative
    # jet is symmetric in its two derivative indices, as required.
    A = [skew(i+1, 2*i+1, 3*i+2) for i in range(3)]
    dA = [[skew(k+2*i+1, k-i+2, 2*k+i+3)
           for i in range(3)] for k in range(3)]

    def dd(k, i, j):
        a, b = sorted((k, i))
        return skew(a+b+j+1, a+2*b+j+2, 2*a+b+2*j+3)

    def F(i, j):
        return curvature(A[i], A[j], dA[i][j], dA[j][i])

    def dF(k, i, j):
        return add(
            sub(dd(k, i, j), dd(k, j, i)),
            add(comm(dA[k][i], A[j]), comm(A[i], dA[k][j]))
        )

    def DF(k, i, j):
        return add(dF(k, i, j), comm(A[k], F(i, j)))

    cyclic = add(add(DF(0, 1, 2), DF(1, 2, 0)), DF(2, 0, 1))
    assert cyclic == zero()
    return True


def audit():
    G = gl32()
    inv = inverse_table(G)
    H, rho = build_local_rotation_representation(G, inv)
    rotations = tuple(sorted(set(rho.values())))
    assert len(G) == 168 and len(H) == 24 and len(rotations) == 24

    # Oriented boundary of one square: 0 -> 1 -> 2 -> 3 -> 0.
    edges = ((0, 1), (1, 2), (2, 3), (3, 0))
    covariance_checks = 0
    plaquette_checks = 0
    obstruction_checks = 0

    for k in range(24):
        UL = [rotations[(k + 3*e) % 24] for e in range(4)]
        UR = [rotations[(5*k + 7*e) % 24] for e in range(4)]
        Q = [rotations[(11*k + 2*v) % 24] for v in range(4)]
        gL = [rotations[(13*k + 5*v) % 24] for v in range(4)]
        gR = [rotations[(17*k + 3*v) % 24] for v in range(4)]

        # Hom-bundle edge difference, expressed in the source fibre:
        # Delta_e Q = U^L_xy Q_y (U^R_xy)^(-1) - Q_x.
        Delta = []
        for e, (x, y) in enumerate(edges):
            transported = mm(mm(UL[e], Q[y]), tr(UR[e]))
            Delta.append(sub(transported, Q[x]))

        ULp, URp, Qp = [], [], [mm(mm(gL[v], Q[v]), tr(gR[v]))
                                  for v in range(4)]
        for e, (x, y) in enumerate(edges):
            ULp.append(mm(mm(gL[x], UL[e]), tr(gL[y])))
            URp.append(mm(mm(gR[x], UR[e]), tr(gR[y])))

        for e, (x, y) in enumerate(edges):
            transported_p = mm(mm(ULp[e], Qp[y]), tr(URp[e]))
            Delta_p = sub(transported_p, Qp[x])
            expected = mm(mm(gL[x], Delta[e]), tr(gR[x]))
            assert Delta_p == expected
            covariance_checks += 1

        # Non-Abelian plaquette holonomies transform by conjugation at
        # their base vertex (vertex 0); the relative-curvature obstruction
        # transforms in Hom(V_R,V_L).
        PL = eye()
        PR = eye()
        for e in range(4):
            PL = mm(PL, UL[e])
            PR = mm(PR, UR[e])
        PLp = eye()
        PRp = eye()
        for e in range(4):
            PLp = mm(PLp, ULp[e])
            PRp = mm(PRp, URp[e])
        assert PLp == mm(mm(gL[0], PL), tr(gL[0]))
        assert PRp == mm(mm(gR[0], PR), tr(gR[0]))
        plaquette_checks += 2

        obstruction = sub(mm(PL, Q[0]), mm(Q[0], PR))
        obstruction_p = sub(mm(PLp, Qp[0]), mm(Qp[0], PRp))
        expected_obstruction = mm(mm(gL[0], obstruction), tr(gR[0]))
        assert obstruction_p == expected_obstruction
        obstruction_checks += 1

    assert bianchi_certificate()
    return {
        "audit": "GEOM_BB_18_DISCRETE_BINOCULAR_FANO_TRANSPORT",
        "status": "PASS",
        "finite_group": {
            "GL3_2_order": len(G),
            "Fano_point_stabilizer_order": len(H),
            "local_SO3_S4_order": len(rotations),
            "source": "existing exact T306 cocycle; no global GL(3,2)->SO(3) representation"
        },
        "square_bundle_transport": {
            "oriented_edges": 4,
            "samples": 24,
            "edge_covariant_difference": "Delta_e Q = U_L(xy) Q_y U_R(xy)^(-1) - Q_x",
            "gauge_law": "Delta'_e Q = g_L(x) Delta_e Q g_R(x)^(-1)",
            "exact_edge_covariance_checks": covariance_checks,
            "plaquette_holonomy_law": "P'_L = g_L(0) P_L g_L(0)^(-1), and similarly on R",
            "exact_plaquette_conjugation_checks": plaquette_checks,
            "relative_integrability_obstruction": "B = P_L Q_0 - Q_0 P_R",
            "obstruction_gauge_law": "B' = g_L(0) B g_R(0)^(-1)",
            "exact_obstruction_checks": obstruction_checks
        },
        "bianchi": {
            "continuous_identity": "D_A F = dF + A wedge F - F wedge A = 0",
            "status": "PROVED by d_A^2=ad(F) and the graded Jacobi identity",
            "exact_so3_jet_regression": "PASS",
            "scope": "The regression checks one exact non-Abelian 2-jet; it is not a proof of a cubical lattice Bianchi identity."
        },
        "epistemic_status": {
            "finite_S4_edge_gauge_covariance": "EXACT_CERTIFICATE",
            "plaquette_holonomy_conjugation": "EXACT_CERTIFICATE",
            "relative_curvature_obstruction_covariance": "EXACT_CERTIFICATE",
            "differential_bianchi_identity": "PROVED",
            "canonical_Q6_edge_labelling_and_global_fano_equivariance": "OPEN",
            "non_abelian_cubical_lattice_bianchi_for_the_Q6_complex": "OPEN",
            "B7_T381_chain_level_torsion_identification": "OPEN"
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
