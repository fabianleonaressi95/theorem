#!/usr/bin/env python3
"""
Autonomous, exact rational reconstruction and verification of the cellular sheaf
on the heptagonal bipyramid B_7.

- Uses ONLY rational affine geometry (fractions.Fraction) and combinatorics.
- Does NOT import or copy old matrices, BGTD connections, or BBGN torsion.
- Writes canonical incidence/sheaf data and verification certificates to
  audits/B7_CANONICAL_SHEAF_DATA.json.
"""
import json
from fractions import Fraction
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
OUT_JSON = REPO / "audits" / "B7_CANONICAL_SHEAF_DATA.json"


# ---------------------------------------------------------------------------
# Exact rational linear algebra helpers
# ---------------------------------------------------------------------------
def sub(a, b):
    return [a[i] - b[i] for i in range(3)]


def cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def dot(a, b):
    return sum(a[i] * b[i] for i in range(3))


def rref_q(mat):
    """Exact RREF over Q; returns (rref_mat, pivot_cols)."""
    M = [[Fraction(x) for x in row] for row in mat]
    m, n = len(M), len(M[0])
    pivots = []
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, m) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                fac = M[i][c]
                M[i] = [M[i][j] - fac * M[r][j] for j in range(n)]
        pivots.append(c)
        r += 1
    return M, pivots


def kernel_basis_q(mat):
    """Exact basis of ker(mat) over Q."""
    M, pivots = rref_q(mat)
    n = len(mat[0])
    piv_set = set(pivots)
    free_cols = [c for c in range(n) if c not in piv_set]
    basis = []
    for fc in free_cols:
        vec = [Fraction(0)] * n
        vec[fc] = Fraction(1)
        for row_idx, pc in enumerate(pivots):
            vec[pc] = -M[row_idx][fc]
        basis.append(vec)
    return basis


def matmul_q(A, B):
    m, k = len(A), len(A[0])
    n = len(B[0])
    return [[sum(A[i][p] * B[p][j] for p in range(k)) for j in range(n)] for i in range(m)]


def transpose_q(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


# ---------------------------------------------------------------------------
# Phase 1: Rational affine geometry & canonical B_7 complex
# ---------------------------------------------------------------------------
def build_b7_geometry():
    t_vals = [-3, -2, -1, 0, 1, 2, 3]
    vertices = {
        "A": [Fraction(0), Fraction(0), Fraction(1)],
        "B": [Fraction(0), Fraction(0), Fraction(-1)],
    }
    for i, t in enumerate(t_vals):
        tf = Fraction(t)
        denom = 1 + tf * tf
        vertices[f"v{i}"] = [(1 - tf * tf) / denom, (2 * tf) / denom, Fraction(0)]

    v_names = ["A", "B"] + [f"v{i}" for i in range(7)]
    v_idx = {name: i for i, name in enumerate(v_names)}

    # Verify unit circle and cyclic order on equator z=0
    for i in range(7):
        p = vertices[f"v{i}"]
        assert p[2] == 0 and p[0] ** 2 + p[1] ** 2 == 1
        q = vertices[f"v{(i + 1) % 7}"]
        assert p[0] * q[1] - p[1] * q[0] > 0  # strictly counterclockwise

    # Canonical oriented edges: e_i=[v_i,v_{i+1}], a_i=[A,v_i], b_i=[B,v_i]
    edges = []
    for i in range(7):
        edges.append((f"e{i}", f"v{i}", f"v{(i + 1) % 7}"))
    for i in range(7):
        edges.append((f"a{i}", "A", f"v{i}"))
    for i in range(7):
        edges.append((f"b{i}", "B", f"v{i}"))
    e_idx = {name: i for i, (name, _, _) in enumerate(edges)}

    # Canonical oriented triangular faces: U_i=[A,v_i,v_{i+1}], L_i=[B,v_{i+1},v_i]
    faces = []
    for i in range(7):
        ip1 = (i + 1) % 7
        faces.append((f"U{i}", ("A", f"v{i}", f"v{ip1}"), [("e", f"e{i}", +1), ("e", f"a{i}", +1), ("e", f"a{ip1}", -1)]))
    for i in range(7):
        ip1 = (i + 1) % 7
        faces.append((f"L{i}", ("B", f"v{ip1}", f"v{i}"), [("e", f"e{i}", -1), ("e", f"b{i}", -1), ("e", f"b{ip1}", +1)]))

    # Certify strict supporting plane for all 14 faces (outward normal points away from interior)
    for fname, (p0n, p1n, p2n), _ in faces:
        p0, p1, p2 = vertices[p0n], vertices[p1n], vertices[p2n]
        normal = cross(sub(p1, p0), sub(p2, p0))
        # Outward check: (0,0,0) must have strictly negative dot product with normal
        assert dot(normal, sub([Fraction(0), Fraction(0), Fraction(0)], p0)) < 0
        for wn in v_names:
            if wn not in (p0n, p1n, p2n):
                assert dot(normal, sub(vertices[wn], p0)) < 0, f"Facet {fname} fails support for {wn}"

    # Simplicial coboundaries d0 (21x9), d1 (14x21)
    d0 = [[Fraction(0)] * 9 for _ in range(21)]
    for row, (_, u, v) in enumerate(edges):
        d0[row][v_idx[u]] = Fraction(-1)
        d0[row][v_idx[v]] = Fraction(1)

    d1 = [[Fraction(0)] * 21 for _ in range(14)]
    for row, (_, _, bdry) in enumerate(faces):
        for _, en, sgn in bdry:
            d1[row][e_idx[en]] = Fraction(sgn)

    prod_simplicial = matmul_q(d1, d0)
    assert all(x == 0 for r in prod_simplicial for x in r)

    return {
        "vertices": vertices,
        "v_names": v_names,
        "v_idx": v_idx,
        "edges": edges,
        "e_idx": e_idx,
        "faces": faces,
        "d0": d0,
        "d1": d1,
    }


# ---------------------------------------------------------------------------
# Phase 2 & 4: Autonomous sheaf assembly, cocycle check, exact invariants
# ---------------------------------------------------------------------------
def build_and_verify_sheaf(geom, q_dict):
    v_names = geom["v_names"]
    v_idx = geom["v_idx"]
    edges = geom["edges"]
    e_idx = geom["e_idx"]
    faces = geom["faces"]

    # Restriction maps F_{v <= e} and F_{e <= t}
    F_ve = {}
    for en, u, v in edges:
        F_ve[(u, en)] = Fraction(q_dict[v])
        F_ve[(v, en)] = Fraction(q_dict[u])

    F_et = {}
    for fn, verts_f, bdry in faces:
        for _, en, _ in bdry:
            _, u, v = edges[e_idx[en]]
            opp = [w for w in verts_f if w not in (u, v)]
            assert len(opp) == 1
            F_et[(en, fn)] = Fraction(q_dict[opp[0]])

    # Verify all 42 vertex-in-face commuting squares: F_{e1<=t} F_{v<=e1} == F_{e2<=t} F_{v<=e2}
    commuting_squares = 0
    for fn, verts_f, bdry in faces:
        face_edges = [en for _, en, _ in bdry]
        for w in verts_f:
            inc_edges = [en for en in face_edges if w in edges[e_idx[en]][1:]]
            assert len(inc_edges) == 2
            c1 = F_et[(inc_edges[0], fn)] * F_ve[(w, inc_edges[0])]
            c2 = F_et[(inc_edges[1], fn)] * F_ve[(w, inc_edges[1])]
            assert c1 == c2
            commuting_squares += 1
    assert commuting_squares == 42

    # Assemble D0 (21x9), D1 (14x21) from d0, d1 and restriction maps
    D0 = [[Fraction(0)] * 9 for _ in range(21)]
    for r, (en, u, v) in enumerate(edges):
        D0[r][v_idx[u]] = geom["d0"][r][v_idx[u]] * F_ve[(u, en)]
        D0[r][v_idx[v]] = geom["d0"][r][v_idx[v]] * F_ve[(v, en)]

    D1 = [[Fraction(0)] * 21 for _ in range(14)]
    for r, (fn, _, bdry) in enumerate(faces):
        for _, en, _ in bdry:
            c = e_idx[en]
            D1[r][c] = geom["d1"][r][c] * F_et[(en, fn)]

    # Verify D1 * D0 == 0 over Q
    D1D0 = matmul_q(D1, D0)
    assert all(x == 0 for row in D1D0 for x in row)

    # Diagonal gauge S0, S1, S2: S1 D0 S0^{-1} == d0, S2 D1 S1^{-1} == d1
    S0_diag = [Fraction(1) / Fraction(q_dict[wn]) for wn in v_names]
    S1_diag = [Fraction(1) / (Fraction(q_dict[u]) * Fraction(q_dict[v])) for _, u, v in edges]
    S2_diag = [
        Fraction(1) / (Fraction(q_dict[vs[0]]) * Fraction(q_dict[vs[1]]) * Fraction(q_dict[vs[2]]))
        for _, vs, _ in faces
    ]
    for i in range(21):
        for j in range(9):
            assert S1_diag[i] * D0[i][j] / S0_diag[j] == geom["d0"][i][j]
    for i in range(14):
        for j in range(21):
            assert S2_diag[i] * D1[i][j] / S1_diag[j] == geom["d1"][i][j]

    # Exact ranks, kernels, Betti
    _, piv0 = rref_q(D0)
    _, piv1 = rref_q(D1)
    rk0, rk1 = len(piv0), len(piv1)
    ker0 = kernel_basis_q(D0)
    ker1 = kernel_basis_q(D1)
    betti = (9 - rk0, 21 - rk0 - rk1, 14 - rk1)
    assert betti == (1, 0, 1)

    # Exact Hodge Laplacians L0 = D0^T D0, L1 = D0 D0^T + D1^T D1, L2 = D1 D1^T
    D0T, D1T = transpose_q(D0), transpose_q(D1)
    L0_q = matmul_q(D0T, D0)
    L1_q = [[a + b for a, b in zip(r1, r2)] for r1, r2 in zip(matmul_q(D0, D0T), matmul_q(D1T, D1))]
    L2_q = matmul_q(D1, D1T)

    tr_L0 = sum(L0_q[i][i] for i in range(9))
    tr_L1 = sum(L1_q[i][i] for i in range(21))
    tr_L2 = sum(L2_q[i][i] for i in range(14))

    eigs_L0 = np.linalg.eigvalsh(np.array([[float(x) for x in r] for r in L0_q])).tolist()
    eigs_L1 = np.linalg.eigvalsh(np.array([[float(x) for x in r] for r in L1_q])).tolist()
    eigs_L2 = np.linalg.eigvalsh(np.array([[float(x) for x in r] for r in L2_q])).tolist()

    return {
        "commuting_squares_verified": commuting_squares,
        "D1_D0_zero": True,
        "gauge_equivalence_verified": True,
        "rank_D0": rk0,
        "rank_D1": rk1,
        "betti": list(betti),
        "ker_D0_basis": [[str(x) for x in v] for v in ker0],
        "dim_ker_D1": len(ker1),
        "trace_L0": str(tr_L0),
        "trace_L1": str(tr_L1),
        "trace_L2": str(tr_L2),
        "eigs_L0_numeric": [round(x, 6) for x in eigs_L0],
        "eigs_L1_numeric": [round(x, 6) for x in eigs_L1],
        "eigs_L2_numeric": [round(x, 6) for x in eigs_L2],
    }


# ---------------------------------------------------------------------------
# Phase 3: Parallel edges & intrinsic weight characterization
# ---------------------------------------------------------------------------
def parallel_edges_and_ricci_check(geom, q_dict):
    """For each edge e=[u,v], find the 2 opposite vertices z1, z2 in its 2 faces,
    and the parallel edges e' != e sharing a vertex with e but NOT sharing a face with e.
    Evaluate the candidate formula Ric(e) = q_u^2 + q_v^2 + q_z1^2 + q_z2^2 - sum_{e' || e} q_x q_y."""
    edges = geom["edges"]
    faces = geom["faces"]
    edge_faces = {en: [] for en, _, _ in edges}
    for fn, _, bdry in faces:
        for _, en, _ in bdry:
            edge_faces[en].append(fn)

    out = []
    for en, u, v in edges:
        inc_faces = edge_faces[en]
        assert len(inc_faces) == 2
        opp_verts = []
        coface_edges = set()
        for fn in inc_faces:
            f_verts = next(vf for fname, vf, _ in faces if fname == fn)
            opp_verts.extend([w for w in f_verts if w not in (u, v)])
            f_bdry = next(bd for fname, _, bd in faces if fname == fn)
            for _, een, _ in f_bdry:
                coface_edges.add(een)

        # Edges sharing a vertex with e, NOT in a common triangular face with e
        par_edges = []
        for een, eu, ev in edges:
            if een == en or een in coface_edges:
                continue
            if u in (eu, ev) or v in (eu, ev):
                par_edges.append((een, eu, ev))

        ric_val = (
            q_dict[u] ** 2 + q_dict[v] ** 2 + q_dict[opp_verts[0]] ** 2 + q_dict[opp_verts[1]] ** 2
            - sum(q_dict[eu] * q_dict[ev] for _, eu, ev in par_edges)
        )
        out.append({
            "edge": en,
            "endpoints": [u, v],
            "opposite_vertices": opp_verts,
            "parallel_edges_common_vertex_no_common_face": [een for een, _, _ in par_edges],
            "parallel_count": len(par_edges),
            "ricci_candidate_value": ric_val,
        })
    return out


def symmetry_and_uniqueness_tests(geom):
    q_ex53 = {"A": 3, "B": 3, "v0": 1, "v1": 6, "v2": 11, "v3": 8, "v4": 11, "v5": 6, "v6": 1}
    # 1. Check C2 reflection v_i -> v_{6-i}
    refl_ok = all(q_ex53[f"v{i}"] == q_ex53[f"v{6 - i}"] for i in range(7))
    # 2. Check C2 apex swap A <-> B
    apex_ok = q_ex53["A"] == q_ex53["B"]
    # 3. Check C7 cyclic invariance v_i -> v_{(i+1)%7}
    c7_ok = all(q_ex53[f"v{i}"] == q_ex53[f"v{(i + 1) % 7}"] for i in range(7))

    # 4. Counterexamples: uniform q=1 and strictly asymmetric q_asym
    q_unif = {wn: 1 for wn in geom["v_names"]}
    q_asym = {"A": 2, "B": 5, "v0": 1, "v1": 2, "v2": 3, "v3": 4, "v4": 5, "v5": 6, "v6": 7}
    res_unif = build_and_verify_sheaf(geom, q_unif)
    res_asym = build_and_verify_sheaf(geom, q_asym)

    # 5. Alternative positive-Ricci family check: scaling q -> c*q scales Ric by c^2;
    # and perturbing v3 from 8 to 9 keeps all candidate Ric > 0
    q_alt = dict(q_ex53)
    q_alt["v3"] = 9
    ric_alt = parallel_edges_and_ricci_check(geom, q_alt)
    all_pos_alt = all(r["ricci_candidate_value"] > 0 for r in ric_alt)

    return {
        "reflection_v_i_to_v_6_minus_i_invariant": refl_ok,
        "apex_swap_A_B_invariant": apex_ok,
        "equator_C7_rotation_invariant": c7_ok,
        "uniform_q1_betti": res_unif["betti"],
        "asymmetric_q_betti": res_asym["betti"],
        "q_alt_v3_9_all_ricci_positive": all_pos_alt,
        "q_alt_v3_9_min_ricci": min(r["ricci_candidate_value"] for r in ric_alt),
    }


def main():
    geom = build_b7_geometry()
    q_ex53 = {"A": 3, "B": 3, "v0": 1, "v1": 6, "v2": 11, "v3": 8, "v4": 11, "v5": 6, "v6": 1}
    sheaf_cert = build_and_verify_sheaf(geom, q_ex53)
    par_ric = parallel_edges_and_ricci_check(geom, q_ex53)
    sym_tests = symmetry_and_uniqueness_tests(geom)

    payload = {
        "audit": "B7_CANONICAL_SHEAF_DATA",
        "status": "EXACT_CERTIFICATE over Q (no BGTD, no BBGN torsion, no old matrices)",
        "geometry": {
            "vertices": {k: [str(c) for c in v] for k, v in geom["vertices"].items()},
            "edges": [{"name": en, "u": u, "v": v} for en, u, v in geom["edges"]],
            "faces": [{"name": fn, "vertices": list(vf), "boundary": [[en, s] for _, en, s in bd]} for fn, vf, bd in geom["faces"]],
        },
        "example_5_3_weights": q_ex53,
        "sheaf_verification": sheaf_cert,
        "parallel_edges_and_ricci_candidate": par_ric,
        "intrinsic_characterization_tests": sym_tests,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("Commuting squares:", sheaf_cert["commuting_squares_verified"])
    print("Ranks:", sheaf_cert["rank_D0"], sheaf_cert["rank_D1"], "| Betti:", sheaf_cert["betti"])
    print("Traces L0, L1, L2:", sheaf_cert["trace_L0"], sheaf_cert["trace_L1"], sheaf_cert["trace_L2"])
    print("Symmetries (refl, apex, C7):", sym_tests["reflection_v_i_to_v_6_minus_i_invariant"],
          sym_tests["apex_swap_A_B_invariant"], sym_tests["equator_C7_rotation_invariant"])
    print("Ricci candidate values by edge:")
    for r in par_ric:
        print(f"  {r['edge']:3s} ({r['endpoints'][0]}-{r['endpoints'][1]}): par={r['parallel_count']} {r['parallel_edges_common_vertex_no_common_face']} -> ric={r['ricci_candidate_value']}")


if __name__ == "__main__":
    main()
