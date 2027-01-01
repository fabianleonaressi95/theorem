#!/usr/bin/env python3
"""Exact audit of the Hodge-complex-structure singlet pair in Q6/CSS."""
from __future__ import annotations

try:
    from scripts.audit_q6_observer_so3_majorana import (
        active_majoranas, mm, madd, msub, sc, err, eye, zeros, comm,
        dagger, trace,
    )
    from scripts.audit_q6_majorana_su3_fiber import make_gell_mann
    from scripts.audit_q6_majorana_encoded_logical import audit_encoded_logical
    from scripts.audit_q6_antipodal_isometry import (
        build_isometry_data, edge_incidence_rows, face_boundary_rows,
        RELATIVE_VERTICES, logical_operators, parity, gf2_rank,
    )
except ModuleNotFoundError:
    from audit_q6_observer_so3_majorana import (
        active_majoranas, mm, madd, msub, sc, err, eye, zeros, comm,
        dagger, trace,
    )
    from audit_q6_majorana_su3_fiber import make_gell_mann
    from audit_q6_majorana_encoded_logical import audit_encoded_logical
    from audit_q6_antipodal_isometry import (
        build_isometry_data, edge_incidence_rows, face_boundary_rows,
        RELATIVE_VERTICES, logical_operators, parity, gf2_rank,
    )


def independent_gf2(rows):
    pivots, out = {}, []
    for value in rows:
        x = value
        while x:
            p = x.bit_length() - 1
            if p in pivots:
                x ^= pivots[p]
            else:
                pivots[p] = x
                out.append(value)
                break
    return out


def symplectic(a, b):
    ax, az = a
    bx, bz = b
    return parity((ax & bz) ^ (az & bx))


def multiply_words(a, b):
    ax, az, ap = a
    bx, bz, bp = b
    return (ax ^ bx, az ^ bz, (ap + bp + 2 * parity(az & bx)) % 4)


def pauli_from_support(item):
    x = sum(1 << i for i in item["physical_X_support"])
    z = sum(1 << i for i in item["physical_Z_support"])
    return x, z, item["phase_i_power"]


def audit_singlet_pair_code():
    g = active_majoranas()
    I = eye(8)
    # Crucial convention: the Hodge complex structure pairs gamma_j with
    # gamma_(j+3), not the adjacent-pair convention of the earlier SU(3) audit.
    c = [sc(0.5, madd(g[j], sc(1j, g[j+3]))) for j in range(3)]
    cd = [dagger(a) for a in c]
    su3 = []
    for lam in make_gell_mann():
        T = zeros(8)
        for a in range(3):
            for b in range(3):
                T = madd(T, sc(0.5*lam[a][b], mm(cd[a], c[b])))
        su3.append(T)

    L = [
        sc(-0.5, madd(mm(g[1], g[2]), mm(g[4], g[5]))),
        sc(-0.5, madd(mm(g[2], g[0]), mm(g[5], g[3]))),
        sc(-0.5, madd(mm(g[0], g[1]), mm(g[3], g[4]))),
    ]
    K = [sc(1j, mm(g[j], g[j+3])) for j in range(3)]
    P0 = I
    P3 = I
    for Kj in K:
        P0 = mm(P0, sc(0.5, msub(I, Kj)))
        P3 = mm(P3, sc(0.5, madd(I, Kj)))
    P = madd(P0, P3)
    Q = msub(I, P)

    projector_errors = [
        err(mm(P0, P0), P0), err(mm(P3, P3), P3),
        err(mm(P0, P3), zeros(8)),
    ]
    assert max(projector_errors) < 1e-12
    assert round(trace(P0).real) == round(trace(P3).real) == 1
    su3_annihilation = [err(mm(T, P0), zeros(8)) + err(mm(T, P3), zeros(8)) for T in su3]
    so3_annihilation = [err(mm(A, P0), zeros(8)) + err(mm(A, P3), zeros(8)) for A in L]
    assert max(su3_annihilation + so3_annihilation) < 1e-12

    # Hodge Spin lift; the two singlets are its N=0 and N=3 eigenstates.
    U = I
    for j in range(3):
        U = mm(U, sc(1/(2**0.5), msub(I, mm(g[j], g[j+3]))))
    hodge_leakage = err(mm(Q, mm(U, P)), zeros(8))
    phase0 = trace(mm(U, P0))
    phase3 = trace(mm(U, P3))
    assert hodge_leakage < 1e-12

    # Fixed-parity SO(3) sectors are 3+1, ruling out rank-two invariant
    # fibers inside either one. The Hodge-paired singlets instead mix parity.
    casimir = sc(-1, madd(madd(mm(L[0], L[0]), mm(L[1], L[1])), mm(L[2], L[2])))
    pf = zeros(8)
    for k in range(8):
        pf[k][k] = -1 if k.bit_count() % 2 == 0 else 1
    parity_decomposition = []
    for sign in (1, -1):
        pp = sc(0.5, madd(I, sc(sign, pf)))
        tp = sc(0.5, mm(pp, casimir))
        sp = msub(pp, tp)
        parity_decomposition.append({
            "dimension": round(trace(pp).real),
            "triplet_rank": round(trace(tp).real),
            "singlet_rank": round(trace(sp).real),
            "projector_residual": max(err(mm(tp, tp), tp), err(mm(sp, sp), sp)),
        })
    assert all(x["dimension"] == 4 and x["triplet_rank"] == 3 and
               x["singlet_rank"] == 1 and x["projector_residual"] < 1e-12
               for x in parity_decomposition)

    # CSS transport. The six JW Majorana words are already certified by PR #2011.
    encoded = audit_encoded_logical()
    gammas = [pauli_from_support(x) for x in encoded["transported_majorana_words"]]
    Kphys = []
    for j in range(3):
        word = multiply_words(gammas[j], gammas[j+3])
        Kphys.append((word[0], word[1], (word[2]+1) % 4))
    K12 = multiply_words(Kphys[0], Kphys[1])
    K23 = multiply_words(Kphys[1], Kphys[2])

    cert = build_isometry_data()
    data = cert["syndrome_sector_data"]
    hx = edge_incidence_rows()
    hz = face_boundary_rows()
    selected = [tuple(v) for v in data["selected_X_check_vertex_labels"]]
    selected_indices = {RELATIVE_VERTICES.index(v) for v in selected}
    # The 64D isometry image is fixed by the 57 unselected X checks and
    # all 129 independent Z checks.
    image_x = independent_gf2([row for i, row in enumerate(hx) if i not in selected_indices])
    image_z = independent_gf2(hz)
    assert len(image_x) == 57 and len(image_z) == 129

    # Fix spectator source labels x1=x2=x3=0 via the first three selected X checks.
    spectator_checks = [hx[RELATIVE_VERTICES.index(v)] for v in selected[:3]]
    stabilizers = [(row, 0) for row in image_x]
    stabilizers += [(0, row) for row in image_z]
    stabilizers += [(row, 0) for row in spectator_checks]
    stabilizers += [(K12[0], K12[1]), (K23[0], K23[1])]

    packed = [x | (z << 192) for x, z in stabilizers]
    stabilizer_rank = gf2_rank(packed)
    assert stabilizer_rank == 191
    assert all(symplectic(a, b) == 0
               for i, a in enumerate(stabilizers)
               for b in stabilizers[i+1:])

    # Logical Z is any one K_j. Logical X is i gamma1 gamma2 gamma3:
    # it flips all three K_j eigenvalues and interchanges the two singlets.
    logical_z = (Kphys[0][0], Kphys[0][1])
    lxword = multiply_words(multiply_words(gammas[0], gammas[1]), gammas[2])
    lxword = (lxword[0], lxword[1], (lxword[2]+1) % 4)
    logical_x = (lxword[0], lxword[1])
    assert all(symplectic(logical_x, s) == 0 for s in stabilizers)
    assert all(symplectic(logical_z, s) == 0 for s in stabilizers)
    assert symplectic(logical_x, logical_z) == 1
    assert gf2_rank(packed + [logical_x[0] | (logical_x[1] << 192)]) == 192
    assert gf2_rank(packed + [logical_z[0] | (logical_z[1] << 192)]) == 192

    # Prove non-CSS in this Pauli frame: neither component of the single
    # mixed stabilizer can be removed using the existing pure-X or pure-Z
    # stabilizers. Thus pure-X rank + pure-Z rank is 190, not 191.
    pure_x_rows = [row for row in image_x + spectator_checks]
    pure_z_rows = image_z + ([K23[1]] if K23[0] == 0 else [])
    pure_x_rank = gf2_rank(pure_x_rows)
    pure_z_rank = gf2_rank(pure_z_rows)
    mixed_x_rank = gf2_rank(pure_x_rows + [K12[0]])
    mixed_z_rank = gf2_rank(pure_z_rows + [K12[1]])
    assert K23[0] == 0 and K23[1] != 0
    assert mixed_x_rank == pure_x_rank + 1
    assert mixed_z_rank == pure_z_rank + 1
    active_css_type = False

    return {
        "complex_mode_convention": "c_j=(gamma_j+i gamma_(j+3))/2; Hodge-compatible pairing",
        "singlet_projector_ranks": [round(trace(P0).real), round(trace(P3).real)],
        "singlet_projector_residual_max": max(projector_errors),
        "all_eight_SU3_generators_annihilate_both_singlets": max(su3_annihilation) < 1e-12,
        "all_three_observer_SO3_generators_annihilate_both_singlets": max(so3_annihilation) < 1e-12,
        "Hodge_Spin_lift_preserves_pair": hodge_leakage < 1e-12,
        "Hodge_phase_N0": [phase0.real, phase0.imag],
        "Hodge_phase_N3": [phase3.real, phase3.imag],
        "fixed_parity_decomposition": parity_decomposition,
        "no_rank2_invariant_subspace_in_one_fixed_parity_sector": True,
        "CSS_isometry_image": {
            "code_construction": "source constraints Z1=Z2=Z3=+1 and K1K2=K2K3=+1",
            "image_code_stabilizers": {
                "unselected_X_checks": 57,
                "Z_face_checks": 129,
                "spectator_checks": 3,
                "Hodge_pair_stabilizers": 2
            },
            "total_stabilizer_rank": stabilizer_rank,
            "pure_X_stabilizer_rank": pure_x_rank,
            "pure_Z_stabilizer_rank": pure_z_rank,
            "mixed_generator_X_component_independent": mixed_x_rank == pure_x_rank + 1,
            "mixed_generator_Z_component_independent": mixed_z_rank == pure_z_rank + 1,
            "code_parameters": "[[192,1,d_new]], d_new OPEN",
            "Hodge_pair_stabilizer_words": [
                {"X_weight": K12[0].bit_count(), "Z_weight": K12[1].bit_count(), "phase_i_power": K12[2]},
                {"X_weight": K23[0].bit_count(), "Z_weight": K23[1].bit_count(), "phase_i_power": K23[2]}
            ],
            "CSS_in_displayed_frame": active_css_type
        },
        "logical_pair": {
            "X": "i gamma1 gamma2 gamma3",
            "Z": "K1=i gamma1 gamma4",
            "physical_X_pauli_weight": (logical_x[0] | logical_x[1]).bit_count(),
            "physical_Z_pauli_weight": (logical_z[0] | logical_z[1]).bit_count(),
            "symplectic_product": 1
        },
        "total_parity": "P_f=-K1 K2 K3; the code spans opposite parity singlets",
        "distance": "OPEN; explicit logical representative gives d_new <= " + str((logical_x[0] | logical_x[1]).bit_count()),
        "interpretation": (
            "The Hodge-complex-structure singlet pair defines a rank-two "
            "stabilizer code invariant under SU(3), observer SO(3), and Hodge "
            "Spin. It is parity-mixed and non-CSS in the displayed physical "
            "Pauli frame; its distance is OPEN."
        )
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_singlet_pair_code(), indent=2, sort_keys=True))
