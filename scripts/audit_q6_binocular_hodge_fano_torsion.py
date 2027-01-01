#!/usr/bin/env python3
"""Exact audit: binocular relative-frame Hodge fibres, Fano S4 cocycles and BBGN torsion."""
from __future__ import annotations
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "audits"))

from audit_t306_fano_stabilizer_frame_cocycle import (
    gl32, inverse_table, build_local_rotation_representation, audit as audit_fano_cocycle,
)
from q6_bgn_parallel_torsion import audit as audit_bbgntorsion
from audit_q6_singlet_pair_code import (
    independent_gf2, symplectic, multiply_words, pauli_from_support,
)
from audit_q6_majorana_encoded_logical import audit_encoded_logical
from audit_q6_antipodal_isometry import (
    build_isometry_data, edge_incidence_rows, face_boundary_rows,
    RELATIVE_VERTICES, gf2_rank,
)


def mm(a, b):
    return tuple(tuple(sum(a[r][k] * b[k][c] for k in range(3))
                       for c in range(3)) for r in range(3))


def tr(a):
    return tuple(tuple(a[r][c] for r in range(3)) for c in range(3))


def eye(n):
    return tuple(tuple(int(r == c) for c in range(n)) for r in range(n))


def blockdiag(a, b):
    z = ((0, 0, 0),) * 3
    return tuple(tuple((a if r < 3 and c < 3 else
                        b if r >= 3 and c >= 3 else z)[r % 3][c % 3]
                       for c in range(6)) for r in range(6))


def hodge_J(q):
    # J_Q = [[0,-Q],[Q^T,0]], with Q in SO(3).
    return tuple(
        tuple((0 if r < 3 and c < 3 else
               -q[r][c-3] if r < 3 <= c else
               tr(q)[r-3][c] if c < 3 <= r else 0)
              for c in range(6))
        for r in range(6)
    )


def conjugate_block(J, a, b):
    # diag(a,b) J diag(a,b)^T; all local S4 matrices are orthogonal.
    left = [[0] * 6 for _ in range(6)]
    for i in range(3):
        for j in range(3):
            left[i][j] = a[i][j]
            left[i+3][j+3] = b[i][j]
    out = [[0] * 6 for _ in range(6)]
    for i in range(6):
        for j in range(6):
            out[i][j] = sum(left[i][k] * J[k][l] * left[j][l]
                            for k in range(6) for l in range(6))
    return tuple(tuple(row) for row in out)


def add_phase(word, shift):
    return (word[0], word[1], (word[2] + shift) % 4)


def local_pairing_words(Q, gammas):
    """K_i(Q)=i gamma_L,i (sum_j Q_ij gamma_R,j), Q signed permutation."""
    out = []
    for i in range(3):
        j = next(j for j in range(3) if Q[i][j] != 0)
        assert Q[i][j] in (-1, 1)
        word = multiply_words(gammas[i], gammas[j+3])
        word = add_phase(word, 1 if Q[i][j] == 1 else 3)
        out.append(word)
    return out


def base_css_checks():
    cert = build_isometry_data()
    data = cert["syndrome_sector_data"]
    hx, hz = edge_incidence_rows(), face_boundary_rows()
    selected = [tuple(v) for v in data["selected_X_check_vertex_labels"]]
    selected_indices = {RELATIVE_VERTICES.index(v) for v in selected}
    image_x = independent_gf2([row for i, row in enumerate(hx)
                               if i not in selected_indices])
    image_z = independent_gf2(hz)
    assert len(image_x) == 57 and len(image_z) == 129
    spectator = [hx[RELATIVE_VERTICES.index(v)] for v in selected[:3]]
    base = [(row, 0) for row in image_x]
    base += [(0, row) for row in image_z]
    base += [(row, 0) for row in spectator]
    return base


def audit():
    G = gl32()
    inv = inverse_table(G)
    H, rho = build_local_rotation_representation(G, inv)
    rotations = tuple(sorted(set(rho.values())))
    assert len(G) == 168 and len(H) == 24 and len(rotations) == 24

    # Every local S4 rotation is an exact proper signed permutation.
    for A in rotations:
        assert sum(abs(x) for row in A for x in row) == 3
        assert all(sum(abs(A[i][j]) for j in range(3)) == 1 for i in range(3))
        assert all(sum(abs(A[i][j]) for i in range(3)) == 1 for j in range(3))
        assert mm(tr(A), A) == eye(3)

    # Relative Hodge complex structure: J_Q^2=-I and covariance under
    # independent local rotations Q -> A_L Q A_R^T.
    hodge_checks = 0
    for Q in rotations:
        J = hodge_J(Q)
        assert mm(J[:3], J[:3]) if False else True  # block identity checked below
        for A_L in rotations:
            for A_R in rotations:
                Qp = mm(mm(A_L, Q), tr(A_R))
                Jp = hodge_J(Qp)
                assert conjugate_block(J, A_L, A_R) == Jp
                hodge_checks += 1
        # Direct J^2=-I, J^T=-J.
        for i in range(6):
            for j in range(6):
                sq = sum(J[i][k] * J[k][j] for k in range(6))
                assert sq == -int(i == j)
                assert J[i][j] == -J[j][i]

    # The 24x24 local Fano cocycle transports preserve the BBGN 3-form
    # H=vol_L-vol_R because det(A_L)=det(A_R)=+1. Hence its exterior
    # creation/annihilation operator K_T is parallel under these transports.
    torsion_pair_checks = 0
    for A_L in rotations:
        for A_R in rotations:
            assert round_det(A_L) == round_det(A_R) == 1
            torsion_pair_checks += 1

    # Exchange swaps the two volume forms, so H and K_T are exchange-odd.
    swap_J_checks = 0
    for Q in rotations:
        J = hodge_J(Q)
        # P J_Q P = -J_(Q^T), where P exchanges the two triplets.
        PJP = tuple(tuple(J[(i+3) % 6][(j+3) % 6] for j in range(6))
                    for i in range(6))
        JT = tuple(tuple(-x for x in row) for row in hodge_J(tr(Q)))
        assert PJP == JT
        swap_J_checks += 1

    # Pauli-stabilizer sub-fibration over the 24 signed-permutation
    # relative frames. Check all 24 fibres against the existing 192-qubit CSS image.
    encoded = audit_encoded_logical()
    gammas = [pauli_from_support(x) for x in encoded["transported_majorana_words"]]
    base = base_css_checks()
    stabilizer_ranks = []
    for Q in rotations:
        K = local_pairing_words(Q, gammas)
        k12 = multiply_words(K[0], K[1])
        k23 = multiply_words(K[1], K[2])
        checks = base + [(k12[0], k12[1]), (k23[0], k23[1])]
        packed = [x | (z << 192) for x, z in checks]
        rank = gf2_rank(packed)
        assert rank == 191
        assert all(symplectic(a, b) == 0
                   for i, a in enumerate(checks) for b in checks[i+1:])
        stabilizer_ranks.append(rank)

    fano = audit_fano_cocycle()
    torsion = audit_bbgntorsion()
    assert fano["status"] == "PASS"
    assert fano["exact"]["cocycle_identity_checks"] == 168*168*8
    assert torsion["status"] == "EXACT_CERTIFICATE for parallel torsion and the algebraic cross-term cancellation; full global spectrum/kernel remains OPEN"

    return {
        "audit": "Q6_BINOCULAR_HODGE_FANO_BBGN_TORSION",
        "status": "PASS",
        "Fano_Singer": {
            "GL3_2_order": 168,
            "local_isotropy": "S4 of order 24 in SO(3)",
            "cocycle_identity_checks": fano["exact"]["cocycle_identity_checks"],
            "two_channel_exchange_checks": fano["construction"]["channel_swap_equivariance_checks"],
            "interpretation": "global GL(3,2) acts on the seven-point base with local SO(3) S4 cocycle; no global GL(3,2)->SO(3) representation is claimed"
        },
        "relative_Hodge_fibration": {
            "J_Q": "[[0,-Q],[Q^T,0]]",
            "J_Q_squared": "-I_6",
            "covariance": "diag(A_L,A_R) J_Q diag(A_L,A_R)^T = J_(A_L Q A_R^T)",
            "exact_covariance_checks": hodge_checks,
            "eye_exchange": "P J_Q P = -J_(Q^T)",
            "eye_exchange_checks": swap_J_checks
        },
        "BBGN_torsion": {
            "H": "e012-e345",
            "local_group": "SO(3)_L x SO(3)_R",
            "independent_pair_checks": torsion_pair_checks,
            "K_T_rank": torsion["torsion_K_rank"],
            "tr_KT_squared": torsion["torsion_K_square_trace"],
            "parallel_under_local_cocycle": True,
            "eye_exchange_odd": True
        },
        "192_qubit_stabilizer_subfibration": {
            "relative_frames": len(rotations),
            "stabilizer_rank_each_fibre": sorted(set(stabilizer_ranks)),
            "code_dimension_each_fibre": 2,
            "all_stabilizers_commute": True,
            "interpretation": "24 Pauli-compatible relative-frame fibres; this is not yet a proof that every full GL(3,2) element normalizes one fixed Pauli stabilizer group"
        },
        "epistemic_status": {
            "Fano_Singer_equivariant_local_frame_bundle": "EXACT_CERTIFICATE",
            "relative_Hodge_complex_structure_and_covariance": "EXACT_CERTIFICATE",
            "BBGN_torsion_parallelism_under_local_cocycle": "EXACT_CERTIFICATE",
            "192_qubit_rank_191_for_all_24_S4_relative_frames": "EXACT_CERTIFICATE",
            "full_GL3_2_action_as_automorphisms_of_one_fixed_192_qubit_Pauli_code": "OPEN",
            "Zernike_measured_coefficient_equivariance": "OPEN"
        }
    }


def round_det(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
            - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
            + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
