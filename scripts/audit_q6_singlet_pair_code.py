#!/usr/bin/env python3
"""Exact audit of the parity-mixed SU(3)/SO(3)/Hodge singlet-pair code."""
from __future__ import annotations

try:
    from scripts.audit_q6_observer_so3_majorana import (
        active_majoranas, mm, madd, msub, sc, err, eye, zeros, comm,
        dagger, trace,
    )
    from scripts.audit_q6_majorana_su3_fiber import make_gell_mann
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
    from audit_q6_antipodal_isometry import (
        build_isometry_data, edge_incidence_rows, face_boundary_rows,
        RELATIVE_VERTICES, logical_operators, parity, gf2_rank,
    )


def apply(a, v):
    return [sum(a[i][j] * v[j] for j in range(len(v))) for i in range(len(a))]


def basis_vector(k, n=8):
    return [1+0j if i == k else 0j for i in range(n)]


def independent_gf2(rows):
    pivots = {}
    out = []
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


def audit_singlet_pair_code():
    g = active_majoranas()
    I = eye(8)
    c = [sc(0.5, madd(g[2*j], sc(1j, g[2*j+1]))) for j in range(3)]
    cd = [dagger(a) for a in c]
    lambdas = make_gell_mann()
    su3 = []
    for lam in lambdas:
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

    # U_H = product_j exp(-pi gamma_j gamma_(j+3)/4).
    U = I
    for j in range(3):
        U = mm(U, sc(1/(2**0.5), msub(I, mm(g[j], g[j+3]))))

    v0, v7 = basis_vector(0), basis_vector(7)
    P = zeros(8)
    P[0][0] = P[7][7] = 1
    Q = msub(I, P)
    su3_annihilation = [max(abs(z) for z in apply(T, v0)+apply(T, v7)) for T in su3]
    so3_annihilation = [max(abs(z) for z in apply(A, v0)+apply(A, v7)) for A in L]
    su3_comm = [err(comm(T, P), zeros(8)) for T in su3]
    so3_comm = [err(comm(A, P), zeros(8)) for A in L]
    hodge_leakage = err(mm(Q, mm(U, P)), zeros(8))
    phase0, phase7 = apply(U, v0)[0], apply(U, v7)[7]
    assert max(su3_annihilation + so3_annihilation) < 1e-12
    assert max(su3_comm + so3_comm) < 1e-12
    assert hodge_leakage < 1e-12

    # Fixed-parity sectors are 3+1, so no rank-two invariant subspace exists
    # inside either sector. The parity-mixed pair instead uses both singlets.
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

    # Q6 -> CSS isometry: |000> -> |0_L>;
    # |111> -> E4 E5 X_L |0_L>.
    cert = build_isometry_data()
    data = cert["syndrome_sector_data"]
    errors = [sum(1 << i for i in support)
              for support in data["Z_error_representative_supports"]]
    e4, e5 = errors[3], errors[4]
    logical_x, logical_z = logical_operators()
    hx = edge_incidence_rows()
    hz = face_boundary_rows()
    selected = [tuple(v) for v in data["selected_X_check_vertex_labels"]]
    checks = [hx[RELATIVE_VERTICES.index(v)] for v in selected]
    s4, s5 = checks[3], checks[4]
    D = (logical_x, e4 ^ e5)       # logical X between the two singlets
    logical_z_pair = (s4, 0)       # distinguishes |0_L> and D|0_L>
    mixed = (s4, logical_z)        # common stabilizer S4 Z_L

    # The common X-check subgroup is the codimension-one kernel of
    # commutation with E4 E5. Its rank is 61.
    functional = [parity(row & (e4 ^ e5)) for row in hx]
    assert any(functional)
    pivot = next(i for i, bit in enumerate(functional) if bit)
    common_x = []
    for i, row in enumerate(hx):
        if i == pivot:
            continue
        common_x.append(row if not functional[i] else row ^ hx[pivot])
    common_x = independent_gf2(common_x)
    common_z = independent_gf2(hz)
    assert len(common_x) == 61
    assert len(common_z) == 129

    stabilizers = [(row, 0) for row in common_x]
    stabilizers += [(0, row) for row in common_z]
    stabilizers += [mixed]
    packed = [(x | (z << 192)) for x, z in stabilizers]
    stabilizer_rank = gf2_rank(packed)
    assert stabilizer_rank == 191
    assert all(symplectic(a, b) == 0
               for i, a in enumerate(stabilizers)
               for b in stabilizers[i+1:])
    assert all(symplectic(D, s) == 0 for s in stabilizers)
    assert all(symplectic(logical_z_pair, s) == 0 for s in stabilizers)
    assert symplectic(D, logical_z_pair) == 1
    assert gf2_rank(packed + [D[0] | (D[1] << 192)]) == 192
    assert gf2_rank(packed + [logical_z_pair[0] | (logical_z_pair[1] << 192)]) == 192

    # The two basis states have opposite total Majorana parity; parity acts
    # as minus the new logical Z on this code subspace.
    return {
        "source_subspace": "span{|000>,|111>} on (x4,x5,x0), x1=x2=x3=0",
        "rank": 2,
        "SU3_all_eight_generators_annihilate_both_singlets": True,
        "SO3_all_three_generators_annihilate_both_singlets": True,
        "SU3_projector_commutator_max": max(su3_comm),
        "SO3_projector_commutator_max": max(so3_comm),
        "Hodge_Spin_lift_preserves_subspace": hodge_leakage < 1e-12,
        "Hodge_phase_vacuum": [phase0.real, phase0.imag],
        "Hodge_phase_full": [phase7.real, phase7.imag],
        "fixed_parity_decomposition": parity_decomposition,
        "no_rank2_invariant_subspace_within_one_fixed_parity_sector": True,
        "CSS_isometry_images": {
            "vacuum": "|0_L>",
            "full_occupation": "E4 E5 X_L |0_L>",
            "syndrome_difference": "the selected X-check syndromes 4 and 5",
        },
        "new_code_stabilizers": {
            "common_X_check_rank": len(common_x),
            "Z_check_rank": len(common_z),
            "additional_mixed_stabilizer": "S4 Z_L",
            "total_independent_stabilizer_rank": stabilizer_rank,
            "parameters": "[[192,1,d_new]] with d_new OPEN",
            "CSS": False,
        },
        "new_logical_pair": {
            "X": "E4 E5 X_L",
            "Z": "S4",
            "symplectic_product": 1,
        },
        "total_parity_on_new_code": "P_f = -Z_new",
        "SU3_and_SO3_action_on_new_code": "trivial on both singlet basis states",
        "Hodge_action_on_new_code": "diagonal logical phase with relative phase -i",
        "distance": "OPEN; no error-correction or protection claim",
        "interpretation": (
            "This is a parity-mixed, symmetry-invariant stabilizer code on the "
            "existing 192 physical qubits. It is not the old zero-syndrome "
            "CSS code and is not CSS in the displayed Pauli frame; one mixed "
            "stabilizer S4 Z_L is required. Its distance remains OPEN."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_singlet_pair_code(), indent=2, sort_keys=True))
