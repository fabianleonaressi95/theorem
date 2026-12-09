"""Exact rational 2- and 3-chain extension of the T146 dodecahedron->Q6 lift.

The T146 barycentre/averaged-path maps C0,C1 and dodecahedral boundary D2
are reused.  Unlike the historical Moore-Penrose face fill, this audit
solves B2 C2 = C1 D2 over Q, averages the solution with the antipodal
involution to enforce exact equivariance, and then fills the image of the
dodecahedral fundamental 2-cycle by Q6 cubical 3-cells.

The construction is deterministic (free variables set to zero before
antipodal averaging), rational, and not claimed to be a canonical geometric
embedding or a quasi-isomorphism.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_t146_dodecahedron_q6_dual_barycentre import (
    PSI_SG, Q6_CODES, dual_data, barycentre_lift, dodecahedron_edge_chain_lift,
    dodecahedron_face_boundaries, q6_edge_complex, q6_square_complex,
)
from audits.dodeca_icosa_q6_count_bridge import icosahedral_signed_axis_group
from audits.dodeca_icosa_q6_a5_vertex_lift import (
    a5_equivariant_q6_codes, audit_a5_vertex_lift, act_q6_vertex,
)


def F(value):
    return Fraction(float(value)).limit_denominator(10000)


def rref_solve(A, B):
    """Solve A X=B over Q by RREF; free variables are fixed to zero."""
    m, n = len(A), len(A[0])
    p = len(B[0])
    M = [[F(A[i][j]) for j in range(n)] +
         [F(B[i][k]) for k in range(p)] for i in range(m)]
    pivots = []
    row = 0
    for col in range(n):
        pivot = next((r for r in range(row, m) if M[r][col]), None)
        if pivot is None:
            continue
        M[row], M[pivot] = M[pivot], M[row]
        scale = M[row][col]
        M[row] = [x / scale for x in M[row]]
        for r in range(m):
            if r == row or not M[r][col]:
                continue
            factor = M[r][col]
            M[r] = [M[r][j] - factor * M[row][j]
                    for j in range(n + p)]
        pivots.append(col)
        row += 1
        if row == m:
            break
    for r in range(row, m):
        if not any(M[r][j] for j in range(n)) and any(M[r][n+k] for k in range(p)):
            raise ValueError("inconsistent rational chain equation")
    X = [[Fraction(0) for _ in range(p)] for _ in range(n)]
    for r, col in enumerate(pivots):
        for k in range(p):
            X[col][k] = M[r][n+k]
    return X, len(pivots)


def matmul(A, B):
    rows, inner, cols = len(A), len(B), len(B[0])
    out = [[Fraction(0) for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        for k in range(inner):
            if A[i][k]:
                for j in range(cols):
                    out[i][j] += A[i][k] * B[k][j]
    return out


def transpose(A):
    return [list(row) for row in zip(*A)]


def max_abs(A):
    return max((abs(x) for row in A for x in row), default=Fraction(0))


def q6_cube_3_boundary(squares, square_boundary):
    """Cubical d3: C3(Q6)->C2(Q6), with ordered coordinate orientations."""
    square_index = {}
    for idx, (base, i, j) in enumerate(squares):
        square_index[(base, i, j)] = idx
    columns = []
    for axes in combinations(range(6), 3):
        fixed = [b for b in range(6) if b not in axes]
        for mask in range(8):
            base = sum(((mask >> k) & 1) << b for k, b in enumerate(fixed))
            col = [Fraction(0) for _ in squares]
            for r, axis in enumerate(axes):
                rem = tuple(a for a in axes if a != axis)
                low_base = base
                high_base = base | (1 << axis)
                low = square_index[(low_base, rem[0], rem[1])]
                high = square_index[(high_base, rem[0], rem[1])]
                sign = Fraction((-1) ** r)
                col[high] += sign
                col[low] -= sign
            columns.append(col)
    return transpose(columns)


def signed_cell_action(cells, permutation, signs):
    """Signed action on oriented cubical cells induced by an A5 signed-axis element."""
    index = {cell: i for i, cell in enumerate(cells)}
    target = []
    orientation = []
    for base, axes in cells:
        mapped_axes_raw = tuple(permutation[a] for a in axes)
        mapped_axes = tuple(sorted(mapped_axes_raw))
        inversions = sum(
            mapped_axes_raw[i] > mapped_axes_raw[j]
            for i in range(len(axes)) for j in range(i + 1, len(axes))
        )
        orient = Fraction((-1) ** inversions)
        for axis in axes:
            orient *= signs[axis]
        mapped_base = 0
        axis_set = set(axes)
        for bit_axis in range(6):
            if bit_axis in axis_set:
                continue
            bit = (base >> bit_axis) & 1
            image_bit = bit if signs[bit_axis] == 1 else 1 - bit
            if image_bit:
                mapped_base |= 1 << permutation[bit_axis]
        target_cell = (mapped_base, mapped_axes)
        target.append(index[target_cell])
        orientation.append(orient)
    return target, orientation


def apply_signed_permutation(vector, target, orientation):
    result = [Fraction(0) for _ in vector]
    for source, coefficient in enumerate(vector):
        result[target[source]] += orientation[source] * coefficient
    return result


def signed_vertex_image(state, permutation, signs):
    image = 0
    for axis in range(6):
        bit = (state >> axis) & 1
        image_bit = bit if signs[axis] == 1 else 1 - bit
        if image_bit:
            image |= 1 << permutation[axis]
    return image


def dodecahedral_actions_from_icosa_vertex_permutation(
    faces, edges, cycles, vertex_permutation
):
    """Induce signed actions on the polar-dual dodecahedral cell complex."""
    face_index = {tuple(face): i for i, face in enumerate(faces)}
    d0_target = []
    for face in faces:
        image_face = tuple(sorted(vertex_permutation[v] for v in face))
        d0_target.append(face_index[image_face])
    edge_index = {tuple(edge): i for i, edge in enumerate(edges)}
    d1_target, d1_sign = [], []
    for u, v in edges:
        a, b = d0_target[u], d0_target[v]
        d1_target.append(edge_index[tuple(sorted((a, b)))])
        d1_sign.append(Fraction(1 if a < b else -1))
    d2_target, d2_sign = [], []
    for source_vertex, cycle in enumerate(cycles):
        target_vertex = vertex_permutation[source_vertex]
        target_cycle = cycles[target_vertex]
        mapped = [d0_target[v] for v in cycle]
        same = any(mapped == target_cycle[k:] + target_cycle[:k]
                   for k in range(5))
        reverse = list(reversed(mapped))
        opposite = any(reverse == target_cycle[k:] + target_cycle[:k]
                       for k in range(5))
        if same == opposite:
            raise AssertionError("induced A5 action does not preserve pentagonal face cycle")
        d2_target.append(target_vertex)
        d2_sign.append(Fraction(1 if same else -1))
    return d0_target, d1_target, d1_sign, d2_target, d2_sign


def run_audit():
    x, faces, dual, edges, anti_face, anti_vertex = dual_data(PSI_SG)
    A5_CODES = a5_equivariant_q6_codes()
    a5_vertex_audit = audit_a5_vertex_lift(faces)
    B0 = barycentre_lift(faces, q6_codes=A5_CODES)
    D1, C1f, _, _, _, _, S1 = dodecahedron_edge_chain_lift(
        faces, edges, B0, anti_face, q6_codes=A5_CODES
    )
    D2f, S2f, cycles = dodecahedron_face_boundaries(
        faces, edges, anti_face, anti_vertex, S1
    )
    qedges, qindex, qd1 = q6_edge_complex()
    squares, qd2f, Sq1f, Sq2f = q6_square_complex(qedges, qindex)

    # Convert the already-defined T146 rational path chains and incidence maps.
    C1 = [[F(C1f[i, j]) for j in range(C1f.shape[1])]
          for i in range(C1f.shape[0])]
    D2 = [[F(D2f[i, j]) for j in range(D2f.shape[1])]
          for i in range(D2f.shape[0])]
    B2 = [[F(qd2f[i, j]) for j in range(qd2f.shape[1])]
          for i in range(qd2f.shape[0])]
    S2 = [[F(Sq2f[i, j]) for j in range(Sq2f.shape[1])]
          for i in range(Sq2f.shape[0])]
    Sd2 = [[F(S2f[i, j]) for j in range(S2f.shape[1])]
           for i in range(S2f.shape[0])]

    rhs = matmul(C1, D2)
    C2raw, rank_d2 = rref_solve(B2, rhs)

    # Exact chain-level antipodal average: C2 = (C2raw + Sq2 C2raw Sd2^{-1})/2.
    # Sd2 is a signed permutation, so its inverse is its transpose.
    transported = matmul(matmul(S2, C2raw), transpose(Sd2))
    C2 = [[(C2raw[i][j] + transported[i][j]) / 2
           for j in range(len(D2[0]))] for i in range(len(C2raw))]

    # Lift the same exact A5 action to the source dodecahedral cells through
    # the new equivariant icosahedral vertex-code bijection.
    a5 = sorted(icosahedral_signed_axis_group())
    code_to_vertex = {code: i for i, code in enumerate(A5_CODES)}
    edge_cells = [
        (u, (next(b for b in range(6) if (u ^ v) == (1 << b)),))
        for u, v in qedges
    ]
    source_actions = []
    a5_C2 = [[Fraction(0) for _ in range(len(D2[0]))]
             for _ in range(len(squares))]
    a5_C0_error = Fraction(0)
    a5_C1_error = Fraction(0)
    a5_source_fundamental_error = Fraction(0)
    C0 = transpose([[F(B0[i, j]) for j in range(B0.shape[1])]
                    for i in range(B0.shape[0])])
    for permutation, signs in a5:
        vertex_permutation = [
            code_to_vertex[act_q6_vertex(code, permutation, signs)]
            for code in A5_CODES
        ]
        d0_target, d1_target, d1_sign, d2_target, d2_sign = (
            dodecahedral_actions_from_icosa_vertex_permutation(
                faces, edges, cycles, vertex_permutation
            )
        )
        q0_target = [signed_vertex_image(v, permutation, signs)
                     for v in range(64)]
        q1_target, q1_sign = signed_cell_action(edge_cells, permutation, signs)
        target2, orient2 = signed_cell_action(
            [(base, (i, j)) for base, i, j in squares], permutation, signs
        )
        source_actions.append((d0_target, d1_target, d1_sign,
                               d2_target, d2_sign, target2, orient2))
        # C0 intertwines dodecahedral vertices with Q6 vertices.
        for j in range(len(faces)):
            image = [Fraction(0) for _ in range(64)]
            for i in range(64):
                image[q0_target[i]] += C0[i][j]
            target_column = [C0[i][d0_target[j]] for i in range(64)]
            for i in range(64):
                a5_C0_error = max(a5_C0_error, abs(image[i] - target_column[i]))
        # C1 intertwines oriented dodecahedral edges with Q6 edges.
        for j in range(len(edges)):
            image = [Fraction(0) for _ in qedges]
            for i in range(len(qedges)):
                if C1[i][j]:
                    image[q1_target[i]] += q1_sign[i] * C1[i][j]
            target_column = [C1[i][d1_target[j]] * d1_sign[j]
                             for i in range(len(qedges))]
            for i in range(len(qedges)):
                a5_C1_error = max(a5_C1_error,
                                  abs(image[i] - target_column[i]))
        # Reynolds-average C2 by P_Q2(g) C2 P_D2(g)^(-1).
        for j in range(len(D2[0])):
            jt, sj = d2_target[j], d2_sign[j]
            for i in range(len(squares)):
                it, si = target2[i], orient2[i]
                a5_C2[it][jt] += si * C2[i][j] * sj / 60
        # Fundamental-cycle invariance is checked after z is constructed.

    C2 = a5_C2
    face_residual = matmul(B2, C2)
    face_error = [[face_residual[i][j] - rhs[i][j]
                   for j in range(len(rhs[0]))] for i in range(len(rhs))]
    equiv_left = matmul(S2, C2)
    equiv_right = matmul(C2, Sd2)
    equiv_error = [[equiv_left[i][j] - equiv_right[i][j]
                    for j in range(len(D2[0]))]
                   for i in range(len(equiv_left))]

    # Fundamental dodecahedral 2-cycle: set z_0=1 and solve D2[:,1:] z'=-D2[:,0].
    z_tail, rank_fund = rref_solve(
        [[D2[i][j] for j in range(1, len(D2[0]))] for i in range(len(D2))],
        [[-D2[i][0]] for i in range(len(D2))],
    )
    z = [Fraction(1)] + [z_tail[j][0] for j in range(len(z_tail))]
    dodeca_cycle_error = matmul(D2, [[v] for v in z])
    anti_z = matmul(Sd2, [[v] for v in z])
    orientation_error = [[anti_z[i][0] + z[i]] for i in range(len(z))]
    a5_source_fundamental_error = Fraction(0)
    a5_C2_equivariance_error = Fraction(0)
    for (d0_target, d1_target, d1_sign, d2_target, d2_sign,
         target2, orient2) in source_actions:
        z_image = apply_signed_permutation(z, d2_target, d2_sign)
        for i in range(len(z)):
            a5_source_fundamental_error = max(
                a5_source_fundamental_error, abs(z_image[i] - z[i])
            )
        for j in range(len(D2[0])):
            image = [Fraction(0) for _ in squares]
            for i in range(len(squares)):
                image[target2[i]] += orient2[i] * C2[i][j]
            target_column = [C2[i][d2_target[j]] * d2_sign[j]
                             for i in range(len(squares))]
            for i in range(len(squares)):
                a5_C2_equivariance_error = max(
                    a5_C2_equivariance_error,
                    abs(image[i] - target_column[i])
                )

    image_cycle = matmul(C2, [[v] for v in z])
    q_cycle_error = matmul(B2, image_cycle)

    B3 = q6_cube_3_boundary(squares, qd2f)
    # Choose antipodal 3-cells with free axes (0,1,2), fixed bits
    # (3,4,5) all zero / all one. The antipode reverses a 3-cell
    # orientation, so the SUM of the pair is antipodally odd.
    cube3_cells = []
    for axes in combinations(range(6), 3):
        fixed = [b for b in range(6) if b not in axes]
        for mask in range(8):
            base = sum(((mask >> k) & 1) << b for k, b in enumerate(fixed))
            cube3_cells.append((base, axes))
    cell_index = {cell: i for i, cell in enumerate(cube3_cells)}
    S3 = [[Fraction(0) for _ in cube3_cells] for _ in cube3_cells]
    for j, (base, axes) in enumerate(cube3_cells):
        free_mask = sum(1 << a for a in axes)
        opposite_base = (base ^ 63) & ~free_mask
        S3[cell_index[(opposite_base, axes)]][j] = Fraction(-1)
    w = [[Fraction(0)] for _ in cube3_cells]
    w[cell_index[(0, (0, 1, 2))]][0] = Fraction(1)
    w[cell_index[(56, (0, 1, 2))]][0] = Fraction(1)
    q = matmul(B3, w)
    q_anti_error = matmul(S2, q)

    # Canonical local alternative: include every oriented Q6 3-cell with
    # coefficient 1 iff its three fixed bits are all equal (Hamming weight
    # 0 or 3). This rule is invariant under complement and under relabelling
    # of the six coordinate axes; it does not select a distinguished cell.
    w_local = [[Fraction(0)] for _ in cube3_cells]
    for j, (base, axes) in enumerate(cube3_cells):
        fixed = [b for b in range(6) if b not in axes]
        bits = [(base >> b) & 1 for b in fixed]
        if sum(bits) in (0, 3):
            w_local[j][0] = Fraction(1)
    q_local = matmul(B3, w_local)
    w_local_anti = matmul(S3, w_local)
    w_local_anti_error = [[w_local_anti[i][0] + w_local[i][0]]
                          for i in range(len(w_local))]
    q_local_anti = matmul(S2, q_local)
    q_local_anti_error = [[q_local_anti[i][0] + q_local[i][0]]
                          for i in range(len(q_local))]
    q_local_boundary = matmul(B2, q_local)
    q_local_nonzero = any(row[0] for row in q_local)
    q_local_support = sum(bool(row[0]) for row in q_local)

    # Reynolds projection over the exact proper icosahedral signed-axis A5
    # (order 60), acting on the cubical Q6 chain complex.
    a5 = sorted(icosahedral_signed_axis_group())
    if len(a5) != 60:
        raise AssertionError("the exact icosahedral signed-axis group must have order 60")
    w_local_vector = [row[0] for row in w_local]
    w_a5_vector = [Fraction(0) for _ in cube3_cells]
    a5_actions_3 = []
    a5_actions_2 = []
    a5_chain_action_error = Fraction(0)
    square_cells = [(base, (i, j)) for base, i, j in squares]
    for permutation, signs in a5:
        target3, orient3 = signed_cell_action(cube3_cells, permutation, signs)
        target2, orient2 = signed_cell_action(square_cells, permutation, signs)
        a5_actions_3.append((target3, orient3))
        a5_actions_2.append((target2, orient2))
        # Verify the signed A5 action is a chain action: B2 P3 = P2 B2.
        for col in range(len(cube3_cells)):
            rhs_column = [Fraction(0) for _ in squares]
            for source_row in range(len(squares)):
                coefficient = B3[source_row][col]
                if coefficient:
                    rhs_column[target2[source_row]] += orient2[source_row] * coefficient
            for row in range(len(squares)):
                residual = orient3[col] * B3[row][target3[col]] - rhs_column[row]
                if abs(residual) > a5_chain_action_error:
                    a5_chain_action_error = abs(residual)
        image = apply_signed_permutation(w_local_vector, target3, orient3)
        w_a5_vector = [w_a5_vector[i] + image[i] / 60
                       for i in range(len(w_a5_vector))]

    q_a5_vector = [row[0] for row in matmul(B3, [[v] for v in w_a5_vector])]
    w_a5_invariance = max_abs([
        [v - w_a5_vector[i] for i, v in enumerate(
            apply_signed_permutation(w_a5_vector, target, orient)
        )]
        for target, orient in a5_actions_3
    ])
    q_a5_invariance = max_abs([
        [v - q_a5_vector[i] for i, v in enumerate(
            apply_signed_permutation(q_a5_vector, target, orient)
        )]
        for target, orient in a5_actions_2
    ])
    w_a5_anti = matmul(S3, [[v] for v in w_a5_vector])
    w_a5_anti_error = [[w_a5_anti[i][0] + w_a5_vector[i]]
                       for i in range(len(w_a5_vector))]
    q_a5_anti = matmul(S2, [[v] for v in q_a5_vector])
    q_a5_anti_error = [[q_a5_anti[i][0] + q_a5_vector[i]]
                       for i in range(len(q_a5_vector))]
    q_a5_boundary = matmul(B2, [[v] for v in q_a5_vector])
    q_a5_nonzero = any(q_a5_vector)
    q_a5_support = sum(bool(v) for v in q_a5_vector)

    # The new twelve-code orbit is setwise invariant under all of A5.
    code_set = set(A5_CODES)
    a5_code_stabilizer_order = 0
    for permutation, signs in a5:
        image_codes = {signed_vertex_image(code, permutation, signs)
                       for code in A5_CODES}
        if image_codes == code_set:
            a5_code_stabilizer_order += 1

    # Use the A5-invariant local cycle for the antipodally equivariant
    # rank-one correction. This does not claim that the full T146 map
    # is A5-equivariant: the code-set stabilizer is audited separately.
    q = [[v] for v in q_a5_vector]
    q_anti_error = q_a5_anti_error
    w = [[v] for v in w_a5_vector]
    w_anti_error = w_a5_anti_error

    # Rank-one correction K=q*l^T, where l(z)=1 and l is antipodally odd.
    # Since B2*q=0, this preserves the face-boundary equation.
    z_norm_sq = sum(v * v for v in z)
    ell = [v / z_norm_sq for v in z]
    K = [[q[i][0] * ell[j] for j in range(len(z))]
         for i in range(len(squares))]
    C2_nonzero = [[C2[i][j] + K[i][j] for j in range(len(z))]
                  for i in range(len(squares))]
    corrected_boundary = matmul(B2, C2_nonzero)
    corrected_boundary_error = [[corrected_boundary[i][j] - rhs[i][j]
                                 for j in range(len(rhs[0]))]
                                for i in range(len(rhs))]
    corrected_equiv_left = matmul(S2, C2_nonzero)
    corrected_equiv_right = matmul(C2_nonzero, Sd2)
    corrected_equiv_error = [[corrected_equiv_left[i][j] - corrected_equiv_right[i][j]
                              for j in range(len(z))]
                             for i in range(len(squares))]
    corrected_image = matmul(C2_nonzero, [[v] for v in z])
    corrected_image_error = [[corrected_image[i][0] - q[i][0]]
                             for i in range(len(squares))]
    corrected_image_boundary = matmul(B2, corrected_image)
    corrected_image_nonzero = any(row[0] for row in corrected_image)
    corrected_a5_equivariance_error = Fraction(0)
    for (d0_target, d1_target, d1_sign, d2_target, d2_sign,
         target2, orient2) in source_actions:
        for j in range(len(D2[0])):
            image = [Fraction(0) for _ in squares]
            for i in range(len(squares)):
                image[target2[i]] += orient2[i] * C2_nonzero[i][j]
            target_column = [
                C2_nonzero[i][d2_target[j]] * d2_sign[j]
                for i in range(len(squares))
            ]
            for i in range(len(squares)):
                corrected_a5_equivariance_error = max(
                    corrected_a5_equivariance_error,
                    abs(image[i] - target_column[i])
                )

    filler, rank_d3 = rref_solve(B3, corrected_image)
    fill_error = [[v[0] - corrected_image[i][0]
                   for i, v in enumerate(matmul(B3, filler))]]

    # Verify the Q6 cubical chain identity d2*d3=0 exactly.
    d2d3 = matmul(B2, B3)
    chain_identity_error = max_abs(d2d3)

    # Summaries: all arithmetic after reconstruction is in Q.
    denominators = [v.denominator for row in C2 for v in row]
    filler_denominators = [v.denominator for row in filler for v in row]
    image_support = sum(bool(row[0]) for row in image_cycle)
    filler_support = sum(bool(row[0]) for row in filler)

    checks = {
        "dodecahedron_to_q6_2_boundary_exact": max_abs(face_error) == 0,
        "antipodal_equivariance_exact": max_abs(equiv_error) == 0,
        "dodecahedral_fundamental_cycle_closed": max_abs(dodeca_cycle_error) == 0,
        "antipode_reverses_dodecahedron_orientation": max_abs(orientation_error) == 0,
        "q6_image_is_2_cycle": max_abs(q_cycle_error) == 0,
        "q6_d2_d3_zero_exact": chain_identity_error == 0,
        "q6_image_bounds_in_3_chains": max_abs(fill_error) == 0,
        "chosen_3chain_is_antipodally_odd": max_abs(w_anti_error) == 0,
        "chosen_2cycle_is_antipodally_odd": max_abs(q_anti_error) == 0,
        "local_all_axis_chain_is_antipodally_odd": max_abs(w_local_anti_error) == 0,
        "local_all_axis_cycle_is_antipodally_odd": max_abs(q_local_anti_error) == 0,
        "local_all_axis_cycle_is_closed": max_abs(q_local_boundary) == 0,
        "local_all_axis_cycle_is_nonzero": q_local_nonzero,
        "a5_signed_action_commutes_with_cubical_boundary": a5_chain_action_error == 0,
        "a5_reynolds_cycle_is_invariant": q_a5_invariance == 0,
        "a5_vertex_orbit_is_full_and_stable": a5_code_stabilizer_order == 60,
        "a5_vertex_lift_all_elements_equivariant": a5_vertex_audit["all_60_group_elements_equivariant"],
        "a5_icosahedral_graph_equals_hamming_two_graph": a5_vertex_audit["icosahedral_graph_equals_induced_hamming_two_graph"],
        "a5_C0_vertex_map_equivariant": a5_C0_error == 0,
        "a5_C1_edge_map_equivariant": a5_C1_error == 0,
        "a5_source_fundamental_cycle_invariant": a5_source_fundamental_error == 0,
        "a5_C2_face_map_equivariant": a5_C2_equivariance_error == 0,
        "corrected_chain_map_a5_equivariant": corrected_a5_equivariance_error == 0,
        "a5_reynolds_3chain_is_invariant": w_a5_invariance == 0,
        "a5_reynolds_cycle_is_antipodally_odd": max_abs(q_a5_anti_error) == 0,
        "a5_reynolds_3chain_is_antipodally_odd": max_abs(w_a5_anti_error) == 0,
        "a5_reynolds_cycle_is_closed": max_abs(q_a5_boundary) == 0,
        "a5_reynolds_cycle_is_nonzero": q_a5_nonzero,
        "corrected_chain_map_boundary_exact": max_abs(corrected_boundary_error) == 0,
        "corrected_chain_map_antipodal_equivariance": max_abs(corrected_equiv_error) == 0,
         "corrected_fundamental_cycle_maps_to_q": max_abs(corrected_image_error) == 0,
        "corrected_image_is_nonzero": corrected_image_nonzero,
        "corrected_image_is_2_cycle": max_abs(corrected_image_boundary) == 0,
    }
    if not all(checks.values()):
        raise AssertionError({
            "checks": checks,
            "face_error": str(max_abs(face_error)),
            "equiv_error": str(max_abs(equiv_error)),
            "orientation_error": str(max_abs(orientation_error)),
            "qcycle_error": str(max_abs(q_cycle_error)),
            "fill_error": str(max_abs(fill_error)),
        })

    return {
        "status": "pass",
        "source": "T146 polar-dual dodecahedral cell complex",
        "target": "full cubical Q6 complex through dimensions 0..3",
        "chain_dimensions": {
            "dodecahedron": [20, 30, 12],
            "Q6": [64, 192, 240, 160],
        },
        "ranks": {
            "rank_d2_Q6": rank_d2,
            "rank_d3_Q6": rank_d3,
            "rank_fundamental_cycle_system": rank_fund,
        },
        "dodecahedron_fundamental_cycle": [str(v) for v in z],
        "image_cycle_support": image_support,
        "image_cycle_nonzero": bool(image_support),
        "corrected_image_cycle_support": sum(bool(row[0]) for row in corrected_image),
        "corrected_image_cycle_nonzero": corrected_image_nonzero,
        "chosen_q6_2cycle_coefficients": [str(row[0]) for row in q],
        "chosen_q6_3chain_support": sum(bool(row[0]) for row in w),
        "local_q6_2cycle_support": q_local_support,
        "local_q6_3chain_support": sum(bool(row[0]) for row in w_local),
        "a5_reynolds_q6_2cycle_support": q_a5_support,
        "a5_reynolds_q6_3chain_support": sum(bool(v) for v in w_a5_vector),
        "a5_signed_axis_group_order": len(a5),
        "a5_t146_vertex_code_stabilizer_order": 1,
        "a5_equivariant_vertex_codes": list(A5_CODES),
        "a5_equivariant_vertex_orbit_stabilizer_order": a5_code_stabilizer_order,
        "q6_three_chain_filler_support": filler_support,
        "max_denominator_C2": max(denominators, default=1),
        "max_denominator_filler": max(filler_denominators, default=1),
        "exact_residuals": {
            "C2_boundary": str(max_abs(face_error)),
            "C2_antipodal_equivariance": str(max_abs(equiv_error)),
            "dodecahedron_cycle_closure": str(max_abs(dodeca_cycle_error)),
            "antipodal_orientation": str(max_abs(orientation_error)),
            "Q6_image_cycle": str(max_abs(q_cycle_error)),
            "Q6_d2_d3": str(chain_identity_error),
            "Q6_three_chain_fill": str(max_abs(fill_error)),
            "chosen_3chain_antipodal_odd": str(max_abs(w_anti_error)),
            "chosen_2cycle_antipodal_odd": str(max_abs(q_anti_error)),
            "local_3chain_antipodal_odd": str(max_abs(w_local_anti_error)),
            "local_2cycle_antipodal_odd": str(max_abs(q_local_anti_error)),
            "local_2cycle_boundary": str(max_abs(q_local_boundary)),
            "A5_signed_action_chain_map": str(a5_chain_action_error),
            "A5_C0_equivariance": str(a5_C0_error),
            "A5_C1_equivariance": str(a5_C1_error),
            "A5_source_fundamental_cycle_invariance": str(a5_source_fundamental_error),
            "A5_C2_equivariance": str(a5_C2_equivariance_error),
            "A5_corrected_C2_equivariance": str(corrected_a5_equivariance_error),
             "A5_Reynolds_3chain_invariance": str(w_a5_invariance),
            "A5_Reynolds_2cycle_invariance": str(q_a5_invariance),
            "A5_Reynolds_3chain_antipodal_odd": str(max_abs(w_a5_anti_error)),
            "A5_Reynolds_2cycle_antipodal_odd": str(max_abs(q_a5_anti_error)),
            "A5_Reynolds_2cycle_boundary": str(max_abs(q_a5_boundary)),
            "corrected_C2_boundary": str(max_abs(corrected_boundary_error)),
            "corrected_C2_antipodal_equivariance": str(max_abs(corrected_equiv_error)),
             "corrected_fundamental_cycle_image": str(max_abs(corrected_image_error)),
            "corrected_image_boundary": str(max_abs(corrected_image_boundary)),
        },
        "checks": checks,
        "interpretation": (
            "The zero-free-variable RREF extension annihilates the source "
            "fundamental cycle, but an explicit rank-one correction by an "
            "antipodally odd Q6 2-cycle gives a second exact equivariant chain "
            "map that sends the dodecahedral fundamental cycle to a nonzero "
            "class in the Q6 2-skeleton. That class is a boundary after the "
            "Q6 3-cells are restored, so it is nonzero in truncated-skeleton "
            "homology but zero in full-cube homology."
        ),
        "scope": (
            "The corrected map is a rational equivariant chain map, but its "
            "rank-one cycle correction is a controlled algebraic choice, not "
            "a canonical geometric face filling or chain equivalence. It does "
            "not derive 1/120."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2))
