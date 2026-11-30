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


def dodecahedral_signed_actions(faces, edges, cycles, permutation, signs):
    """Induced signed A5 action on the polar-dual dodecahedral cells."""
    face_index = {tuple(face): i for i, face in enumerate(faces)}
    vertex_target = []
    for face in faces:
        image_face = tuple(sorted(permutation[v] for v in face))
        vertex_target.append(face_index[image_face])
    edge_index = {tuple(edge): i for i, edge in enumerate(edges)}
    edge_target, edge_orientation = [], []
    for u, v in edges:
        a, b = vertex_target[u], vertex_target[v]
        edge_target.append(edge_index[tuple(sorted((a, b)))])
        edge_orientation.append(Fraction(1 if a < b else -1))
    face_target, face_orientation = [], []
    for source_face, cycle in enumerate(cycles):
        target_face = permutation[source_face]
        target_cycle = cycles[target_face]
        mapped = [vertex_target[v] for v in cycle]
        same = any(mapped == target_cycle[k:] + target_cycle[:k]
                   for k in range(5))
        reverse = list(reversed(mapped))
        opposite = any(reverse == target_cycle[k:] + target_cycle[:k]
                       for k in range(5))
        if same == opposite:
            raise AssertionError("A5 action did not preserve a pentagonal face cycle")
        face_target.append(target_face)
        face_orientation.append(Fraction(1 if same else -1))
    return (vertex_target, [Fraction(1)] * len(vertex_target),
            edge_target, edge_orientation, face_target, face_orientation)


def run_audit():
    x, faces, dual, edges, anti_face, anti_vertex = dual_data(PSI_SG)
    B0 = barycentre_lift(faces)
    D1, C1f, _, _, _, _, S1 = dodecahedron_edge_chain_lift(
        faces, edges, B0, anti_face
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
    # (order 60). The action includes coordinate flips and orientation signs.
    a5 = sorted(icosahedral_signed_axis_group())
    if len(a5) != 60:
        raise AssertionError("the exact icosahedral signed-axis group must have order 60")
    w_local_vector = [row[0] for row in w_local]
    w_a5_vector = [Fraction(0) for _ in cube3_cells]
    a5_actions_3 = []
    a5_actions_2 = []
    a5_chain_action_error = Fraction(0)
    a5_lower_map_error = Fraction(0)
    a5_source_cycle_error = Fraction(0)
    a5_C2 = [[Fraction(0) for _ in range(len(D2[0]))]
             for _ in range(len(squares))]
    square_cells = [(base, (i, j)) for base, i, j in squares]
    edge_cells = [(u, (next(b for b in range(6) if (u ^ v) == (1 << b)),))
                  for u, v in qedges]
    for permutation, signs in a5:
        target3, orient3 = signed_cell_action(cube3_cells, permutation, signs)
        target2, orient2 = signed_cell_action(square_cells, permutation, signs)
        a5_actions_3.append((target3, orient3))
        a5_actions_2.append((target2, orient2))
        q0_target = [signed_vertex_image(v, permutation, signs)
                     for v in range(64)]
        code_to_icosa_vertex = {code: i for i, code in enumerate(Q6_CODES)}
        vertex_perm = [code_to_icosa_vertex[q0_target[code]]
                       for code in Q6_CODES]
        (d0_target, d0_sign, d1_target, d1_sign,
         d2_target, d2_sign) = dodecahedral_signed_actions(
            faces, edges, cycles, vertex_perm, signs
        )
        q1_target, q1_sign = signed_cell_action(edge_cells, permutation, signs)
        # Verify the A5 action preserves the T146 vertex-code assignment.
        for j, face in enumerate(faces):
            image_codes = sorted(q0_target[Q6_CODES[v]] for v in face)
            target_codes = sorted(Q6_CODES[v] for v in faces[d0_target[j]])
            if image_codes != target_codes:
                raise AssertionError("A5 does not intertwine the T146 vertex lift")
        # Verify the averaged shortest-path edge lift is A5-equivariant.
        for j in range(len(edges)):
            image_column = [Fraction(0) for _ in qedges]
            for i in range(len(qedges)):
                if C1[i][j]:
                    image_column[q1_target[i]] += q1_sign[i] * C1[i][j]
            target_column = [C1[i][d1_target[j]] * d1_sign[j]
                             for i in range(len(qedges))]
            if image_column != target_column:
                a5_lower_map_error = Fraction(1)
        # The proper A5 action preserves the oriented dodecahedral fundamental cycle.
        z_image = apply_signed_permutation(z, d2_target, d2_sign)
        for i in range(len(z)):
            if z_image[i] != z[i]:
                a5_source_cycle_error = Fraction(1)
        # Reynolds-average C2: P_Q2 C2 P_D2^{-1}.
        for j in range(len(D2[0])):
            jt, sj = d2_target[j], d2_sign[j]
            for i in range(len(squares)):
                it, si = target2[i], orient2[i]
                a5_C2[it][jt] += si * C2[i][j] * sj / 60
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
    # Build the matching A5 action on the polar-dual dodecahedron and
    # Reynolds-average the entire face map, not only its image cycle.
    D1q = [[F(D1[i, j]) for j in range(D1.shape[1])]
           for i in range(D1.shape[0])]
    B0q = [[F(B0[i, j]) for j in range(B0.shape[1])]
           for i in range(B0.shape[0])]
    # The averaged face map is now A5-equivariant by construction.
    C2 = a5_C2
    face_residual_a5 = matmul(B2, C2)
    face_error_a5 = [[face_residual_a5[i][j] - rhs[i][j]
                      for j in range(len(rhs[0]))]
                     for i in range(len(rhs))]
    antipodal_left_a5 = matmul(S2, C2)
    antipodal_right_a5 = matmul(C2, Sd2)
    antipodal_error_a5 = [[antipodal_left_a5[i][j] - antipodal_right_a5[i][j]
                           for j in range(len(D2[0]))]
                          for i in range(len(squares))]
    a5_C2_invariance = Fraction(0)
    for (target2, orient2), (d2_target, d2_sign) in zip(
        a5_actions_2, [
            dodecahedral_signed_actions(faces, edges, cycles,
                                           [ {code_to_icosa_vertex[signed_vertex_image(code, p, s)]}
                                             for code in Q6_CODES ], s)[4:]
            for p, s in a5
        ]
    ):
        for j in range(len(D2[0])):
            for i in range(len(squares)):
                residual = (orient2[i] * C2[i][j]
                            - d2_sign[j] * C2[target2[i]][d2_target[j]])
                if abs(residual) > a5_C2_invariance:
                    a5_C2_invariance = abs(residual)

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

    # Use the A5-Reynolds-projected local cycle for the chain-map correction.
    q = [[v] for v in q_a5_vector]
    q_anti_error = q_a5_anti_error
    w = [[v] for v in w_a5_vector]
    w_anti_error = w_a5_anti_error
    w_anti_error = matmul(S3, w)
    w_anti_error = [[w_anti_error[i][0] + w[i][0]] for i in range(len(w))]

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
    corrected_a5_equivariance = Fraction(0)
    for (target2, orient2), (d2_target, d2_sign) in zip(
        a5_actions_2, [
            dodecahedral_signed_actions(faces, edges, cycles, p, s)[4:]
            for p, s in a5
        ]
    ):
        for j in range(len(D2[0])):
            for i in range(len(squares)):
                residual = (orient2[i] * C2_nonzero[i][j]
                            - d2_sign[j] * C2_nonzero[target2[i]][d2_target[j]])
                if abs(residual) > corrected_a5_equivariance:
                    corrected_a5_equivariance = abs(residual)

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
        "a5_vertex_edge_lift_exact": a5_lower_map_error == 0,
        "a5_fundamental_cycle_invariant": a5_source_cycle_error == 0,
        "a5_reynolds_face_map_boundary_exact": max_abs(face_error_a5) == 0,
        "a5_reynolds_face_map_antipodal_equivariant": max_abs(antipodal_error_a5) == 0,
        "a5_reynolds_face_map_equivariant": a5_C2_invariance == 0,
        "a5_reynolds_cycle_is_invariant": q_a5_invariance == 0,
        "a5_reynolds_3chain_is_invariant": w_a5_invariance == 0,
        "a5_reynolds_cycle_is_antipodally_odd": max_abs(q_a5_anti_error) == 0,
        "a5_reynolds_3chain_is_antipodally_odd": max_abs(w_a5_anti_error) == 0,
        "a5_reynolds_cycle_is_closed": max_abs(q_a5_boundary) == 0,
        "a5_reynolds_cycle_is_nonzero": q_a5_nonzero,
        "corrected_chain_map_boundary_exact": max_abs(corrected_boundary_error) == 0,
        "corrected_chain_map_antipodal_equivariance": max_abs(corrected_equiv_error) == 0,
        "corrected_chain_map_a5_equivariance": corrected_a5_equivariance == 0,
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
            "A5_lower_map_intertwining": str(a5_lower_map_error),
            "A5_fundamental_cycle_invariance": str(a5_source_cycle_error),
            "A5_C2_boundary": str(max_abs(face_error_a5)),
            "A5_C2_antipodal_equivariance": str(max_abs(antipodal_error_a5)),
            "A5_C2_equivariance": str(a5_C2_invariance),
            "A5_Reynolds_3chain_invariance": str(w_a5_invariance),
            "A5_Reynolds_2cycle_invariance": str(q_a5_invariance),
            "A5_Reynolds_3chain_antipodal_odd": str(max_abs(w_a5_anti_error)),
            "A5_Reynolds_2cycle_antipodal_odd": str(max_abs(q_a5_anti_error)),
            "A5_Reynolds_2cycle_boundary": str(max_abs(q_a5_boundary)),
            "corrected_C2_boundary": str(max_abs(corrected_boundary_error)),
            "corrected_C2_antipodal_equivariance": str(max_abs(corrected_equiv_error)),
            "corrected_C2_A5_equivariance": str(corrected_a5_equivariance),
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
