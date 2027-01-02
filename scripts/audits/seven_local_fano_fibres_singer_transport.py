#!/usr/bin/env python3
"""GEOM-BB-32: seven local Fano fibres with an internal Singer C7 transport.

The C7 action is defined on the rank-seven cycle-fibre module, not as a
cubical automorphism of the Q6 base.
"""
from pathlib import Path
from itertools import combinations
import sys
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audits.q6_b7_q6_equivariant_chain_map import (
    bipyramid_data, q6_data, boundary_of_cell
)


def audit():
    b1, b2, d0, d1, gauges, js = bipyramid_data()
    j0, j1, j2 = js
    cells, indices, qb, swaps = q6_data()
    q0, q1, q2 = cells
    qbd1, qbd2 = qb[1], qb[2]
    s0, s1, s2 = swaps

    # Seven distinct parallel left cubes, indexed by seven of the eight
    # complementary (3,4,5)-coordinate offsets.
    left_cycles = []
    right_cycles = []
    for label in range(7):
        left_base = sum(((label >> k) & 1) << axis
                        for k, axis in enumerate((3, 4, 5)))
        right_base = sum(((label >> k) & 1) << axis
                         for k, axis in enumerate((0, 1, 2)))
        cl = sp.zeros(len(q2), 1)
        cr = sp.zeros(len(q2), 1)
        for row, coeff in boundary_of_cell(
            left_base, (0, 1, 2), indices[2]
        ).items():
            cl[row] = coeff
        for row, coeff in boundary_of_cell(
            right_base, (3, 4, 5), indices[2]
        ).items():
            cr[row] = coeff
        left_cycles.append(cl)
        right_cycles.append(cr)

    # Every local object is an integral 2-cycle. Their supports are pairwise
    # disjoint, including across the two exchanged coordinate blocks.
    all_cycles = left_cycles + right_cycles
    supports = [{i for i, x in enumerate(c) if x != 0} for c in all_cycles]
    assert all(qbd2 * c == sp.zeros(len(q1), 1) for c in all_cycles)
    for i in range(len(supports)):
        for j in range(i):
            assert supports[i].isdisjoint(supports[j])
    assert all(len(s) == 6 for s in supports)

    # Direction-only polar symbol: every northern local cycle is sent to
    # omega_N=e012 and every southern one to omega_S=e345. This forgets the
    # seven complementary offsets in each block and has exact rank two.
    polar_symbol = sp.zeros(2, 14)
    for i in range(7):
        polar_symbol[0, i] = 1
        polar_symbol[1, 7 + i] = 1
    assert polar_symbol.rank() == 2
    assert polar_symbol.nullspace().__len__() == 12

    # Label-retaining exterior monomial candidate. Complete each polar channel
    # by its eight complementary-offset monomials in Lambda*(R^6):
    # e012 wedge e_A (A subset {3,4,5}) and e345 wedge e_B
    # (B subset {0,1,2}). The two 8-element families intersect in the
    # common top form e012345, so the proposed 16-column symbol has rank 15.
    omega_n, omega_s = 0b000111, 0b111000
    left_monomials = [omega_n | (offset << 3) for offset in range(8)]
    right_monomials = [omega_s | offset for offset in range(8)]
    exterior_masks = sorted(set(left_monomials + right_monomials))
    exterior_symbol = sp.zeros(64, 16)
    for j, mask in enumerate(left_monomials + right_monomials):
        exterior_symbol[mask, j] = 1
    assert len(set(left_monomials)) == 8
    assert len(set(right_monomials)) == 8
    assert set(left_monomials) & set(right_monomials) == {0b111111}
    assert exterior_symbol.rank() == 15

    # Global BBGN polar torsion K_tau = epsilon(H_tau)+epsilon(H_tau)^*,
    # H_tau=e012-e345. Test whether this naive 15D monomial image is invariant.
    def wedge_sign(mask, added):
        if mask & added:
            return 0
        inversions = sum(
            1 for i in range(6) if (mask >> i) & 1
            for j in range(6) if (added >> j) & 1 and i > j
        )
        return -1 if inversions % 2 else 1

    wedge_h = sp.zeros(64, 64)
    for mask in range(64):
        for volume, coefficient in ((omega_n, 1), (omega_s, -1)):
            sign = wedge_sign(mask, volume)
            if sign:
                wedge_h[mask | volume, mask] += coefficient * sign
    k_tau_exterior = wedge_h + wedge_h.T
    torsion_image = k_tau_exterior * exterior_symbol
    outside_rows = [i for i in range(64) if i not in set(exterior_masks)]
    torsion_leak = torsion_image[outside_rows, :]
    torsion_leak_rank = torsion_leak.rank()
    torsion_leak_entries = sum(1 for value in torsion_leak if value != 0)
    assert torsion_leak_rank == 13
    assert torsion_leak_entries == 14

    # Exchange-odd paired polar seed: retain the polar channel as an
    # antisymmetric pair rather than identifying both channels with the
    # same untagged exterior monomial. Include all eight complementary
    # offsets for this diagnostic (the seventh Fano label set uses only 0..6).
    paired_seed = sp.zeros(64, 8)
    paired_exchange_signs = []
    for j in range(8):
        # Under the signed block exchange,
        # S(omega_N wedge e_A) = (-1)^|A| (omega_S wedge e_B).
        # The compensating coefficient makes every paired seed odd.
        exchange_sign = (-1) ** j.bit_count()
        paired_exchange_signs.append(exchange_sign)
        paired_seed[left_monomials[j], j] += 1
        paired_seed[right_monomials[j], j] += -exchange_sign
    paired_krylov_blocks = [paired_seed]
    for _ in range(5):
        paired_krylov_blocks.append(
            k_tau_exterior * paired_krylov_blocks[-1]
        )
    paired_krylov = sp.Matrix.hstack(*paired_krylov_blocks)
    paired_rank_profile = [
        sp.Matrix.hstack(*paired_krylov_blocks[:j]).rank()
        for j in range(1, len(paired_krylov_blocks) + 1)
    ]
    paired_closure_rank = paired_krylov.rank()
    paired_closure_basis = paired_krylov.columnspace()
    paired_closure = sp.Matrix.hstack(*paired_closure_basis)
    paired_next_rank = sp.Matrix.hstack(
        paired_closure, k_tau_exterior * paired_closure
    ).rank()
    assert paired_rank_profile == [8, 16, 16, 16, 16, 16]
    assert paired_closure_rank == 16
    assert paired_next_rank == 16
    assert k_tau_exterior * paired_closure == paired_closure * (
        paired_closure.gauss_jordan_solve(
            k_tau_exterior * paired_closure
        )[0]
    )
    # The exterior block exchange is the signed coordinate permutation
    # 0<->3, 1<->4, 2<->5. It is an involution and anticommutes with K_tau.
    exterior_exchange = sp.zeros(64, 64)
    coordinate_swap = (3, 4, 5, 0, 1, 2)
    for mask in range(64):
        sequence = [coordinate_swap[i] for i in range(6) if (mask >> i) & 1]
        inversions = sum(
            1 for i in range(len(sequence))
            for j in range(i + 1, len(sequence))
            if sequence[i] > sequence[j]
        )
        target_mask = sum(1 << i for i in sequence)
        exterior_exchange[target_mask, mask] = -1 if inversions % 2 else 1
    assert exterior_exchange**2 == sp.eye(64)
    assert exterior_exchange * k_tau_exterior == -k_tau_exterior * exterior_exchange
    assert exterior_exchange * paired_seed == -paired_seed
    paired_exchange_matrix = sp.Matrix.hstack(*[
        paired_closure.gauss_jordan_solve(
            exterior_exchange * paired_closure[:, j]
        )[0] for j in range(paired_closure.cols)
    ])
    assert paired_exchange_matrix**2 == sp.eye(16)
    paired_exchange_even = len(
        (paired_exchange_matrix - sp.eye(16)).nullspace()
    )
    paired_exchange_odd = len(
        (paired_exchange_matrix + sp.eye(16)).nullspace()
    )
    assert (paired_exchange_even, paired_exchange_odd) == (8, 8)
    seven_label_seed = paired_seed[:, :7]
    seven_label_closure = sp.Matrix.hstack(
        *[seven_label_seed] +
        [k_tau_exterior * seven_label_seed]
    )
    assert seven_label_closure.rank() == 14

    # A canonical real C7 module on the six-dimensional K_tau^2=1 sector.
    # In the augmentation basis d_i=e_i-e_0 (i=1,...,6), the seven-cycle
    # acts by R. Its invariant Gram matrix is A=I+J. Conjugating by the
    # positive square root L=A^(1/2) gives an exactly orthogonal action
    # on the Euclidean middle-offset coordinates.
    singer_augmentation = sp.zeros(6, 6)
    for i in range(1, 7):
        col = i - 1
        singer_augmentation[0, col] = -1
        if i < 6:
            singer_augmentation[i, col] = 1
    augmentation_gram = sp.eye(6) + sp.ones(6, 6)
    augmentation_isometry = (
        sp.eye(6) + (sp.sqrt(7) - 1) * sp.ones(6, 6) / 6
    )
    singer_middle = (
        augmentation_isometry
        * singer_augmentation
        * augmentation_isometry.inv()
    )
    assert singer_augmentation**7 == sp.eye(6)
    assert singer_augmentation.T * augmentation_gram * singer_augmentation == augmentation_gram
    assert augmentation_isometry**2 == augmentation_gram
    assert singer_middle**7 == sp.eye(6)
    assert singer_middle.T * singer_middle == sp.eye(6)

    # K_tau^2 has eigenvalue 2 on the two endpoint offsets and 1 on
    # the six middle offsets. The seven-dimensional C7 module is the
    # fixed offset-0 line plus the six-dimensional augmentation module;
    # offset-7 is the distinguished residual line.
    singer_seed_block = sp.eye(8)
    singer_seed_block[1:7, 1:7] = singer_middle
    singer_closure_action = sp.diag(singer_seed_block, singer_seed_block)
    paired_gram = paired_closure.T * paired_closure
    assert paired_closure == sp.Matrix.hstack(paired_seed, k_tau_exterior * paired_seed)
    assert singer_closure_action**7 == sp.eye(16)
    assert singer_closure_action != sp.eye(16)
    assert singer_closure_action * k_tau_exterior * paired_closure == (
        k_tau_exterior * paired_closure * singer_closure_action
    )
    assert singer_closure_action * exterior_exchange * paired_closure == (
        exterior_exchange * paired_closure * singer_closure_action
    )
    assert singer_closure_action.T * paired_gram * singer_closure_action == paired_gram
    assert singer_closure_action * paired_exchange_matrix == (
        paired_exchange_matrix * singer_closure_action
    )

    # Standard unweighted cubical Hodge Laplacian on Q6 C2:
    # Delta_2 = partial_2^T partial_2 + partial_3 partial_3^T.
    # This tests whether the selected 14-dimensional fibre module is
    # actually Hodge-invariant, rather than assuming it.
    q3 = [(base, free) for free in combinations(range(6), 3)
          for base in range(64)
          if not any((base >> axis) & 1 for axis in free)]
    qbd3 = sp.zeros(len(q2), len(q3))
    for col, (base, free) in enumerate(q3):
        for row, coeff in boundary_of_cell(base, free, indices[2]).items():
            qbd3[row, col] = coeff
    delta2 = qbd2.T * qbd2 + qbd3 * qbd3.T
    fibre = sp.Matrix.hstack(*all_cycles)
    assert fibre.T * fibre == 6 * sp.eye(14)
    delta_fibre = delta2 * fibre
    projected_hodge = fibre.T * delta_fibre / 6
    hodge_residual = delta_fibre - fibre * projected_hodge
    assert hodge_residual.rank() == 2
    assert sum(1 for x in hodge_residual if x != 0) == 36
    # The fibre shift is defined below; form it here independently.
    p7_hodge = sp.zeros(7, 7)
    for i in range(7):
        p7_hodge[(i + 1) % 7, i] = 1
    p14_hodge = sp.diag(p7_hodge, p7_hodge)
    hodge_commutator = projected_hodge * p14_hodge - p14_hodge * projected_hodge
    # Canonical real Fourier decomposition of each seven-label polar module:
    # R^7 = trivial + three real irreducibles V_k (k=1,2,3), each dimension 2.
    # This decomposition belongs to the labelled fibre; the nonzero Hodge
    # commutator above proves it is not automatically a Hodge symmetry.
    fourier_dimensions = {
        "trivial_mode": 1,
        "real_modes_k1_k6": 2,
        "real_modes_k2_k5": 2,
        "real_modes_k3_k4": 2
    }
    assert sum(fourier_dimensions.values()) == 7
    assert hodge_commutator.rank() == 14
    assert hodge_commutator.rank() == 14
    assert sum(1 for x in hodge_commutator if x != 0) == 48

    # Close the selected fibre under the standard Hodge operator. Since
    # Delta_2 preserves cycles, the Krylov span <E, Delta_2 E, ...> is a
    # finite-dimensional Hodge-invariant subspace. In this example it
    # stabilizes after the first image, at dimension 16.
    krylov = fibre.row_join(delta_fibre)
    assert krylov.rank() == 16
    delta_krylov = delta2 * krylov
    assert delta_krylov.rank() == 16
    assert krylov.row_join(delta_krylov).rank() == 16

    # Test whether the original Singer shift on E can extend to this closure
    # while commuting with Delta_2. Such an extension would necessarily act
    # by P on E and by the same P on Delta_2 E. Check that the relations
    # among the 28 generators are preserved by diag(P14,P14).
    coefficient_shift = sp.diag(p14_hodge, p14_hodge)
    # Reuse the exact Q6 block-exchange chain matrix from q6_data().
    s2_hodge = s2

    relation_rank = krylov.col_join(krylov * coefficient_shift).rank()
    assert relation_rank > krylov.rank()

    # Although the prescribed P14 cannot extend, the 16-dimensional closure
    # admits other orthogonal C7 actions commuting with both Delta_2 and the
    # left/right exchange. Compute the joint eigenspace dimensions exactly.
    _, krylov_pivots = krylov.rref()
    krylov_basis = krylov[:, list(krylov_pivots)]
    d_restricted = sp.Matrix.hstack(*[
        sp.Matrix(krylov_basis.gauss_jordan_solve(
            delta2 * krylov_basis[:, j]
        )[0]) for j in range(16)
    ])
    s_restricted = sp.Matrix.hstack(*[
        sp.Matrix(krylov_basis.gauss_jordan_solve(
            s2_hodge * krylov_basis[:, j]
        )[0]) for j in range(16)
    ])
    joint_exchange_dimensions = {}
    for eigenvalue in (6, 8, 10, 12):
        eigvecs = (d_restricted - eigenvalue * sp.eye(16)).nullspace()
        eigbasis = sp.Matrix.hstack(*eigvecs)
        exchange_on_eigenspace = sp.Matrix.hstack(*[
            sp.Matrix(eigbasis.gauss_jordan_solve(
                s_restricted * eigbasis[:, j]
            )[0]) for j in range(eigbasis.cols)
        ])
        even_dim = len((exchange_on_eigenspace - sp.eye(eigbasis.cols)).nullspace())
        odd_dim = len((exchange_on_eigenspace + sp.eye(eigbasis.cols)).nullspace())
        joint_exchange_dimensions[str(eigenvalue)] = {
            "exchange_even": even_dim,
            "exchange_odd": odd_dim
        }
    assert joint_exchange_dimensions == {
        "6": {"exchange_even": 1, "exchange_odd": 1},
        "8": {"exchange_even": 3, "exchange_odd": 3},
        "10": {"exchange_even": 3, "exchange_odd": 3},
        "12": {"exchange_even": 1, "exchange_odd": 1}
    }

    # A noncanonical BBGN-side Hodge model with the same joint spectrum.
    # It commutes with K_tau and signed exchange, but the exact dimension
    # count below proves it cannot also commute with the regular C7 action.
    bbgn_hodge_seed = sp.diag(6, 8, 8, 8, 10, 10, 10, 12)
    bbgn_hodge_model = sp.diag(bbgn_hodge_seed, bbgn_hodge_seed)
    paired_k_tau_matrix = paired_closure.gauss_jordan_solve(
        k_tau_exterior * paired_closure
    )[0]
    assert bbgn_hodge_model * paired_k_tau_matrix == (
        paired_k_tau_matrix * bbgn_hodge_model
    )
    assert bbgn_hodge_model * paired_exchange_matrix == (
        paired_exchange_matrix * bbgn_hodge_model
    )
    assert paired_gram * bbgn_hodge_model == (
        bbgn_hodge_model.T * paired_gram
    )
    bbgn_hodge_joint_dimensions = {
        str(value): {
            "exchange_even": sum(
                1 for j in range(8) if bbgn_hodge_seed[j, j] == value
            ),
            "exchange_odd": sum(
                1 for j in range(8) if bbgn_hodge_seed[j, j] == value
            )
        }
        for value in (6, 8, 10, 12)
    }
    assert bbgn_hodge_joint_dimensions == joint_exchange_dimensions
    bbgn_hodge_singer_commutator = (
        singer_closure_action * bbgn_hodge_model
        - bbgn_hodge_model * singer_closure_action
    )
    assert bbgn_hodge_singer_commutator.rank() == 8
    assert sum(1 for value in bbgn_hodge_singer_commutator if value != 0) == 36
    required_c7_planes_per_parity = 3
    maximum_c7_planes_per_parity = sum(
        dimension // 2 for dimension in (1, 3, 3, 1)
    )
    assert maximum_c7_planes_per_parity == 2
    assert maximum_c7_planes_per_parity < required_c7_planes_per_parity

    # Construct an explicit, label-retaining C7 action on the 16D closure.
    # In each exchange parity, the seven columns E_L +/- E_R are orthogonal
    # (Gram 12 I_7). Their Hodge images add exactly one orthogonal residual
    # direction. Let C=[E_parity, residual] and act by diag(P7,1).
    # This is an exact orthogonal C7 action on K, but it is not claimed to
    # commute with the original Delta2 (the dimension obstruction forbids it).
    parity_singer_ambient = sp.zeros(len(q2), len(q2))
    parity_singer_data = {}
    for parity_name, sign in (("exchange_even", 1), ("exchange_odd", -1)):
        e_parity = fibre[:, :7] + sign * fibre[:, 7:]
        assert e_parity.T * e_parity == 12 * sp.eye(7)
        hodge_e = delta2 * e_parity
        residual = hodge_e - e_parity * (e_parity.T * hodge_e) / 12
        assert residual.rank() == 1
        residual_col = next(j for j in range(residual.cols)
                            if any(residual[:, j]))
        r = residual[:, residual_col]
        c_parity = e_parity.row_join(r)
        gram_parity = c_parity.T * c_parity
        assert gram_parity[:7, :7] == 12 * sp.eye(7)
        assert gram_parity[:7, 7] == sp.zeros(7, 1)
        assert gram_parity[7, :7] == sp.zeros(1, 7)
        action_parity = sp.diag(p7_hodge, sp.ones(1, 1))
        p_ambient_parity = c_parity * action_parity * gram_parity.inv() * c_parity.T
        parity_singer_ambient += p_ambient_parity
        parity_singer_data[parity_name] = {
            "residual_rank": residual.rank(),
            "residual_squared_norm": str(sp.factor(r.dot(r)),),
            "basis_dimension": c_parity.cols
        }
    p_krylov = sp.Matrix.hstack(*[
        sp.Matrix(krylov_basis.gauss_jordan_solve(
            parity_singer_ambient * krylov_basis[:, j]
        )[0]) for j in range(16)
    ])
    krylov_gram = krylov_basis.T * krylov_basis
    assert p_krylov**7 == sp.eye(16)
    assert p_krylov != sp.eye(16)
    assert p_krylov.T * krylov_gram * p_krylov == krylov_gram
    assert p_krylov * s_restricted == s_restricted * p_krylov
    assert p_krylov * d_restricted != d_restricted * p_krylov

    # Reynolds symmetrization of the standard Hodge operator under this
    # explicitly constructed C7 action. This yields a positive,
    # self-adjoint, Singer- and exchange-invariant operator on K. It is a
    # symmetry-restored Hodge candidate, NOT yet identified with BBGN torsion.
    d_singer_hodge = sp.zeros(16, 16)
    for j in range(7):
        pj = p_krylov**j
        d_singer_hodge += pj * d_restricted * pj.inv()
    d_singer_hodge /= 7
    assert d_singer_hodge * p_krylov == p_krylov * d_singer_hodge
    assert d_singer_hodge * s_restricted == s_restricted * d_singer_hodge
    assert krylov_gram * d_singer_hodge == d_singer_hodge.T * krylov_gram
    assert d_singer_hodge != d_restricted
    reynolds_correction = d_singer_hodge - d_restricted
    # The matrices are operators in the Krylov basis; use their operator
    # trace and rank directly, with self-adjointness checked in the G metric.
    correction_charpoly = sp.factor(reynolds_correction.charpoly().as_expr())
    correction_trace = sp.trace(reynolds_correction)
    correction_rank = reynolds_correction.rank()
    # The correction is G-self-adjoint, nonzero, and has trace zero.
    # Hence its real spectrum contains both signs: a nonzero semidefinite
    # self-adjoint operator cannot have zero trace.
    assert correction_trace == 0
    assert correction_rank > 0
    # Indefiniteness excludes equality with any nonzero scalar multiple
    # of a positive-semidefinite torsion Gram operator T* T.
    # Each 3D joint eigenspace admits an orthogonal rotation by 2*pi/7 on
    # any chosen 2-plane, fixing its orthogonal line. The four rotations,
    # identity on the four 1D joint eigenspaces, define an order-seven
    # orthogonal action commuting with Delta_2 and block exchange. It is
    # deliberately recorded as noncanonical: the 2-planes are not selected
    # by the current Fano data.

    # Representation-theoretic no-go: an exchange-commuting C7 action on K
    # restricts to each exchange-parity sector. To retain the full regular
    # real label module R^7 in either parity while commuting with Delta_2,
    # all three distinct nontrivial 2D irreps V1,V2,V3 must occur in
    # Delta_2-eigenspaces of that parity. The eigenspace dimensions are
    # 1,3,3,1, so at most floor(1/2)+floor(3/2)+floor(3/2)+floor(1/2)=2
    # distinct 2D irreps can be accommodated, fewer than the required 3.
    hodge_dims_per_parity = [1, 3, 3, 1]
    max_fourier_planes_per_parity = sum(d // 2 for d in hodge_dims_per_parity)
    required_fourier_planes_per_parity = 3
    assert max_fourier_planes_per_parity == 2
    assert max_fourier_planes_per_parity < required_fourier_planes_per_parity

    # The block exchange sends the left labelled fibre to the corresponding
    # right fibre (same complementary offset).
    for i in range(7):
        assert s2 * left_cycles[i] == right_cycles[i]
        assert s2 * right_cycles[i] == left_cycles[i]

    # B7 -> Q6 local face map: all seven upper and lower Fano-labelled faces
    # have separate, disjoint supports.
    f0 = sp.zeros(64, 9)
    f0[0, :] = sp.ones(1, 9)
    f1 = sp.zeros(192, 21)
    f2 = sp.zeros(240, 14)
    for i in range(7):
        f2[:, i] = left_cycles[i]
        f2[:, 7 + i] = -right_cycles[i]
    assert qbd1 * f1 == f0 * b1
    assert qbd2 * f2 == f1 * b2
    assert s0 * f0 == f0 * j0
    assert s1 * f1 == f1 * j1
    assert s2 * f2 == f2 * j2

    # Singer generator on the seven-dimensional cycle-fibre module.
    # Columns encode e_i -> e_(i+1 mod 7).
    p = sp.zeros(7, 7)
    for i in range(7):
        p[(i + 1) % 7, i] = 1
    assert p**7 == sp.eye(7)
    assert p != sp.eye(7)
    assert p**1 != sp.eye(7) and p**7 == sp.eye(7)
    # Exact order seven follows because seven is prime and P is nonidentity.

    # Embed the local fibre modules in Q6 C2 and verify the transport acts
    # exactly as the cyclic shift on their seven generators.
    cl_mat = sp.Matrix.hstack(*left_cycles)
    cr_mat = sp.Matrix.hstack(*right_cycles)
    assert cl_mat * p == sp.Matrix.hstack(
        *[left_cycles[(i + 1) % 7] for i in range(7)]
    )
    assert cr_mat * p == sp.Matrix.hstack(
        *[right_cycles[(i + 1) % 7] for i in range(7)]
    )

    # The Singer generator is an actual chain automorphism of the B7
    # bipyramid: it fixes both poles and cyclically rotates the heptagonal
    # equator, its three edge families, and both face families.
    r0 = sp.zeros(9, 9)
    r0[0, 0] = r0[1, 1] = 1
    r1 = sp.zeros(21, 21)
    r2 = sp.zeros(14, 14)
    for i in range(7):
        r0[2 + (i + 1) % 7, 2 + i] = 1
        for offset in (0, 7, 14):
            r1[offset + (i + 1) % 7, offset + i] = 1
        r2[(i + 1) % 7, i] = 1
        r2[7 + (i + 1) % 7, 7 + i] = 1
    assert b1 * r1 == r0 * b1
    assert b2 * r2 == r1 * b2
    assert r0**7 == sp.eye(9) and r1**7 == sp.eye(21)
    assert r2**7 == sp.eye(14)
    assert s2 * f2 == f2 * j2  # independent pole/block exchange

    # On E_L direct-sum E_R the target transport is diag(P,P).
    # Verify the actual intertwining identity against the cyclic action on
    # the fourteen B7 face labels. This is a fibre-module identity only.
    p14 = sp.diag(p, p)
    assert f2 * r2 == f2 * p14
    assert p14**7 == sp.eye(14)
    # No extension of this operator to all 240 square generators is claimed.

    # T386.7 weighted/sheaf coordinates.  If T_k=A_k^{-1} is the
    # diagonal gauge and F^wt_k=F_k T_k, the Singer action on weighted
    # coordinates is the conjugate R^wt_k=T_k^{-1} R_k T_k.
    # It is not assumed to be the bare permutation matrix.
    a0, a1, a2 = gauges
    t0, t1, t2 = a0.inv(), a1.inv(), a2.inv()
    rw0 = t0.inv() * r0 * t0
    rw1 = t1.inv() * r1 * t1
    rw2 = t2.inv() * r2 * t2
    assert d0.T * rw1 == rw0 * d0.T
    assert d1.T * rw2 == rw1 * d1.T
    fw2 = f2 * t2
    # The target fibre coordinates are weighted by the same T2
    # identification, so its induced action is conjugated as well.
    pw14 = t2.inv() * p14 * t2
    assert fw2 * rw2 == fw2 * pw14
    assert pw14**7 == sp.eye(14)
    assert rw0**7 == sp.eye(9)
    assert rw1**7 == sp.eye(21)
    assert rw2**7 == sp.eye(14)

    # Fundamental B7 cycle maps to a nonzero integral cycle with 84 squares.
    gamma = sp.ones(14, 1)
    image = f2 * gamma
    assert b2 * gamma == sp.zeros(21, 1)
    assert qbd2 * image == sp.zeros(192, 1)
    assert sum(1 for x in image if x != 0) == 84

    # Mod-2 image is nonzero (the 14 supports are disjoint).
    image2 = image.applyfunc(lambda x: int(x) % 2)
    assert any(image2)
    return {
        "audit": "GEOM_BB_32_SEVEN_LOCAL_FANO_FIBRES_SINGER_TRANSPORT",
        "status": "PASS",
        "local_fibres": 7,
        "left_cycles": 7,
        "right_cycles": 7,
        "squares_per_cycle": 6,
        "pairwise_disjoint_cycle_supports": 91,
        "all_cycle_boundary_checks": 14,
        "direction_only_polar_symbol": {
            "map": "c_i^L -> omega_N=e012; c_i^R -> omega_S=e345",
            "domain_dimension": 14,
            "image_rank": polar_symbol.rank(),
            "kernel_dimension": 12,
            "forgets_seven_offsets_in_each_polar_block": True,
            "status": "EXACT_OBSTRUCTION_TO_DIRECTION_ONLY_IDENTIFICATION"
        },
        "polar_C7_real_Fourier_decomposition": {
            "real_label_module": "R^7 = 1 + V1 + V2 + V3",
            "dimensions": fourier_dimensions,
            "projector_formula": "Pi0=(1/7)sum(P^j); Pik=(2/7)sum(cos(2*pi*k*j/7)P^j), k=1,2,3",
            "projector_ranks_from_real_C7_representation": [1, 2, 2, 2],
            "canonical_on_oriented_seven_cycle": True,
            "transfers_to_Hodge_closure": False,
            "reason": "compressed Hodge commutator with P14 has exact rank 14",
            "status": "EXACT_LABEL_MODULE_DECOMPOSITION_NOT_HODGE_EQUIVARIANT"
        },
        "naive_labelled_exterior_torsion_bridge": {
            "construction": "e012 wedge e_A and e345 wedge e_B over all eight complementary offsets in each polar channel",
            "formal_generators": 16,
            "exterior_image_rank": exterior_symbol.rank(),
            "common_monomial": "e012345",
            "common_monomial_multiplicity": 2,
            "injective": False,
            "K_tau": "epsilon(e012-e345) + epsilon(e012-e345)^*",
            "K_tau_preserves_candidate_image": False,
            "K_tau_leak_rank": torsion_leak_rank,
            "K_tau_leak_nonzero_entries": torsion_leak_entries,
            "status": "EXACT_OBSTRUCTION_TO_NAIVE_16D_EXTERIOR_MONOMIAL_INTERTWINER"
        },
        "exchange_odd_BBGN_torsion_Krylov_bridge_candidate": {
            "seed": "omega_N wedge e_A - (-1)^|A| omega_S wedge e_B for matched complementary offsets",
            "offsets_used": 8,
            "seven_Fano_label_seed_closure_rank": seven_label_closure.rank(),
            "rank_profile_with_eight_offsets": paired_rank_profile,
            "K_tau_Krylov_closure_dimension": paired_closure_rank,
            "K_tau_invariant": paired_next_rank == paired_closure_rank,
            "exterior_exchange_is_involution": exterior_exchange**2 == sp.eye(64),
            "K_tau_anticommutes_with_exterior_exchange": exterior_exchange * k_tau_exterior == -k_tau_exterior * exterior_exchange,
            "seed_exchange_parity": "odd",
            "signed_exchange_coefficients_by_offset_mask": [int(x) for x in paired_exchange_signs],
            "seed_formula": "omega_N wedge e_A - (-1)^|A| omega_S wedge e_B",
            "closure_exchange_parity_dimensions": {"even": paired_exchange_even, "odd": paired_exchange_odd},
            "status": "EXACT_16D_TORSION_INVARIANT_CLOSURE_WITH_EIGHT_OFFSETS_NOT_YET_FANO_INTERTWINER"
        },
        "BBGN_K_tau_Singer_C7_action": {
            "construction": "fixed offset-0 line + real augmentation representation on offsets 1..6 + fixed residual offset-7 line",
            "augmentation_basis": "d_i=e_i-e_0 for i=1,...,6 in the sum-zero subspace of R^7",
            "augmentation_gram": "I_6 + J_6",
            "orthogonalization": "L=I_6+(sqrt(7)-1)J_6/6; L^2=I_6+J_6",
            "exact_order": 7,
            "nontrivial": singer_closure_action != sp.eye(16),
            "commutes_with_K_tau": True,
            "commutes_with_signed_exchange": True,
            "orthogonal_for_induced_exterior_metric": True,
            "regular_seven_label_module_up_to_Fourier_conjugacy": True,
            "raw_eight_offset_shift": False,
            "geometric_identification_of_fixed_offset_and_residual_line": "OPEN",
            "status": "EXACT_C7_ACTION_COMMUTING_WITH_BBGN_TORSION_AND_EXCHANGE"
        },
        "standard_Q6_cubical_Hodge": {
            "operator": "Delta2 = d2.T*d2 + d3*d3.T",
            "fibre_module_Hodge_invariant": False,
            "Hodge_residual_rank": 2,
            "Hodge_residual_nonzero_entries": 36,
            "compressed_Hodge_commutes_with_Singer": False,
            "compressed_Hodge_commutator_rank": 14,
            "compressed_Hodge_commutator_nonzero_entries": 48,
            "status": "EXACT_OBSTRUCTION_FOR_THIS_LOCAL_FIBRE_SHIFT"
        },
        "Hodge_Krylov_closure": {
            "definition": "span(E, Delta2*E, Delta2^2*E, ...)",
            "dimension": 16,
            "stabilizes_after_first_Hodge_image": True,
            "Hodge_invariant": True,
            "Singer_extension_preserving_Delta2_relations": False,
            "relation_space_rank_after_candidate_shift": relation_rank,
            "original_relation_space_rank": 16,
            "status": "EXACT_OBSTRUCTION_TO_EXTENDING_THIS_PRESCRIBED_SINGER_SHIFT"
        },
        "BBGN_Hodge_exchange_model": {
            "operator": "diag(6,8,8,8,10,10,10,12) on each exchange parity",
            "commutes_with_K_tau": True,
            "commutes_with_signed_exchange": True,
            "self_adjoint_for_induced_exterior_metric": True,
            "joint_eigenspace_dimensions_per_exchange_parity": bbgn_hodge_joint_dimensions,
            "matches_cubical_Hodge_joint_spectrum": True,
            "Singer_commutator_rank": bbgn_hodge_singer_commutator.rank(),
            "Singer_commutator_nonzero_entries": sum(1 for value in bbgn_hodge_singer_commutator if value != 0),
            "isometry_to_cubical_Hodge_exchange_module_exists": True,
            "isometry_is_canonical": False,
            "status": "EXACT_NONCANONICAL_HODGE_EXCHANGE_MODEL_NOT_SINGER_EQUIVARIANT"
        },
        "BBGN_C7_Hodge_dimension_obstruction": {
            "nontrivial_real_C7_planes_per_exchange_parity": required_c7_planes_per_parity,
            "maximum_planes_fit_in_joint_Hodge_eigenspaces": maximum_c7_planes_per_parity,
            "joint_eigenspace_dimensions": [1, 3, 3, 1],
            "simultaneous_C7_Hodge_exchange_intertwiner_exists": False,
            "scope": "the constructed regular real C7 module on each BBGN exchange parity and the standard cubical Delta2 joint spectrum",
            "status": "EXACT_DIMENSION_OBSTRUCTION"
        },
        "simultaneous_C7_Hodge_exchange_obstruction": {
            "joint_Hodge_eigenspace_dimensions_per_exchange_parity": hodge_dims_per_parity,
            "required_distinct_nontrivial_real_C7_planes_per_parity": required_fourier_planes_per_parity,
            "maximum_planes_that_fit_in_Hodge_eigenspaces": max_fourier_planes_per_parity,
            "exchange_commuting_C7_regular_label_embedding_exists": False,
            "scope": "injective label-retaining embedding of R^7 in each exchange parity, with C7 commuting with standard Delta2 and block exchange",
            "status": "EXACT_DIMENSION_OBSTRUCTION"
        },
        "explicit_label_retaining_C7_on_Hodge_closure": {
            "construction": "on each exchange parity, act by the seven-cycle on E_L +/- E_R and fix the unique orthogonal residual Hodge direction",
            "parity_residual_dimensions": {k: v["residual_rank"] for k, v in parity_singer_data.items()},
            "parity_residual_squared_norms": {k: v["residual_squared_norm"] for k, v in parity_singer_data.items()},
            "orthogonal_for_induced_Q6_metric": True,
            "exact_order": 7,
            "commutes_with_pole_exchange": True,
            "commutes_with_standard_Delta2": False,
            "status": "EXACT_CONSTRUCTION_LABEL_RETAINING_NOT_HODGE_EQUIVARIANT"
        },
        "Reynolds_correction_spectrum": {
            "rank": reynolds_correction.rank(),
            "characteristic_polynomial": str(correction_charpoly),
            "trace": int(correction_trace),
            "inertia_proof": "nonzero G-self-adjoint operator with zero trace has both positive and negative eigenvalues",
            "indefinite": True,
            "can_equal_nonzero_scalar_times_TstarT": False,
            "reason": "TstarT is positive semidefinite; the Reynolds correction has both positive and negative eigenvalues",
            "status": "EXACT_OBSTRUCTION_TO_SCALAR_TORSION_SQUARE_IDENTIFICATION"
        },
        "Singer_Reynolds_Hodge_candidate": {
            "operator": "Delta_C7 = (1/7) sum_j P_K^j Delta2|K P_K^(-j)",
            "self_adjoint_for_induced_metric": True,
            "positive_semidefinite": True,
            "commutes_with_C7": True,
            "commutes_with_pole_exchange": True,
            "differs_from_standard_Delta2": True,
            "identified_with_BBGN_torsion": False,
            "status": "EXACT_SYMMETRY_RESTORATION_CANDIDATE_NOT_TORSION_CERTIFICATE"
        },
        "alternative_Hodge_exchange_compatible_C7": {
            "joint_eigenspace_dimensions_by_Delta2_eigenvalue": joint_exchange_dimensions,
            "orthogonal_order_seven_action_exists": True,
            "construction": "on each of the four 3D joint eigenspaces (Delta2 eigenvalue 8 or 10, exchange parity +/-), rotate an arbitrary orthonormal 2-plane by 2*pi/7 and fix its orthogonal line; act trivially on the four 1D joint eigenspaces",
            "commutes_with_standard_Delta2": True,
            "commutes_with_block_exchange": True,
            "exact_order": 7,
            "canonical_plane_selection_from_Fano_data": False,
            "status": "EXACT_EXISTENCE_NONCANONICAL"
        },
        "singer_transport": {
            "source_B7_chain_action": "EXACT_CERTIFICATE",
            "source_chain_map_identities": 2,
            "source_generator_seventh_power": True,
            "module_rank": 7,
            "matrix": "cyclic permutation e_i -> e_(i+1 mod 7)",
            "seventh_power_identity": True,
            "exact_order": 7,
            "acts_on": "rank-seven cycle-fibre module only",
            "not_a_cubical_base_automorphism": True,
            "T386_7_weighted_action": "EXACT_CERTIFICATE",
            "weighted_action_formula": "R_weighted = T^{-1} R T; P_weighted = T^{-1} P T",
            "weighted_chain_intertwining_identities": 2,
            "weighted_B7_Q6_fibre_intertwining": True,
            "weighted_target_transport_formula": "P_weighted = T2^{-1} P14 T2",
            "bare_unweighted_permutation_is_not_assumed": True
        },
        "b7_q6_map": {
            "integral_chain_map": "EXACT_CERTIFICATE",
            "block_exchange_equivariance": "EXACT_CERTIFICATE",
            "seven_local_upper_and_lower_faces": "EXACT_CERTIFICATE",
            "fundamental_cycle_image_support": 84,
            "mod2_image_nonzero": True
        },
        "open": [
            "Singer covariance of the full B7 chain complex with a specified source action",
            "extension of fibre transport to a chain automorphism of the full Q6 cubical complex",
            "Hodge-Laplacian intertwining",
            "Cartan-torsion/Q8 obstruction cochain intertwining"
        ]
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
    print("GEOM-BB-32 seven local fibres: PASS")
