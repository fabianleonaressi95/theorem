#!/usr/bin/env python3
"""Exact SU(3) action on the parity-fixed six-Majorana Q6 logical fibers.

Source tensor order is (x1,x2,x3,x4,x5,x0). Active modes are (x4,x5,x0);
x1,x2,x3 are spectator sector labels.
"""
import json
from math import sqrt

try:
    from scripts.audit_q6_majorana_clifford import (
        I2, X, Y, Z, tensor, mm, add, sc, dag, err, eye, zero,
    )
except ModuleNotFoundError:
    from audit_q6_majorana_clifford import (
        I2, X, Y, Z, tensor, mm, add, sc, dag, err, eye, zero,
    )


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def sub(a, b):
    return add(a, sc(-1, b))


def comm(a, b):
    return sub(mm(a, b), mm(b, a))


def kron(a, b):
    return [[a[i][j]*b[k][l]
             for j in range(len(a[0])) for l in range(len(b[0]))]
            for i in range(len(a)) for k in range(len(b))]


def projector_rank(p):
    return round(sum(p[i][i].real for i in range(len(p))))


def make_gell_mann():
    z, o, m, ii = 0j, 1+0j, -1+0j, 1j
    mats = [
        [[0,o,z],[o,0,z],[z,z,0]],
        [[0,-ii,z],[ii,0,z],[z,z,0]],
        [[o,z,z],[z,m,z],[z,z,0]],
        [[0,z,o],[z,0,z],[o,z,0]],
        [[0,z,-ii],[z,0,z],[ii,z,0]],
        [[0,z,z],[z,0,o],[z,o,0]],
        [[0,z,z],[z,0,-ii],[z,ii,0]],
        [[o/sqrt(3),z,z],[z,o/sqrt(3),z],[z,z,-2*o/sqrt(3)]],
    ]
    return [[[complex(v) for v in row] for row in a] for a in mats]


def audit_su3_fiber():
    I = eye(8)
    gammas = []
    for mode in range(3):
        for middle in (X, Y):
            factors = [I2] * 3
            for j in range(mode):
                factors[j] = Z
            factors[mode] = middle
            gammas.append(tensor(factors))

    clifford_error = 0.0
    for i in range(6):
        for j in range(6):
            target = sc(2 if i == j else 0, I)
            clifford_error = max(
                clifford_error,
                err(add(mm(gammas[i], gammas[j]),
                        mm(gammas[j], gammas[i])), target)
            )

    c = [sc(0.5, add(gammas[2*a], sc(1j, gammas[2*a+1])))
         for a in range(3)]
    cd = [dag(a) for a in c]
    canonical_error = 0.0
    for a in range(3):
        for b in range(3):
            anti = add(mm(c[a], cd[b]), mm(cd[b], c[a]))
            canonical_error = max(
                canonical_error, err(anti, sc(1 if a == b else 0, I))
            )
            canonical_error = max(
                canonical_error,
                err(add(mm(c[a], c[b]), mm(c[b], c[a])), zero(8))
            )

    lambdas = make_gell_mann()
    T = []
    for lam in lambdas:
        value = zero(8)
        for a in range(3):
            for b in range(3):
                value = add(value, sc(lam[a][b], mm(cd[a], c[b])))
        T.append(sc(0.5, value))

    # [lambda_A,lambda_B] = 2 i f_ABC lambda_C;
    # f_ABC = Tr([lambda_A,lambda_B] lambda_C)/(4 i).
    su3_error = 0.0
    for a in range(8):
        for b in range(8):
            lab = comm(lambdas[a], lambdas[b])
            rhs = zero(8)
            for d in range(8):
                f = (trace(mm(lab, lambdas[d])) / (4j)).real
                rhs = add(rhs, sc(1j*f, T[d]))
            su3_error = max(su3_error, err(comm(T[a], T[b]), rhs))

    # In this JW convention P_f=i^3 gamma_1...gamma_6=-Z4 Z5 Z0.
    pf = sc(-1, tensor([Z, Z, Z]))
    pf_from_majoranas = sc((1j)**3, I)
    for g in gammas:
        pf_from_majoranas = mm(pf_from_majoranas, g)
    parity_identity_error = err(pf, pf_from_majoranas)
    parity_commutator_error = max(err(comm(t, pf), zero(8)) for t in T)

    occupations = [mm(cd[a], c[a]) for a in range(3)]
    N = zero(8)
    for n in occupations:
        N = add(N, n)
    number_commutator_error = max(err(comm(t, N), zero(8)) for t in T)

    # P_(N=3) and P_(N=1), with P_f=+1 = P_(N=1)+P_(N=3).
    p3 = mm(mm(occupations[0], occupations[1]), occupations[2])
    p1 = zero(8)
    for a in range(3):
        term = occupations[a]
        for b in range(3):
            if b != a:
                term = mm(term, sub(I, occupations[b]))
        p1 = add(p1, term)
    pplus = sc(0.5, add(I, pf))
    odd_decomposition_error = err(pplus, add(p1, p3))
    p3_singlet_error = max(err(mm(t, p3), zero(8)) for t in T)
    ranks = {
        "P_f_plus": projector_rank(pplus),
        "N1": projector_rank(p1),
        "N3": projector_rank(p3),
    }

    # Q6 fiber label x4 is occupation n1.
    z_first = tensor([Z, I2, I2])
    q4_zero = sc(0.5, add(I, z_first))
    q4_one = sc(0.5, add(I, sc(-1, z_first)))
    F0 = mm(pplus, q4_zero)
    F1 = mm(pplus, q4_one)

    # SU(2) on fermion modes 2 and 3.
    t23x = T[5]  # T_6
    t23y = T[6]  # T_7
    t23z = sc(0.5, add(sc(-1, T[2]), sc(sqrt(3), T[7])))
    su2_error = max(
        err(comm(t23x, t23y), sc(1j, t23z)),
        err(comm(t23y, t23z), sc(1j, t23x)),
        err(comm(t23z, t23x), sc(1j, t23y)),
    )

    # Existing four-Majorana Q6 logical Pauli pair.
    logical_x = sc(1j, mm(gammas[3], gammas[4]))  # -X5 X0
    logical_z = sc(1j, mm(gammas[4], gammas[5]))  # -Z0
    pauli_error = max(
        err(mm(logical_x, logical_x), I),
        err(mm(logical_z, logical_z), I),
        err(add(mm(logical_x, logical_z),
                mm(logical_z, logical_x)), zero(8)),
    )

    # On x4=0: X_M=-2 T_6 and Z_M=-2 T_23,z.
    doublet_pauli_error = max(
        err(mm(F0, mm(add(logical_x, sc(2, t23x)), F0)), zero(8)),
        err(mm(F0, mm(add(logical_z, sc(2, t23z)), F0)), zero(8)),
    )
    # On x4=1, SU(2)_23 acts trivially on the two singlet states.
    singlet_action_error = max(
        err(mm(F1, mm(t23x, F1)), zero(8)),
        err(mm(F1, mm(t23y, F1)), zero(8)),
        err(mm(F1, mm(t23z, F1)), zero(8)),
    )

    full_su3_fiber_commutator = max(
        err(comm(t, F0), zero(8)) for t in T
    )
    su2_fiber_commutator = max(
        err(comm(t, F0), zero(8)) for t in (t23x, t23y, t23z)
    )
    q4_mixing = max(
        err(comm(T[a], q4_zero), zero(8)) for a in (0, 1, 3, 4)
    )

    # Lift T_A to the six-coordinate Q6 source order and test spectators.
    spectator_commutator_error = 0.0
    for t in T:
        full_t = kron(kron(kron(I2, I2), I2), t)
        for q in range(3):
            factors = [I2] * 6
            factors[q] = Z
            spectator = tensor(factors)
            spectator_commutator_error = max(
                spectator_commutator_error,
                err(comm(full_t, spectator), zero(64))
            )

    assert clifford_error < 1e-12
    assert canonical_error < 1e-12
    assert su3_error < 1e-12
    assert parity_identity_error < 1e-12
    assert parity_commutator_error < 1e-12
    assert number_commutator_error < 1e-12
    assert odd_decomposition_error < 1e-12
    assert p3_singlet_error < 1e-12
    assert ranks == {"P_f_plus": 4, "N1": 3, "N3": 1}
    assert projector_rank(F0) == 2 and projector_rank(F1) == 2
    assert su2_error < 1e-12
    assert pauli_error < 1e-12
    assert doublet_pauli_error < 1e-12
    assert singlet_action_error < 1e-12
    assert full_su3_fiber_commutator > 1e-12
    assert su2_fiber_commutator < 1e-12
    assert q4_mixing > 1e-12
    assert spectator_commutator_error < 1e-12

    return {
        "dimension": 8,
        "active_Q6_coordinates": ["x4", "x5", "x0"],
        "spectator_Q6_coordinates": ["x1", "x2", "x3"],
        "majorana_clifford_error": clifford_error,
        "fermion_CAR_error": canonical_error,
        "su3_lie_algebra_error": su3_error,
        "su3_generators": 8,
        "su3_preserves_total_fermion_parity": parity_commutator_error < 1e-12,
        "su3_preserves_total_number": number_commutator_error < 1e-12,
        "fixed_parity_decomposition": "P_f=+1 = Lambda^1(C^3) [3] + Lambda^3(C^3) [1]",
        "fixed_parity_dimension_ranks": ranks,
        "four_Majorana_Q6_fiber_ranks": {
            "x4=0": projector_rank(F0), "x4=1": projector_rank(F1)
        },
        "SU2_23": {
            "generators": ["T_6", "T_7", "(-T_3+sqrt(3)T_8)/2"],
            "lie_algebra_error": su2_error,
            "x4=0_action": "defining doublet; X_M=-2 T_6 and Z_M=-2 T_23,z",
            "x4=1_action": "two SU(2) singlets; SU(2) acts trivially on this rank-2 fiber",
            "doublet_Pauli_intertwiner_error": doublet_pauli_error,
            "singlet_action_error": singlet_action_error,
        },
        "full_SU3_vs_Q6_fibers": {
            "preserves_total_parity": True,
            "preserves_each_x4_fiber": False,
            "x4_mixing_witness": q4_mixing,
            "max_commutator_with_x4_zero_fiber_projector": full_su3_fiber_commutator,
            "SU2_23_preserves_x4_fiber": su2_fiber_commutator < 1e-12,
        },
        "spectator_sector_labels_commutator_error": spectator_commutator_error,
        "logical_Pauli_error": pauli_error,
        "status": "EXACT_SU3_REPRESENTATION_AND_SU2_LOGICAL_FIBER_AUDIT",
        "limitations": [
            "The SU(3) action is an algebraic fermionic representation, not QCD color gauge dynamics.",
            "The full SU(3) mixes x4 fibers; it is not confined to one fixed Q6 logical fiber.",
            "SU(2)_23 is a logical doublet only on x4=0; on x4=1 it acts trivially on two singlets.",
            "A full 192-edge Pauli expansion of all eight T_A is not audited here.",
            "No Mobius holonomy or topological protection is established by this script."
        ],
    }


if __name__ == "__main__":
    print(json.dumps(audit_su3_fiber(), indent=2, sort_keys=True))
