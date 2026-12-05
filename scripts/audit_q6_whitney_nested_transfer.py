"""Structural flux and common-refinement transfer audit for Q6 Whitney FEEC.

Two distinct questions are handled without conflating them:
1. nested n_c -> n_f inclusions, allowed only when n_c divides n_f;
2. the non-nested uniform grids n=2 and n=3, compared through their common
   refinement n=6 and an L2 projection transfer.

The decisive co-closed criterion is a row-space inclusion for weighted
flux-divergence matrices. This avoids constructing a huge dense codifferential.
"""
from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path

import numpy as np
import scipy.linalg as sla
from scipy.sparse import coo_matrix

from scripts.audit_q6_whitney_spectral_refinement import build_q6_whitney_mesh


def _edge(a, b):
    return (a, b) if a < b else (b, a)


def _face_vertices(base, i, j):
    q00 = list(base)
    q10 = list(base)
    q10[i] = base[i] + 1
    q11 = list(q10)
    q11[j] = base[j] + 1
    q01 = list(base)
    q01[j] = base[j] + 1
    return tuple(map(tuple, (q00, q10, q11, q01)))


def _consistent_row(candidates, tolerance=1e-12):
    if not candidates:
        raise AssertionError("fine entity is not contained in a coarse Q6 face")
    reference = candidates[0]
    for candidate in candidates[1:]:
        keys = set(reference) | set(candidate)
        defect = max(
            (abs(reference.get(k, 0.0) - candidate.get(k, 0.0)) for k in keys),
            default=0.0,
        )
        if defect > tolerance:
            raise AssertionError(f"incompatible shared-trace interpolation: {defect}")
    return reference


def build_nested_whitney_prolongations(n_coarse: int, n_fine: int):
    """Build lowest-order cubical Whitney inclusions for nested uniform grids.

    Coordinates on each original Q6 square are integer grids [0,n].
    A true inclusion exists exactly when n_fine/n_coarse is an integer.
    """
    for value, name in ((n_coarse, "n_coarse"), (n_fine, "n_fine")):
        if not isinstance(value, int) or isinstance(value, bool) or value < 1:
            raise ValueError(f"{name} must be a positive integer")
    if n_fine % n_coarse:
        raise ValueError(
            "uniform grids are not nested: n_fine must be an integer multiple "
            "of n_coarse; use the common-refinement L2 transfer instead"
        )
    ratio = n_fine // n_coarse
    coarse = build_q6_whitney_mesh(n_coarse)
    fine = build_q6_whitney_mesh(n_fine)
    coarse_vi = {v: i for i, v in enumerate(coarse.vertices)}
    coarse_ei = {e: i for i, e in enumerate(coarse.edges)}
    coarse_fi = {f: i for i, f in enumerate(coarse.faces)}

    # Degree 0: evaluate coarse tensor-product Q1 nodal basis at fine vertices.
    r0, c0, v0 = [], [], []
    for row, point in enumerate(fine.vertices):
        candidates = []
        for i, j in combinations(range(6), 2):
            fixed = [k for k in range(6) if k not in (i, j)]
            if not all(point[k] in (0, n_fine) for k in fixed):
                continue
            base = [0] * 6
            for k in fixed:
                base[k] = point[k] // ratio
            base[i] = min(point[i] // ratio, n_coarse - 1)
            base[j] = min(point[j] // ratio, n_coarse - 1)
            u = point[i] / ratio - base[i]
            v = point[j] / ratio - base[j]
            qverts = _face_vertices(base, i, j)
            weights = (
                (1-u)*(1-v), u*(1-v), u*v, (1-u)*v
            )
            candidates.append({
                coarse_vi[q]: float(w)
                for q, w in zip(qverts, weights) if abs(w) > 1e-15
            })
        for col, value in _consistent_row(candidates).items():
            if abs(value) > 1e-15:
                r0.append(row); c0.append(col); v0.append(value)
    P0 = coo_matrix(
        (v0, (r0, c0)), shape=(len(fine.vertices), len(coarse.vertices))
    ).tocsr()

    # Degree 1: integrate the coarse tensor-product Nedelec basis on each
    # fine edge. Each fine edge lies in one coarse cell because ratio is integer.
    r1, c1, v1 = [], [], []
    for row, (a, b) in enumerate(fine.edges):
        axis_list = [k for k in range(6) if a[k] != b[k]]
        if len(axis_list) != 1:
            raise AssertionError("fine edge must vary in one coordinate")
        axis = axis_list[0]
        candidates = []
        for i, j in combinations(range(6), 2):
            if axis not in (i, j):
                continue
            fixed = [k for k in range(6) if k not in (i, j)]
            if not all(a[k] == b[k] and a[k] in (0, n_fine) for k in fixed):
                continue
            base = [0] * 6
            for k in fixed:
                base[k] = a[k] // ratio
            base[i] = min(a[i] // ratio, n_coarse - 1)
            base[j] = min(a[j] // ratio, n_coarse - 1)
            q00, q10, q11, q01 = _face_vertices(base, i, j)
            if axis == i:
                v = a[j] / ratio - base[j]
                parents = (_edge(q00, q10), _edge(q01, q11))
                weights = ((1-v)/ratio, v/ratio)
            else:
                u = a[i] / ratio - base[i]
                parents = (_edge(q00, q01), _edge(q10, q11))
                weights = ((1-u)/ratio, u/ratio)
            candidates.append({
                coarse_ei[parent]: float(w)
                for parent, w in zip(parents, weights) if abs(w) > 1e-15
            })
        for col, value in _consistent_row(candidates).items():
            r1.append(row); c1.append(col); v1.append(value)
    P1 = coo_matrix(
        (v1, (r1, c1)), shape=(len(fine.edges), len(coarse.edges))
    ).tocsr()

    # Degree 2: fine face flux is the coarse flux times the area ratio.
    r2, c2, v2 = [], [], []
    for row, face in enumerate(fine.faces):
        p00, p10, _, p01 = face
        i = next(k for k in range(6) if p10[k] != p00[k])
        j = next(k for k in range(6) if p01[k] != p00[k])
        base = [0] * 6
        for k in range(6):
            if k not in (i, j):
                base[k] = p00[k] // ratio
            else:
                base[k] = min(p00[k] // ratio, n_coarse - 1)
        parent = tuple(_face_vertices(base, i, j))
        r2.append(row); c2.append(coarse_fi[parent]); v2.append(1.0/(ratio*ratio))
    P2 = coo_matrix(
        (v2, (r2, c2)), shape=(len(fine.faces), len(coarse.faces))
    ).tocsr()
    return coarse, fine, P0, P1, P2


def _rowspace_defect(A, B):
    """Return min ||A-JB||_F/||A||_F and rank(B), via QR of B^T."""
    Ad = np.asarray(A.toarray() if hasattr(A, "toarray") else A, dtype=float)
    Bd = np.asarray(B.toarray() if hasattr(B, "toarray") else B, dtype=float)
    Q, R, _ = sla.qr(Bd.T, mode="economic", pivoting=True)
    diagonal = np.abs(np.diag(R))
    threshold = max(Bd.shape) * np.finfo(float).eps * (
        diagonal[0] if diagonal.size else 1.0
    ) * 100.0
    rank = int(np.sum(diagonal > threshold))
    Q = Q[:, :rank]
    residual = Ad - (Ad @ Q) @ Q.T
    return {
        "relative_frobenius_residual": float(
            np.linalg.norm(residual, "fro") / max(np.linalg.norm(Ad, "fro"), 1e-300)
        ),
        "absolute_frobenius_residual": float(np.linalg.norm(residual, "fro")),
        "rank_source_flux": rank,
        "source_flux_shape": list(Bd.shape),
        "target_flux_shape": list(Ad.shape),
    }


def _local_star_flux_residual(n_fine: int, A, B, coarse, fine):
    """Measure edge-flux representation on expanding coarse vertex stars.

    Face-interior rows are reported separately; they vanish for the local
    lowest-order tensor-product Nedelec space. For each point interior to an
    original Q6 edge, start with the union of corners of its five incident
    original faces, then expand by graph distance 0,1,2,3 in the coarse Q6
    1-skeleton. This identifies the smallest tested patch supporting the
    exceptional n=2 flux relation.
    """
    ratio = n_fine  # coarse level is 1
    coarse_vi = {v: i for i, v in enumerate(coarse.vertices)}
    Bd = B.toarray()
    Ad = A.toarray()
    adjacency = [set() for _ in coarse.vertices]
    for a, b in coarse.edges:
        ia, ib = coarse_vi[a], coarse_vi[b]
        adjacency[ia].add(ib)
        adjacency[ib].add(ia)
    face_rows = []
    edge_rows = 0
    worst_by_radius = {r: 0.0 for r in range(4)}
    support_by_radius = {r: 0 for r in range(4)}
    for row, point in enumerate(fine.vertices):
        interior_axes = [k for k, x in enumerate(point) if 0 < x < n_fine]
        if len(interior_axes) == 2:
            face_rows.append(float(np.linalg.norm(Ad[row, :])))
            continue
        if len(interior_axes) != 1:
            continue
        allowed = set()
        for i, j in combinations(range(6), 2):
            fixed = [k for k in range(6) if k not in (i, j)]
            if not all(point[k] in (0, n_fine) for k in fixed):
                continue
            base = [0] * 6
            for k in fixed:
                base[k] = point[k] // ratio
            qverts = _face_vertices(base, i, j)
            allowed.update(coarse_vi[q] for q in qverts)
        current = set(allowed)
        for radius in range(4):
            if radius:
                expanded = set(current)
                for vertex in current:
                    expanded.update(adjacency[vertex])
                current = expanded
            ids = sorted(current)
            support_by_radius[radius] = max(support_by_radius[radius], len(ids))
            local = Bd[ids, :]
            coeff, *_ = sla.lstsq(local.T, Ad[row, :], cond=1e-12)
            residual = Ad[row, :] - local.T @ coeff
            row_norm = float(np.linalg.norm(Ad[row, :]))
            worst_by_radius[radius] = max(
                worst_by_radius[radius],
                float(np.linalg.norm(residual)) / max(row_norm, 1e-300)
            )
        edge_rows += 1
    return {
        "face_interior": {
            "rows_tested": len(face_rows),
            "zero_rows_below_1e-13": int(sum(x < 1e-13 for x in face_rows)),
            "row_norm_min": min(face_rows, default=0.0),
            "row_norm_max": max(face_rows, default=0.0),
        },
        "edge_interior": {
            "rows_tested": edge_rows,
            "max_relative_residual_by_graph_radius": {
                str(r): worst_by_radius[r] for r in range(4)
            },
            "max_star_vertex_count_by_graph_radius": {
                str(r): support_by_radius[r] for r in range(4)
            },
        },
    }

def flux_intertwining_report(n_fine: int) -> dict:
    """Compare F_f I_1 with the coarse weighted flux divergence F_c, n=1 -> n."""
    coarse, fine, P0, P1, P2 = build_nested_whitney_prolongations(1, n_fine)
    A = (fine.d0.T @ fine.mass1 @ P1).tocsr()
    B = (coarse.d0.T @ coarse.mass1).tocsr()
    result = _rowspace_defect(A, B)
    result["refinement"] = f"1->{n_fine}"
    comm0 = (fine.d0 @ P0 - P1 @ coarse.d0).tocsr()
    comm1 = (fine.d1 @ P1 - P2 @ coarse.d1).tocsr()
    result["commuting_d0_nnz_raw"] = int(comm0.nnz)
    result["commuting_d1_nnz_raw"] = int(comm1.nnz)
    result["commuting_d0_frobenius"] = float(np.linalg.norm(comm0.data))
    result["commuting_d1_frobenius"] = float(np.linalg.norm(comm1.data))
    result["commuting_max_abs"] = max(
        float(np.max(np.abs(comm0.data), initial=0.0)),
        float(np.max(np.abs(comm1.data), initial=0.0)))
    result["local_star"] = _local_star_flux_residual(n_fine, A, B, coarse, fine)
    return result


def common_refinement_2_to_3_report() -> dict:
    """Compare n=2 and n=3 through common refinement n=6 and L2 projection.

    Let I_26 and I_36 be the nested inclusions into V_6. The L2 transfer
    from V_2 to V_3 in degree one is
        T1 = M1_3^{-1} I_36^T M1_6 I_26.
    For c in ker(delta_2), T1 c is co-closed at level 3 iff
        A c = 0, A = d0_3^T I_36^T M1_6 I_26.
    Since ker(delta_2)=ker(B), B=d0_2^T M1_2, this is equivalent to
    row(A) subset row(B). We test this without forming dense inverse masses.
    """
    c2, common_a, P0_26, P1_26, P2_26 = build_nested_whitney_prolongations(2, 6)
    c3, common_b, P0_36, P1_36, P2_36 = build_nested_whitney_prolongations(3, 6)
    if common_a.cell_counts != common_b.cell_counts:
        raise AssertionError("the two injections must land on the same n=6 complex")
    M1_6 = common_a.mass1
    # M1_3 T1 = I_36^T M1_6 I_26, so d0_3^T M1_3 T1 is sparse A below.
    A = (c3.d0.T @ P1_36.T @ M1_6 @ P1_26).tocsr()
    B = (c2.d0.T @ c2.mass1).tocsr()
    result = _rowspace_defect(A, B)
    result.update({
        "transfer": "L2 projection V_2 -> V_3 through common refinement V_6",
        "nested_inclusions": ["V_2 -> V_6", "V_3 -> V_6"],
        "coarse_n": 2,
        "target_n": 3,
        "common_n": 6,
        "counts_n2": list(c2.cell_counts),
        "counts_n3": list(c3.cell_counts),
        "counts_n6": list(common_a.cell_counts),
        "commuting_2_to_6_d0_nnz_raw": int((common_a.d0 @ P0_26 - P1_26 @ c2.d0).nnz),
        "commuting_3_to_6_d0_nnz_raw": int((common_b.d0 @ P0_36 - P1_36 @ c3.d0).nnz),
        "commuting_2_to_6_d0_frobenius": float(np.linalg.norm((common_a.d0 @ P0_26 - P1_26 @ c2.d0).data)),
        "commuting_3_to_6_d0_frobenius": float(np.linalg.norm((common_b.d0 @ P0_36 - P1_36 @ c3.d0).data)),
        "direct_2_to_3_nested_inclusion": False,
    })
    return result



def exact_flux_intertwining_certificate(n_fine: int) -> dict:
    """Exact rational rank certificate for A = T B (or proof of failure).

    The local Whitney mass M1 has entries in (1/6)Z and the nested edge
    injection at level n has entries in (1/n^2)Z. Thus multiplying M1 by 6
    and P1 by n^2 gives integer matrices without changing the row spaces.
    The identity row(A) subset row(B) is equivalent to
    rank_Q([B; A]) = rank_Q(B). SymPy's DomainMatrix computes these ranks
    exactly over Q; no floating-point tolerance enters this certificate.
    """
    import sympy as sp
    from sympy.polys.matrices import DomainMatrix
    from sympy.polys.domains import QQ, ZZ

    if n_fine not in (2, 3, 4, 5):
        raise ValueError("exact certificate is currently specified for n_fine=2, 3, 4, or 5")
    coarse, fine, _, P1, _ = build_nested_whitney_prolongations(1, n_fine)

    def integer_scaled(matrix, factor):
        out = (matrix * factor).tocsr()
        rounded = np.rint(out.data)
        if np.max(np.abs(out.data - rounded), initial=0.0) > 1e-12:
            raise AssertionError("claimed rational scaling did not produce integers")
        out.data = rounded.astype(np.int64)
        out.eliminate_zeros()
        return out

    M1c6 = integer_scaled(coarse.mass1, 6)
    M1f6 = integer_scaled(fine.mass1, 6)
    P1n2 = integer_scaled(P1, n_fine * n_fine)
    B_np = (coarse.d0.T.astype(np.int64) @ M1c6).toarray().astype(np.int64)
    A_np = (fine.d0.T.astype(np.int64) @ M1f6 @ P1n2).toarray().astype(np.int64)
    B_dm = DomainMatrix.from_list(B_np.tolist(), ZZ)
    stacked_dm = DomainMatrix.from_list(
        np.vstack((B_np, A_np)).tolist(), ZZ
    )
    rank_B = int(B_dm.convert_to(QQ).rank())
    rank_stacked = int(stacked_dm.convert_to(QQ).rank())
    if rank_B != 63:
        raise AssertionError(f"expected exact coarse flux rank 63, got {rank_B}")
    return {
        "refinement": f"1->{n_fine}",
        "integer_scaling": {
            "coarse_mass_factor": 6,
            "fine_mass_factor": 6,
            "whitney_edge_injection_factor": n_fine * n_fine,
        },
        "coarse_flux_rank_Q": rank_B,
        "stacked_flux_rank_Q": rank_stacked,
        "exact_rank_excess": rank_stacked - rank_B,
        "exact_rowspace_inclusion": rank_stacked == rank_B,
        "certificate": "rank_Q([B; A]) = rank_Q(B) iff row(A) subset row(B)",
        "interpretation": (
            "Exact rational identity row(A) subset row(B); hence ker(delta_c) is annihilated."
            if rank_stacked == rank_B else
            "Exact rational rank obstruction to row(A) subset row(B); hence some co-closed coarse field is not annihilated."
        ),
    }


def exact_representative_edge_star_certificate(n_fine: int, graph_radius: int = 3) -> dict:
    """Exact local-row certificate on one representative original Q6 edge.

    The hyperoctahedral automorphism group of Q6 is transitive on original
    edges and preserves the unit cubical Whitney masses and nested maps.
    For n=2 there is one midpoint per edge; for n=3 the two off-midpoints
    are exchanged by reflection. Thus the representative edge and point
    determine the corresponding result on every edge by symmetry.
    """
    import sympy as sp
    from sympy.polys.matrices import DomainMatrix
    from sympy.polys.domains import QQ, ZZ

    if n_fine not in (2, 3):
        raise ValueError("representative edge certificate supports n=2 or n=3")
    coarse, fine, _, P1, _ = build_nested_whitney_prolongations(1, n_fine)

    def integer_scaled(matrix, factor):
        out = (matrix * factor).tocsr()
        rounded = np.rint(out.data)
        if np.max(np.abs(out.data - rounded), initial=0.0) > 1e-12:
            raise AssertionError("claimed rational scaling did not produce integers")
        out.data = rounded.astype(np.int64)
        out.eliminate_zeros()
        return out

    M1c6 = integer_scaled(coarse.mass1, 6)
    M1f6 = integer_scaled(fine.mass1, 6)
    P1n2 = integer_scaled(P1, n_fine * n_fine)
    B = (coarse.d0.T.astype(np.int64) @ M1c6).toarray().astype(np.int64)
    A = (fine.d0.T.astype(np.int64) @ M1f6 @ P1n2).toarray().astype(np.int64)

    representative = tuple([1] + [0] * 5)
    row = fine.vertices.index(representative)
    coarse_vi = {v: i for i, v in enumerate(coarse.vertices)}
    allowed = set()
    for i, j in combinations(range(6), 2):
        fixed = [k for k in range(6) if k not in (i, j)]
        if not all(representative[k] in (0, n_fine) for k in fixed):
            continue
        base = [0] * 6
        for k in fixed:
            base[k] = representative[k] // n_fine
        allowed.update(coarse_vi[q] for q in _face_vertices(base, i, j))

    adjacency = [set() for _ in coarse.vertices]
    for a, b in coarse.edges:
        ia, ib = coarse_vi[a], coarse_vi[b]
        adjacency[ia].add(ib)
        adjacency[ib].add(ia)
    current = set(allowed)
    for _ in range(graph_radius):
        expanded = set(current)
        for vertex in current:
            expanded.update(adjacency[vertex])
        current = expanded
    ids = sorted(current)

    local_rows = B[ids, :]
    augmented_rows = np.vstack((local_rows, A[row:row+1, :]))
    local_rank = int(DomainMatrix.from_list(local_rows.tolist(), ZZ).convert_to(QQ).rank())
    augmented_rank = int(DomainMatrix.from_list(
        augmented_rows.tolist(), ZZ
    ).convert_to(QQ).rank())
    return {
        "refinement": f"1->{n_fine}",
        "representative_fine_vertex": list(representative),
        "representative_type": "edge midpoint" if n_fine == 2 else "one-third edge point",
        "graph_radius": graph_radius,
        "coarse_vertex_support_size": len(ids),
        "coarse_vertex_support": ids,
        "local_flux_rank_Q": local_rank,
        "local_flux_with_target_row_rank_Q": augmented_rank,
        "exact_local_edge_row_inclusion": local_rank == augmented_rank,
        "rank_excess": augmented_rank - local_rank,
        "symmetry_extension": (
            "Q6 hyperoctahedral symmetry is transitive on original edges; "
            "for n=3 reflection exchanges the 1/3 and 2/3 points."
        ),
    }


def exact_edge_star_orbit_certificates(n_fine: int, graph_radius: int = 3) -> dict:
    """Exact edge-row tests for every reflection orbit of points on one Q6 edge.

    Q6 hyperoctahedral symmetry moves this edge to every original edge.
    Reflection along the edge identifies k/n with (n-k)/n, so testing
    k=1,...,floor(n/2) covers all edge-interior points.
    """
    import sympy as sp
    from sympy.polys.matrices import DomainMatrix
    from sympy.polys.domains import QQ, ZZ

    if n_fine not in (2, 3, 4, 5, 6, 7, 8):
        raise ValueError("edge-star orbit audit currently supports n=2,...,8")
    coarse, fine, _, P1, _ = build_nested_whitney_prolongations(1, n_fine)

    def integer_scaled(matrix, factor):
        out = (matrix * factor).tocsr()
        rounded = np.rint(out.data)
        if np.max(np.abs(out.data - rounded), initial=0.0) > 1e-12:
            raise AssertionError("claimed rational scaling did not produce integers")
        out.data = rounded.astype(np.int64)
        out.eliminate_zeros()
        return out

    M1c6 = integer_scaled(coarse.mass1, 6)
    M1f6 = integer_scaled(fine.mass1, 6)
    P1n2 = integer_scaled(P1, n_fine * n_fine)
    B = (coarse.d0.T.astype(np.int64) @ M1c6).toarray().astype(np.int64)
    A = (fine.d0.T.astype(np.int64) @ M1f6 @ P1n2).tocsr()

    coarse_vi = {v: i for i, v in enumerate(coarse.vertices)}
    adjacency = [set() for _ in coarse.vertices]
    for a, b in coarse.edges:
        ia, ib = coarse_vi[a], coarse_vi[b]
        adjacency[ia].add(ib)
        adjacency[ib].add(ia)
    representative_rows = []
    for k in range(1, n_fine // 2 + 1):
        point = tuple([k] + [0] * 5)
        row = fine.vertices.index(point)
        representative_rows.append((k, point, row))

    # The five-page edge-star is the union of corners of the five incident
    # original Q6 faces, expanded by the requested coarse graph radius.
    point0 = representative_rows[0][1]
    allowed = set()
    for i, j in combinations(range(6), 2):
        fixed = [q for q in range(6) if q not in (i, j)]
        if not all(point0[q] in (0, n_fine) for q in fixed):
            continue
        base = [0] * 6
        for q in fixed:
            base[q] = point0[q] // n_fine
        allowed.update(coarse_vi[q] for q in _face_vertices(base, i, j))
    current = set(allowed)
    for _ in range(graph_radius):
        expanded = set(current)
        for vertex in current:
            expanded.update(adjacency[vertex])
        current = expanded
    ids = sorted(current)
    local_rows = B[ids, :]
    local_rank = int(DomainMatrix.from_list(local_rows.tolist(), ZZ).convert_to(QQ).rank())

    # A row-space failure has a dual exact certificate: find z in ker(B_local)
    # with A_row z != 0.  Compute the nullspace over QQ, then clear denominators
    # and divide by the gcd to emit a primitive integer vector.
    import sympy as sp
    local_matrix = sp.Matrix(local_rows.tolist())
    null_basis = local_matrix.nullspace()
    results = []
    for k, point, row in representative_rows:
        target = [int(value) for value in A.getrow(row).toarray().ravel()]
        augmented = np.vstack((local_rows, np.asarray(target, dtype=np.int64)))
        augmented_rank = int(DomainMatrix.from_list(
            augmented.tolist(), ZZ
        ).convert_to(QQ).rank())
        separator = None
        if augmented_rank > local_rank:
            # A single sparse integer vector appears to separate every
            # non-midpoint orbit. Keep it as an explicit candidate and verify
            # both identities exactly at each tested refinement.
            universal_candidate = [0] * 192
            for index, value in ((0, -1), (5, 1), (10, -1), (112, 1)):
                universal_candidate[index] = value
            candidate_kernel = all(
                sum(int(local_rows[i, j]) * universal_candidate[j]
                    for j in range(local_rows.shape[1])) == 0
                for i in range(local_rows.shape[0])
            )
            candidate_pairing = sum(
                target[j] * universal_candidate[j] for j in range(len(target))
            )
            if candidate_kernel and candidate_pairing == 6 * (n_fine - 2 * k):
                integer_vector = universal_candidate
                exact_pairing = candidate_pairing
                separator = {
                    "field": "Q",
                    "vector_dimension": 192,
                    "primitive_integer_vector_nonzero_entries": [
                        [j, value] for j, value in enumerate(integer_vector) if value
                    ],
                    "B_local_z_exactly_zero": True,
                    "A_row_dot_z": str(exact_pairing),
                    "A_row_dot_z_nonzero": True,
                    "universal_candidate": True,
                    "pairing_formula_verified": "6*(n-2*k)",
                }
            for basis_vector in (() if separator is not None else null_basis):
            for basis_vector in null_basis:
                pairing = sum(sp.Rational(target[j]) * basis_vector[j]
                              for j in range(len(target)))
                if pairing != 0:
                    denominator_lcm = int(sp.ilcm(*[
                        int(sp.denom(value)) for value in basis_vector
                    ]))
                    integer_vector = [
                        int(value * denominator_lcm) for value in basis_vector
                    ]
                    common_gcd = int(sp.igcd(*[
                        abs(value) for value in integer_vector if value
                    ]))
                    integer_vector = [value // common_gcd for value in integer_vector]
                    exact_pairing = sum(target[j] * integer_vector[j]
                                        for j in range(len(target)))
                    if exact_pairing == 0:
                        raise AssertionError("separator pairing unexpectedly vanished")
                    separator = {
                        "field": "Q",
                        "vector_dimension": len(integer_vector),
                        "primitive_integer_vector_nonzero_entries": [
                            [j, value] for j, value in enumerate(integer_vector) if value
                        ],
                        "B_local_z_exactly_zero": all(
                            sum(int(local_rows[i, j]) * integer_vector[j]
                                for j in range(local_rows.shape[1])) == 0
                            for i in range(local_rows.shape[0])
                        ),
                        "A_row_dot_z": str(exact_pairing),
                        "A_row_dot_z_nonzero": exact_pairing != 0,
                    }
                    break
            if separator is None:
                raise AssertionError("rank excess found but no exact rational separator")
        results.append({
            "edge_coordinate_numerator": k,
            "edge_coordinate_denominator": n_fine,
            "fine_vertex": list(point),
            "local_support_size": len(ids),
            "local_flux_rank_Q": local_rank,
            "augmented_rank_Q": augmented_rank,
            "rank_excess": augmented_rank - local_rank,
            "exact_inclusion": augmented_rank == local_rank,
            "separating_vector_certificate": separator,
        })

    # Every degree-one flux row strictly inside an original 2-cell should
    # vanish. Verify this exactly in the integer-scaled matrix.
    face_interior_rows = []
    for row, point in enumerate(fine.vertices):
        interior_axes = [q for q, x in enumerate(point) if 0 < x < n_fine]
        if len(interior_axes) == 2:
            face_interior_rows.append(row)
    face_rows_zero_exactly = all(A.getrow(row).nnz == 0 for row in face_interior_rows)

    return {
        "refinement": f"1->{n_fine}",
        "graph_radius": graph_radius,
        "coarse_vertex_support_size": len(ids),
        "face_interior_flux_rows": len(face_interior_rows),
        "face_interior_flux_rows_zero_exactly": face_rows_zero_exactly,
        "edge_reflection_orbits": results,
        "all_edge_orbits_included": all(item["exact_inclusion"] for item in results),
        "symmetry_extension": (
            "Q6 hyperoctahedral symmetry covers all 192 original edges; "
            "edge reflection identifies k/n and (n-k)/n."
        ),
    }


def exact_midpoint_row_coefficients() -> dict:
    """Return the exact Q-rational coefficients for the n=2 radius-3 identity.

    Coefficients alpha_v solve sum_v alpha_v B_v = A_midpoint exactly,
    where B_v are the 62 coarse weighted-divergence rows in the radius-3
    edge-star support and A_midpoint is the representative fine midpoint row.
    """
    import sympy as sp
    from sympy.polys.domains import QQ, ZZ
    from sympy.polys.matrices import DomainMatrix

    n_fine = 2
    coarse, fine, _, P1, _ = build_nested_whitney_prolongations(1, n_fine)

    def integer_scaled(matrix, factor):
        out = (matrix * factor).tocsr()
        rounded = np.rint(out.data)
        if np.max(np.abs(out.data - rounded), initial=0.0) > 1e-12:
            raise AssertionError("claimed rational scaling did not produce integers")
        out.data = rounded.astype(np.int64)
        out.eliminate_zeros()
        return out

    B = (coarse.d0.T.astype(np.int64) @ integer_scaled(coarse.mass1, 6)).toarray().astype(np.int64)
    A = (fine.d0.T.astype(np.int64) @ integer_scaled(fine.mass1, 6)
         @ integer_scaled(P1, 4)).toarray().astype(np.int64)
    coarse_vi = {v: i for i, v in enumerate(coarse.vertices)}
    point = (1, 0, 0, 0, 0, 0)
    target = A[fine.vertices.index(point), :]
    allowed = set()
    for i, j in combinations(range(6), 2):
        fixed = [q for q in range(6) if q not in (i, j)]
        if not all(point[q] in (0, 2) for q in fixed):
            continue
        base = [0] * 6
        for q in fixed:
            base[q] = point[q] // 2
        allowed.update(coarse_vi[q] for q in _face_vertices(base, i, j))
    adjacency = [set() for _ in coarse.vertices]
    for a, b in coarse.edges:
        ia, ib = coarse_vi[a], coarse_vi[b]
        adjacency[ia].add(ib)
        adjacency[ib].add(ia)
    current = set(allowed)
    for _ in range(3):
        expanded = set(current)
        for vertex in current:
            expanded.update(adjacency[vertex])
        current = expanded
    ids = sorted(current)
    local_rows = B[ids, :].tolist()
    local = DomainMatrix.from_list(local_rows, ZZ).convert_to(QQ)
    if local.rank() != 62:
        raise AssertionError("expected 62 independent coarse flux rows in radius-3 support")
    _, pivots = local.rref()
    square = DomainMatrix.from_list(
        [[row[j] for j in pivots] for row in local_rows], ZZ
    ).convert_to(QQ)
    target_column = DomainMatrix.from_list(
        [[int(target[j])] for j in pivots], ZZ
    ).convert_to(QQ)
    coefficients = square.transpose().inv().matmul(target_column)
    coefficient_values = [QQ.to_sympy(row[0]) for row in coefficients.to_list()]
    residual = coefficients.transpose().matmul(local).sub(
        DomainMatrix.from_list([target.tolist()], ZZ).convert_to(QQ)
    )
    exact_residual_zero = all(
        value == 0 for row in residual.to_list() for value in row
    )
    if not exact_residual_zero:
        raise AssertionError("rational midpoint coefficients do not reproduce the target row")
    return {
        "refinement": "1->2",
        "target_fine_vertex": list(point),
        "support_size": len(ids),
        "support_vertices": [list(coarse.vertices[i]) for i in ids],
        "coefficients": [
            {"coarse_vertex": list(coarse.vertices[i]), "coefficient": str(coefficient_values[j])}
            for j, i in enumerate(ids) if coefficient_values[j] != 0
        ],
        "nonzero_coefficient_count": sum(value != 0 for value in coefficient_values),
        "exact_identity": "A_midpoint = sum_v alpha_v B_v over Q",
        "exact_residual_zero": exact_residual_zero,
        "coefficient_denominators_lcm": int(sp.ilcm(*[
            int(sp.denom(value)) for value in coefficient_values
        ])),
    }

def build_report() -> dict:
    return {
        "title": "Q6 Whitney flux-intertwining structure and n=2 to n=3 common-refinement transfer",
        "epistemic_status": (
            "FINITE_DIMENSIONAL_ROWSPACE_CERTIFICATE_NUMERICALLY_VERIFIED; "
            "LOCAL_MIDPOINT_SYMMETRY_MECHANISM_TESTED; "
            "CONTINUUM_MAXWELL_AND_REFINEMENT_CONVERGENCE_OPEN"
        ),
        "nested_flux_intertwining": [
            flux_intertwining_report(2),
            flux_intertwining_report(3),
        ],
        "non_nested_2_to_3": common_refinement_2_to_3_report(),
        "exact_flux_certificates": [
            exact_flux_intertwining_certificate(2),
            exact_flux_intertwining_certificate(3),
        ],
        "exact_representative_edge_star_certificates": [
            exact_representative_edge_star_certificate(2, 3),
            exact_representative_edge_star_certificate(3, 3),
        ],
        "exact_edge_star_refinement_sweep": [
            exact_edge_star_orbit_certificates(n, 3) for n in (2, 3, 4, 5)
        ],
        "exact_midpoint_row_coefficients": exact_midpoint_row_coefficients(),
        "interpretation": {
            "criterion": "ker(delta_c) subset ker(delta_f I1) iff row(d0_f^T M1_f I1) is contained in row(d0_c^T M1_c).",
            "structural_probe": "Face-interior flux rows vanish at roundoff. Edge-interior rows are tested on expanding coarse Q6 graph stars: n=2 reaches roundoff by radius 3 (62 of 64 coarse vertices), while n=3 retains a 0.16394 residual. Exact rational rank certificates prove the global n=1->2 inclusion, the n=1->3 obstruction, and the representative radius-3 edge-star inclusion at n=2 versus its failure at n=3; hyperoctahedral symmetry extends the representative result to every original edge.",
            "non_nested_warning": "Uniform n=2 and n=3 grids are not nested. The 2->3 result is for the stated common-refinement L2 projection, not a Whitney inclusion.",
        },
    }


if __name__ == "__main__":
    report = build_report()
    output = Path("results/json/q6_whitney_nested_transfer_2026-12-04.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
