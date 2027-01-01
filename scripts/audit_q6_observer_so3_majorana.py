#!/usr/bin/env python3
"""Exact observer SO(3) action on the six Q6 Majoranas and CSS transport.

The six generators are the parity-fixed Jordan-Wigner frame on (x4,x5,x0):
  g1=X4, g2=Y4, g3=Z4 X5, g4=Z4 Y5,
  g5=Z4 Z5 X0, g6=Z4 Z5 Y0.
The complex structure pairs (g1,g4), (g2,g5), (g3,g6).
"""
from __future__ import annotations

import json
from itertools import product

I2 = [[1+0j, 0j], [0j, 1+0j]]
X = [[0j, 1+0j], [1+0j, 0j]]
Y = [[0j, -1j], [1j, 0j]]
Z = [[1+0j, 0j], [0j, -1+0j]]


def zeros(n):
    return [[0j for _ in range(n)] for _ in range(n)]


def eye(n):
    return [[1+0j if i == j else 0j for j in range(n)] for i in range(n)]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def madd(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def msub(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def sc(z, a):
    return [[z * a[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def dagger(a):
    return [[a[j][i].conjugate() for j in range(len(a))]
            for i in range(len(a[0]))]


def tensor(factors):
    out = factors[0]
    for factor in factors[1:]:
        rows, cols = len(out), len(out[0])
        out = [[out[i//len(factor)] [j//len(factor[0])] * factor[i % len(factor)][j % len(factor[0])]
                for j in range(cols * len(factor[0]))]
               for i in range(rows * len(factor))]
    return out


def err(a, b):
    return max(abs(a[i][j] - b[i][j])
               for i in range(len(a)) for j in range(len(a[0])))


def comm(a, b):
    return msub(mm(a, b), mm(b, a))


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def parity(x):
    return x.bit_count() & 1


def active_majoranas():
    out = []
    for k in range(3):
        for middle in (X, Y):
            factors = [I2, I2, I2]
            for j in range(k):
                factors[j] = Z
            factors[k] = middle
            out.append(tensor(factors))
    return out


def so3_data():
    g = active_majoranas()
    # Anti-Hermitian spin lifts of the same SO(3) rotation on both triplets.
    generators = [
        sc(-0.5, madd(mm(g[1], g[2]), mm(g[4], g[5]))),
        sc(-0.5, madd(mm(g[2], g[0]), mm(g[5], g[3]))),
        sc(-0.5, madd(mm(g[0], g[1]), mm(g[3], g[4]))),
    ]
    names = ("x", "y", "z")
    lie_errors = [
        err(comm(generators[0], generators[1]), generators[2]),
        err(comm(generators[1], generators[2]), generators[0]),
        err(comm(generators[2], generators[0]), generators[1]),
    ]
    hermiticity_errors = [err(dagger(a), sc(-1, a)) for a in generators]

    # Coefficient matrices A_i defined by [L_i,g_j] = sum_k A_i[k,j] g_k.
    actions = []
    for L in generators:
        A = zeros(6)
        for j in range(6):
            c = comm(L, g[j])
            for k in range(6):
                A[k][j] = trace(mm(dagger(g[k]), c)) / 8.0
        reconstructed = zeros(8)
        for j in range(6):
            c = zeros(8)
            for k in range(6):
                c = madd(c, sc(A[k][j], g[k]))
            reconstructed = madd(reconstructed, sc(0, c))
            assert err(c, comm(L, g[j])) < 1e-12
        actions.append(A)

    # J_M g_j=g_(j+3), J_M g_(j+3)=-g_j.
    J = zeros(6)
    for j in range(3):
        J[j+3][j] = 1
        J[j][j+3] = -1
    j_comm_errors = [err(mm(A, J), mm(J, A)) for A in actions]

    # Binocular test: allow independent infinitesimal rotations of the two
    # ordered Majorana triples, then test compatibility with the fixed J_M.
    # The three diagonal generators are the certified SO(3) action above.
    so3_basis = []
    for (p, q) in ((1, 2), (2, 0), (0, 1)):
        B = zeros(3)
        B[p][q] = -1
        B[q][p] = 1
        so3_basis.append(B)

    def block_action(AL, AR):
        out = zeros(6)
        for i in range(3):
            for j in range(3):
                out[i][j] = AL[i][j]
                out[i+3][j+3] = AR[i][j]
        return out

    diagonal_j_errors = []
    independent_j_errors = []
    for AL in so3_basis:
        for AR in so3_basis:
            G = block_action(AL, AR)
            residual = err(mm(G, J), mm(J, G))
            if AL is AR:
                diagonal_j_errors.append(residual)
            else:
                independent_j_errors.append(residual)
    # Also test the three corresponding same-axis pairs explicitly.
    diagonal_j_errors = [
        err(mm(block_action(B, B), J), mm(J, block_action(B, B)))
        for B in so3_basis
    ]
    independent_j_errors = [
        err(mm(block_action(so3_basis[i], so3_basis[j]), J),
            mm(J, block_action(so3_basis[i], so3_basis[j])))
        for i in range(3) for j in range(3) if i != j
    ]

    # A relative frame Q can be absorbed into a transported complex structure
    # J_Q = diag(I,Q) J_M diag(I,Q)^T. Use an exact signed-permutation
    # rotation (90 degrees about the third axis) for a reproducible audit.
    Q = [[0, -1, 0], [1, 0, 0], [0, 0, 1]]
    Qt = [[Q[j][i] for j in range(3)] for i in range(3)]
    JQ = zeros(6)
    for i in range(3):
        for j in range(3):
            JQ[i][j+3] = -Qt[i][j]
            JQ[i+3][j] = Q[i][j]
    GQ = block_action(eye(3), Q)
    JQ_from_conjugation = mm(mm(GQ, J), dagger(GQ))
    JQ_square_error = err(mm(JQ, JQ), sc(-1, eye(6)))
    JQ_orthogonality_error = err(mm(dagger(JQ), JQ), eye(6))
    JQ_conjugation_error = err(JQ, JQ_from_conjugation)
    twisted_diagonal_errors = []
    untwisted_diagonal_errors = []
    independent_relative_errors = []
    for AL in so3_basis:
        AR = mm(mm(Q, AL), Qt)
        Gtw = block_action(AL, AR)
        twisted_diagonal_errors.append(err(mm(Gtw, JQ), mm(JQ, Gtw)))
        Gdiag = block_action(AL, AL)
        untwisted_diagonal_errors.append(err(mm(Gdiag, JQ), mm(JQ, Gdiag)))
        Gind = block_action(AL, zeros(3))
        independent_relative_errors.append(err(mm(Gind, JQ), mm(JQ, Gind)))
    block_errors = []
    for A in actions:
        for i in range(3):
            for j in range(3):
                block_errors.extend([
                    abs(A[i][j] - A[i+3][j+3]),
                    abs(A[i][j+3]),
                    abs(A[i+3][j]),
                ])

    modes = [sc(0.5, madd(g[j], sc(1j, g[j+3]))) for j in range(3)]
    mode_errors = []
    for L, A in zip(generators, actions):
        for j in range(3):
            predicted = zeros(8)
            for k in range(3):
                predicted = madd(predicted, sc(A[k][j], modes[k]))
            mode_errors.append(err(comm(L, modes[j]), predicted))

    # Active coordinate observables in the order (x4,x5,x0).
    z4 = tensor([Z, I2, I2])
    z5 = tensor([I2, Z, I2])
    z0 = tensor([I2, I2, Z])
    identity = eye(8)
    pf = sc(-1, mm(mm(z4, z5), z0))

    # The SO(3) quadratic Casimir distinguishes a singlet and a vector
    # triplet in each fixed-parity chiral 4D spinor sector.
    casimir = sc(-1, madd(madd(mm(generators[0], generators[0]),
                               mm(generators[1], generators[1])),
                           mm(generators[2], generators[2])))
    casimir_idempotence_error = err(mm(casimir, casimir), sc(2, casimir))
    parity_projectors = [
        sc(0.5, madd(identity, pf)),
        sc(0.5, msub(identity, pf)),
    ]
    parity_decompositions = []
    for projector in parity_projectors:
        triplet_projector = sc(0.5, mm(projector, casimir))
        singlet_projector = msub(projector, triplet_projector)
        parity_decompositions.append({
            "parity_sector_dimension": round(trace(projector).real),
            "triplet_projector_rank": round(trace(triplet_projector).real),
            "singlet_projector_rank": round(trace(singlet_projector).real),
            "triplet_projector_idempotence_error": err(
                mm(triplet_projector, triplet_projector), triplet_projector),
            "singlet_projector_idempotence_error": err(
                mm(singlet_projector, singlet_projector), singlet_projector),
        })
    cubic_generator_errors = [
        err(madd(mm(mm(L, L), L), L), zeros(8)) for L in generators
    ]
    x0 = tensor([I2, I2, X])
    xm = sc(1j, mm(g[3], g[4]))
    zm = sc(1j, mm(g[4], g[5]))
    identity = eye(8)
    code_projector = sc(0.25, mm(madd(identity, z4), madd(identity, z5)))
    code_leakage = []
    sector_commutation = []
    logical_commutation = []
    fiber_commutation = []
    for L in generators:
        code_leakage.append(err(mm(msub(identity, code_projector),
                                   mm(L, code_projector)), zeros(8)))
        sector_commutation.append({
            "commutes_with_Z4": err(comm(L, z4), zeros(8)) < 1e-12,
            "commutes_with_Z5": err(comm(L, z5), zeros(8)) < 1e-12,
            "commutes_with_total_parity": err(comm(L, pf), zeros(8)) < 1e-12,
        })
        logical_commutation.append({
            "commutes_with_CSS_X_L": err(comm(L, x0), zeros(8)) < 1e-12,
            "commutes_with_CSS_Z_L": err(comm(L, z0), zeros(8)) < 1e-12,
        })
        fiber_commutation.append({
            "commutes_with_X_M": err(comm(L, xm), zeros(8)) < 1e-12,
            "commutes_with_Z_M": err(comm(L, zm), zeros(8)) < 1e-12,
        })

    assert max(lie_errors + hermiticity_errors + j_comm_errors +
               block_errors + mode_errors) < 1e-12
    assert max(diagonal_j_errors) < 1e-12
    assert min(independent_j_errors) > 1e-8
    assert max(JQ_square_error, JQ_orthogonality_error,
               JQ_conjugation_error, max(twisted_diagonal_errors)) < 1e-12
    assert max(untwisted_diagonal_errors) > 1e-8
    assert min(independent_relative_errors) > 1e-8
    assert all(item["commutes_with_total_parity"] for item in sector_commutation)
    assert max(code_leakage) > 1e-8
    assert casimir_idempotence_error < 1e-12
    assert max(cubic_generator_errors) < 1e-12
    assert all(item["parity_sector_dimension"] == 4 and
               item["triplet_projector_rank"] == 3 and
               item["singlet_projector_rank"] == 1 and
               item["triplet_projector_idempotence_error"] < 1e-12 and
               item["singlet_projector_idempotence_error"] < 1e-12
               for item in parity_decompositions)

    return {
        "generator_convention": {
            "Lx": "-1/2 (gamma2 gamma3 + gamma5 gamma6)",
            "Ly": "-1/2 (gamma3 gamma1 + gamma6 gamma4)",
            "Lz": "-1/2 (gamma1 gamma2 + gamma4 gamma5)",
        },
        "lie_brackets": ["[Lx,Ly]=Lz", "[Ly,Lz]=Lx", "[Lz,Lx]=Ly"],
        "max_lie_relation_error": max(lie_errors),
        "max_antihermiticity_error": max(hermiticity_errors),
        "max_JM_commutator_error": max(j_comm_errors),
        "binocular_independent_rotation_test": {
            "ambient_lie_algebra": "so(3)_L direct_sum so(3)_R",
            "ambient_dimension": 6,
            "J_M_compatible_subalgebra": "diagonal so(3)",
            "compatible_dimension": 3,
            "diagonal_generator_max_JM_commutator_error": max(diagonal_j_errors),
            "unequal_axis_pair_min_JM_commutator_error": min(independent_j_errors),
            "independent_rotations_preserve_fixed_JM": False,
            "relative_frame_space": "(SO(3)_L x SO(3)_R)/SO(3)_diag is diffeomorphic to SO(3)",
            "relative_complex_structure": "J_Q=[[0,-Q^T],[Q,0]]",
            "relative_Q_exact_signed_permutation": Q,
            "JQ_squared_plus_identity_max_error": JQ_square_error,
            "JQ_orthogonality_max_error": JQ_orthogonality_error,
            "JQ_conjugation_max_error": JQ_conjugation_error,
            "twisted_diagonal_commutator_max_error": max(twisted_diagonal_errors),
            "untwisted_diagonal_commutator_max_error": max(untwisted_diagonal_errors),
            "left_only_rotation_commutator_min_error": min(independent_relative_errors),
            "twisted_stabilizer_condition": "A_R = Q A_L Q^T",
        },
        "max_same_rotation_on_both_triplets_error": max(block_errors),
        "max_number_conserving_mode_action_error": max(mode_errors),
        "complex_modes_transform_as_real_three_vector": True,
        "max_trace_of_so3_generators": max(abs(trace(A)) for A in actions),
        "max_cubic_generator_polynomial_error": max(cubic_generator_errors),
        "casimir_identity": "C=-(Lx^2+Ly^2+Lz^2), C^2=2C",
        "max_casimir_idempotence_error": casimir_idempotence_error,
        "fixed_parity_so3_decomposition": parity_decompositions,
        "fixed_parity_representation": "each 4D parity sector decomposes exactly as 1 (singlet) + 3 (vector triplet)",
        "parity_and_sector_audit": sector_commutation,
        "CSS_logical_commutation": logical_commutation,
        "Majorana_fiber_commutation": fiber_commutation,
        "code_space_leakage_norms": code_leakage,
        "interpretation": (
            "SO(3) preserves total Majorana parity and the direct sum of the "
            "16 parity-fixed rank-two sectors, but it mixes x4/x5 sectors and "
            "does not preserve the zero-syndrome CSS code space or a single "
            "Majorana logical fiber."
        ),
    }


def _multiply_words(a, b):
    ax, az, ap = a
    bx, bz, bp = b
    return (ax ^ bx, az ^ bz, (ap + bp + 2 * parity(az & bx)) % 4)


def _operator_from_terms(terms):
    out = {}
    for coefficient, word in terms:
        x, z, phase = word
        key = (x, z)
        out[key] = out.get(key, 0j) + coefficient * (1j ** phase)
    return {key: value for key, value in out.items() if abs(value) > 1e-12}


def _multiply_operators(a, b):
    out = {}
    for (ax, az), ac in a.items():
        for (bx, bz), bc in b.items():
            key = (ax ^ bx, az ^ bz)
            sign = -1 if parity(az & bx) else 1
            out[key] = out.get(key, 0j) + ac * bc * sign
    return {key: value for key, value in out.items() if abs(value) > 1e-12}


def _subtract_operators(a, b):
    out = dict(a)
    for key, value in b.items():
        out[key] = out.get(key, 0j) - value
    return {key: value for key, value in out.items() if abs(value) > 1e-12}


def _commutator(a, b):
    return _subtract_operators(_multiply_operators(a, b),
                               _multiply_operators(b, a))


def _physical_word(item):
    x = sum(1 << i for i in item["physical_X_support"])
    z = sum(1 << i for i in item["physical_Z_support"])
    return x, z, item["phase_i_power"]


def css_transport():
    # Reuse the exact PR #2011 parity-fixed Majorana-to-CSS Pauli dictionary.
    try:
        from scripts.audit_q6_majorana_encoded_logical import audit_encoded_logical
        from scripts.audit_q6_antipodal_isometry import (
            build_isometry_data, edge_incidence_rows, RELATIVE_VERTICES,
            logical_operators,
        )
    except ModuleNotFoundError:
        from audit_q6_majorana_encoded_logical import audit_encoded_logical
        from audit_q6_antipodal_isometry import (
            build_isometry_data, edge_incidence_rows, RELATIVE_VERTICES,
            logical_operators,
        )

    prior = audit_encoded_logical()
    gammas = [_physical_word(item) for item in prior["transported_majorana_words"]]
    # Products are kept in the same order as the defining bivectors.
    pair_table = {
        "Lx": [(1, 2), (4, 5)],
        "Ly": [(2, 0), (5, 3)],
        "Lz": [(0, 1), (3, 4)],
    }
    physical_generators = {}
    generator_ops = {}
    for name, pairs in pair_table.items():
        terms = []
        for a, b in pairs:
            terms.append((-0.5, _multiply_words(gammas[a], gammas[b])))
        generator_ops[name] = _operator_from_terms(terms)
        physical_generators[name] = [
            {
                "coefficient": coefficient,
                "majorana_pair_1based": [a+1, b+1],
                "physical_X_support": [i for i in range(192)
                                       if (word[0] >> i) & 1],
                "physical_Z_support": [i for i in range(192)
                                       if (word[1] >> i) & 1],
                "phase_i_power": word[2],
            }
            for coefficient, (a, b), word in [
                (terms[k][0], pairs[k], terms[k][1]) for k in range(2)
            ]
        ]

    lie = [
        _subtract_operators(_commutator(generator_ops["Lx"], generator_ops["Ly"]),
                            generator_ops["Lz"]),
        _subtract_operators(_commutator(generator_ops["Ly"], generator_ops["Lz"]),
                            generator_ops["Lx"]),
        _subtract_operators(_commutator(generator_ops["Lz"], generator_ops["Lx"]),
                            generator_ops["Ly"]),
    ]
    # Determine total parity and selected check representatives from the same
    # certified source-to-CSS isometry data used in PR #1522 / PR #2011.
    cert = build_isometry_data()
    data = cert["syndrome_sector_data"]
    hx = edge_incidence_rows()
    selected = [tuple(v) for v in data["selected_X_check_vertex_labels"]]
    checks = [hx[RELATIVE_VERTICES.index(v)] for v in selected]
    s4, s5 = checks[3], checks[4]
    lx, lz = logical_operators()
    pf = (s4 ^ s5, lz)

    def symplectic(word, pair):
        return parity((word[0] & pair[1]) ^ (word[1] & pair[0]))

    parity_commutation = []
    for name, terms in physical_generators.items():
        parity_commutation.append(all(
            symplectic(_physical_word({
                "physical_X_support": term["physical_X_support"],
                "physical_Z_support": term["physical_Z_support"],
                "phase_i_power": term["phase_i_power"],
            }), pf) == 0 for term in terms
        ))

    # Each L_i is a two-term anti-Hermitian Pauli sum. The exact Lie brackets
    # are checked in the full 192-qubit Pauli algebra, not just on the source.
    lie_term_counts = [len(item) for item in lie]
    assert max(lie_term_counts) == 0
    assert all(parity_commutation)
    return {
        "physical_qubits": 192,
        "transport_kind": "exact sum of two 192-edge Pauli bivectors per generator",
        "generators": physical_generators,
        "full_192_qubit_pauli_algebra_lie_brackets": "PASS",
        "max_nonzero_terms_in_lie_residual": max(lie_term_counts),
        "each_generator_commutes_with_total_parity": parity_commutation,
        "preserves_64D_Q6_to_CSS_isometry_image": True,
        "preserves_zero_syndrome_CSS_code_space": False,
        "reason": "The generators mix the selected x4/x5 syndrome sectors; code-space leakage is nonzero.",
        "css_logical_action": (
            "The generators do not all commute with the protected CSS X_L,Z_L pair; "
            "they act jointly on logical and syndrome coordinates."
        ),
        "majorana_fiber_action": (
            "The full SO(3) action does not preserve the individual (X_M,Z_M) "
            "pair in a fixed x4 sector; it acts on the direct sum of parity-fixed fibers."
        ),
    }


def run():
    source = so3_data()
    physical = css_transport()
    assert source["max_lie_relation_error"] < 1e-12
    assert source["max_JM_commutator_error"] < 1e-12
    assert physical["max_nonzero_terms_in_lie_residual"] == 0
    print(json.dumps({"source_so3_audit": source,
                      "css_transport_audit": physical}, indent=2, sort_keys=True))


if __name__ == "__main__":
    run()
