"""Exact-rational audit of the Q6 Whitney kernel exception in the 2D model.

The 6-cube Whitney refinement study found that the exactness statement

    ker(delta_c) subset ker(R),   R = delta_f I_1 - I_0 delta_c

holds for (n_c, n_f) = (1, 2) and fails for (1,3), (1,4), (2,4), (2,6),
(3,6) and every other tested pair.  This script isolates the combinatorial
mechanism in a minimal 2D cubical model: the unit square subdivided into an
n x n grid, with the same Whitney spaces, the same Nedelec/Q1 mass matrices
and the same prolongation weights as the 6-cube builder
(``build_nested_whitney_prolongations`` in
``scripts/audit_q6_whitney_nested_transfer.py``).

Reduction used throughout (each step certified exactly below):

    ker(delta_c) = im(delta_{1,c})      because H^1 = 0 on a contractible grid
    row(A) subset row(B)  <=>  H := A . delta_{1,c} = 0
    H = d0f^T M1f P1 M1c^{-1} d1c^T M2c          (weighted)
    H_u = d0f^T P1 d1c^T M2c                     (unweighted coboundary form)
    H_w = 0  <=>  PG := d1c M1c^{-1} P1^T M1f d0f = 0
              <=>  P1^{+M} d0f subset ker(d1c),  P1^{+M} = M1c^{-1} P1^T M1f

All matrices are built and reduced with exact rational arithmetic
(sympy DomainMatrix over QQ).  Certificates produced per case:

* exact ranks of d0, d1 and of the codifferentials, and the identity
  delta_0 delta_1 = 0 with dim im(delta_1) = dim ker(delta_0);
* H_w and H_u evaluated exactly: zero only for (1,2);
* the projected-gradient form PG and the exact identity PG = nc^2 H_w^T;
* the Nedelec eigen-relation M1l s = (1/6) s for the face circulation s,
  and the resulting coexact column c_f = M1c^{-1} d1c^T M2c e_f;
* the support of every c_f column: confined to the boundary of its own
  face iff nc = 1 (no shared-edge mass coupling);
* the edge face-degree distribution of each coarse complex: the refined
  conjecture is that H = 0 requires r = 2 AND an edge-regular complex
  (every edge incident to the same number of faces).  In 2D only nc = 1
  is edge-regular; the Q6 n = 1 skeleton is edge-regular with degree 5
  while n >= 2 splits into degrees {2, 5};
* for (1,2): edge-by-edge midpoint cancellation -- every fine edge in the
  interior of the coarse cell gets exactly zero prolongated value, the
  boundary frame carries a closed circulation, hence zero divergence;
* for failing cases: exact rational witnesses of H != 0 plus the stratum
  decomposition of nonzero rows by number of interior coordinates and by
  transverse offset inside the coarse cell (isolates the midpoint stratum);
* the skeleton (trace) prolongation probe: H_u vanishes identically for
  every case while H_w survives except at (1,2) -- the obstruction is
  metric, not combinatorial, once the prolongation is chosen correctly;
* the coexact (Hodge) projection probe: P1' = (I - d0f L0^+ d0f^T M1f) P1
  satisfies delta_{0,f} P1' = 0 exactly (algebra), hence the kernel
  exception holds for EVERY pair -- degenerate on the sourced sector.

Run:  python3 scripts/audit_q6_whitney_kernel_exception_2d.py
Writes results/json/q6_whitney_kernel_exception_2d.json.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import sympy as sp
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix

ROOT = Path(__file__).resolve().parents[1]
REPORT_PATH = ROOT / "results" / "json" / "q6_whitney_kernel_exception_2d.json"

CASES = [(1, 2), (1, 3), (1, 4), (1, 5), (2, 4), (2, 6), (3, 6)]


def q(x):
    return QQ.convert(sp.Rational(x))


def rat(s):
    """DomainScalar -> Fraction."""
    return Fraction(QQ.to_sympy(s.element))


def dm(rows):
    return DomainMatrix.from_list([[q(x) for x in row] for row in rows], QQ)


def zeros(r, c):
    return DomainMatrix.from_list([[QQ.zero] * c for _ in range(r)], QQ)


def mm(*ms):
    out = ms[0]
    for m in ms[1:]:
        out = out.matmul(m)
    return out


def inv(m):
    return m.inv()


def tr(m):
    return m.transpose()


def is_zero(m):
    return all(rat(m[i, j]) == 0 for i in range(m.shape[0])
               for j in range(m.shape[1]))


def first_nonzero(m):
    for i in range(m.shape[0]):
        for j in range(m.shape[1]):
            v = rat(m[i, j])
            if v != 0:
                return {"row": i, "col": j, "value": str(v)}
    return None


def fro_norm2(m):
    """Exact squared Frobenius norm as a Fraction."""
    total = Fraction(0)
    for i in range(m.shape[0]):
        for j in range(m.shape[1]):
            v = rat(m[i, j])
            total += v * v
    return total


# ---------------------------------------------------------------------------
# Exact 2D cubical Whitney mesh on the unit square, n subdivisions per axis.
# Conventions match the 6-cube builder:
#   face local vertices (00,10,11,01); local edges (bottom,right,top,left)
#   with d1 signs (+,+,-,-); Q1 mass on the reference square scaled by h^2;
#   Nedelec mass M1l with diagonal 1/3 and opposite-edge coupling 1/6;
#   M2 = h^2 I.
# ---------------------------------------------------------------------------

def build_square_mesh(n):
    h = Fraction(1, n)
    verts = [(i, j) for j in range(n + 1) for i in range(n + 1)]
    vidx = {v: k for k, v in enumerate(verts)}
    edges = []
    eidx = {}
    for j in range(n + 1):          # x-directed edges
        for i in range(n):
            eidx[(0, j, i)] = len(edges)
            edges.append((vidx[(i, j)], vidx[(i + 1, j)]))
    for j in range(n):              # y-directed edges
        for i in range(n + 1):
            eidx[(1, j, i)] = len(edges)
            edges.append((vidx[(i, j)], vidx[(i, j + 1)]))
    faces = []
    for j in range(n):
        for i in range(n):
            lv = [vidx[(i, j)], vidx[(i + 1, j)],
                  vidx[(i + 1, j + 1)], vidx[(i, j + 1)]]
            le = [eidx[(0, j, i)], eidx[(1, j, i + 1)],
                  eidx[(0, j + 1, i)], eidx[(1, j, i)]]
            faces.append((lv, le))

    nv, ne, nf = len(verts), len(edges), len(faces)
    d0 = [[0] * nv for _ in range(ne)]
    for e, (a, b) in enumerate(edges):
        d0[e][a] = -1
        d0[e][b] = 1
    d1 = [[0] * ne for _ in range(nf)]
    for f, (_, le) in enumerate(faces):
        for s, e in zip((1, 1, -1, -1), le):
            d1[f][e] += s

    one_d = [[Fraction(2, 6), Fraction(1, 6)],
             [Fraction(1, 6), Fraction(2, 6)]]
    m0 = [[Fraction(0)] * nv for _ in range(nv)]
    coords = [(0, 0), (1, 0), (1, 1), (0, 1)]
    for lv, _ in faces:
        for a in range(4):
            for b in range(4):
                m0[lv[a]][lv[b]] += (one_d[coords[a][0]][coords[b][0]]
                                     * one_d[coords[a][1]][coords[b][1]]
                                     * h * h)

    m1l = [[Fraction(0)] * 4 for _ in range(4)]
    for a in range(4):
        for b in range(4):
            if a == b:
                m1l[a][b] = Fraction(1, 3)
            elif {a, b} in ({0, 2}, {1, 3}):
                m1l[a][b] = Fraction(1, 6)
    m1 = [[Fraction(0)] * ne for _ in range(ne)]
    for _, le in faces:
        for a in range(4):
            for b in range(4):
                m1[le[a]][le[b]] += m1l[a][b]

    m2 = [[Fraction(0)] * nf for _ in range(nf)]
    for f in range(nf):
        m2[f][f] = h * h

    return {
        "n": n, "nv": nv, "ne": ne, "nf": nf,
        "verts": verts, "edges": edges, "faces": faces, "eidx": eidx,
        "d0": dm(d0), "d1": dm(d1), "m0": dm(m0), "m1": dm(m1), "m2": dm(m2),
    }


def prolong_square(nc, nf):
    """Exact P1 prolongation coarse -> fine, replicating the 6-cube weights.

    For a fine edge parallel to axis `axis` inside coarse cell (ci,cj) at
    transverse position v in [0,1]: parents are the two coarse edges of that
    cell parallel to `axis`, with weights (1-v)/r and v/r, r = nf/nc.
    Edges on a coarse grid line see a single parent with weight 1/r (the
    two adjacent cells give the same candidate, as _consistent_row requires).
    """
    assert nf % nc == 0
    r = nf // nc
    nx_f = (nf + 1) * nf          # number of x-directed fine edges
    nx_c = (nc + 1) * nc
    ne_c = (nc + 1) * nc + nc * (nc + 1)
    nef = (nf + 1) * nf + nf * (nf + 1)
    entries = {}

    def add(fine_e, coarse_e, w):
        key = (fine_e, coarse_e)
        entries[key] = entries.get(key, Fraction(0)) + w

    # x-directed fine edges: index j*nf + i, spanning i -> i+1 at height j
    for j in range(nf + 1):
        cj = min(j // r, nc - 1)
        v = Fraction(j - cj * r, r)
        for i in range(nf):
            fe = j * nf + i
            ci = min(i // r, nc - 1)
            if v == 0 or v == 1:
                cy = cj if v == 0 else cj + 1     # coarse edge level
                cedge = ci + cy * nc              # coarse x-edge (0, cy, ci)
                add(fe, cedge, Fraction(1, r))
            else:
                for dj, w in ((0, (1 - v) / r), (1, v / r)):
                    add(fe, ci + (cj + dj) * nc, w)
    # y-directed fine edges: index nx_f + j*(nf+1) + i
    for j in range(nf):
        cj = min(j // r, nc - 1)
        for i in range(nf + 1):
            fe = nx_f + j * (nf + 1) + i
            ci = min(i // r, nc - 1)
            u = Fraction(i - ci * r, r)
            if u == 0 or u == 1:
                cx = ci if u == 0 else ci + 1     # coarse edge level
                cedge = nx_c + cj * (nc + 1) + cx  # coarse y-edge (1, cj, cx)
                add(fe, cedge, Fraction(1, r))
            else:
                for di, w in ((0, (1 - u) / r), (1, u / r)):
                    add(fe, nx_c + cj * (nc + 1) + (ci + di), w)

    P1 = zeros(nef, ne_c)
    for (f, c), w in entries.items():
        P1[f, c] = q(w)
    return P1


def skeleton_prolongation(nc, nf):
    """Alternative prolongation: fine edge -> coarse edge only when the
    fine edge lies on a coarse grid line (all transverse coordinates are
    multiples of r); weight 1/r; zero elsewhere.

    This is the discrete trace/extension-by-zero prolongation.  It is not
    the Whitney interpolant (it fails commutation and isometry), but it is
    geometrically natural: the prolongated field of a coarse circulation
    is the same circulation sampled on the fine grid.
    """
    assert nf % nc == 0
    r = nf // nc
    nx_f = (nf + 1) * nf
    nx_c = (nc + 1) * nc
    nef = (nf + 1) * nf + nf * (nf + 1)
    nec = (nc + 1) * nc + nc * (nc + 1)
    entries = {}

    def add(f, c, w):
        entries[(f, c)] = entries.get((f, c), Fraction(0)) + w

    for j in range(nf + 1):
        if j % r:
            continue
        cy = j // r
        for i in range(nf):
            ci = min(i // r, nc - 1)
            add(j * nf + i, ci + cy * nc, Fraction(1, r))
    for j in range(nf):
        cj = min(j // r, nc - 1)
        for i in range(nf + 1):
            if i % r:
                continue
            cx = i // r
            add(nx_f + j * (nf + 1) + i, nx_c + cj * (nc + 1) + cx,
                Fraction(1, r))
    P = zeros(nef, nec)
    for (f, c), w in entries.items():
        P[f, c] = q(w)
    return P


def skeleton_probe(d):
    """H_w and H_u for the skeleton prolongation (exact)."""
    nc, nf = d["nc"], d["nf"]
    Ps = skeleton_prolongation(nc, nf)
    Hw = mm(d["f_d0t"], d["f_m1"], Ps, d["c_m1i"], d["c_d1t"],
            d["coarse"]["m2"])
    Hu = mm(d["f_d0t"], Ps, d["c_d1t"], d["coarse"]["m2"])
    return {"H_w_zero": is_zero(Hw), "H_u_zero": is_zero(Hu),
            "H_w_fro_sq": str(fro_norm2(Hw)),
            "H_u_fro_sq": str(fro_norm2(Hu))}


def coexact_projection_probe(d):
    """Numerical probe: coexact (Hodge) projection of the Whitney P1.

    P1' = (I - d0f L0^+ d0f^T M1f) P1 with L0 = d0f^T M1f d0f the fine
    vertex Laplacian.  Algebraically exact: d0f 1 = 0 implies every
    column of d0f^T M1f is orthogonal to the constants = ker L0, so
    [I - L0 L0^+] d0f^T M1f = 0 for ANY inner inverse L0^+; hence
    delta_0f P1' = 0 identically and A_w' = 0, giving the kernel
    exception for EVERY pair -- at the price of annihilating the exact
    (sourced) component of prolongated fields.

    Computed in floating point (pseudoinverse); reported as a numerical
    certificate of the exact algebraic identity.
    """
    import numpy as np

    def todense(m):
        return np.array([[float(rat(m[i, j]))
                          for j in range(m.shape[1])]
                         for i in range(m.shape[0])])

    f_d0 = todense(d["f_d0"])
    f_m1 = todense(d["f_m1"])
    f_m0 = todense(d["fine"]["m0"])
    P1 = todense(d["P1"])
    c_m1i_d1t_m2 = todense(mm(d["c_m1i"], d["c_d1t"], d["coarse"]["m2"]))
    L0 = f_d0.T @ f_m1 @ f_d0
    L0pinv = np.linalg.pinv(L0, rcond=1e-10)
    Pi = np.eye(P1.shape[0]) - f_d0 @ L0pinv @ (f_d0.T @ f_m1)
    P1p = Pi @ P1
    delta0f_res = np.linalg.norm(
        np.linalg.solve(f_m0, f_d0.T @ f_m1) @ P1p)
    Hw = f_d0.T @ f_m1 @ P1p @ c_m1i_d1t_m2
    return {
        "delta0f_P1p_norm": float(delta0f_res),
        "H_w_prime_fro_norm": float(np.linalg.norm(Hw)),
        "P1p_fro_norm": float(np.linalg.norm(P1p)),
        "note": "numerical certificate; delta_0f P1' = 0 is exact algebra",
    }


def case_matrices(nc, nf):
    coarse = build_square_mesh(nc)
    fine = build_square_mesh(nf)
    P1 = prolong_square(nc, nf)
    out = {"nc": nc, "nf": nf, "coarse": coarse, "fine": fine, "P1": P1}
    c, f = coarse, fine
    out["c_m1i"] = inv(c["m1"])
    out["c_d1t"] = tr(c["d1"])
    out["c_d0t"] = tr(c["d0"])
    out["f_d0t"] = tr(f["d0"])
    out["f_d0"] = f["d0"]
    out["f_m1"] = f["m1"]
    out["H_w"] = mm(out["f_d0t"], f["m1"], P1, out["c_m1i"],
                    out["c_d1t"], c["m2"])
    out["H_u"] = mm(out["f_d0t"], P1, out["c_d1t"], c["m2"])
    out["K"] = mm(out["c_m1i"], tr(P1), f["m1"], f["d0"])   # E_c x V_f
    out["PG"] = mm(c["d1"], out["K"])                        # F_c x V_f
    out["del1c"] = mm(out["c_m1i"], out["c_d1t"], c["m2"])  # E_c x F_c
    out["del0c"] = mm(inv(c["m0"]), out["c_d0t"], c["m1"])  # V_c x E_c
    degs = edge_face_degrees(c)
    out["edge_face_degrees"] = degs
    out["edge_regular"] = len(degs) == 1
    return out


def complex_certificates(d):
    """Exact ranks / delta identities for the coarse complex."""
    c = d["coarse"]
    r_d0 = c["d0"].rank()
    r_d1 = c["d1"].rank()
    ker_del0 = c["ne"] - d["del0c"].rank()
    im_del1 = d["del1c"].rank()
    prod = mm(d["del0c"], d["del1c"])
    return {
        "rank_d0": int(r_d0), "rank_d1": int(r_d1),
        "dim_ker_delta0": int(ker_del0), "dim_im_delta1": int(im_del1),
        "delta0_delta1_zero": is_zero(prod),
        "h1_vanishing": ker_del0 == im_del1,
        "euler_check": c["nv"] - c["ne"] + c["nf"] == 1 + (c["ne"] - r_d0 - r_d1),
    }


def eigen_certificate():
    """M1l s = (1/6) s for the unit-square circulation s = (1,1,-1,-1)."""
    m = build_square_mesh(1)
    m1l = [[Fraction(1, 3) if a == b else
            (Fraction(1, 6) if {a, b} in ({0, 2}, {1, 3}) else Fraction(0))
            for b in range(4)] for a in range(4)]
    s = [Fraction(1), Fraction(1), Fraction(-1), Fraction(-1)]
    Ms = [sum(m1l[a][b] * s[b] for b in range(4)) for a in range(4)]
    exact = all(Ms[a] == s[a] / 6 for a in range(4))
    return {"circulation": [str(x) for x in s],
            "M1l_times_s": [str(x) for x in Ms],
            "eigenvalue": "1/6", "exact": exact}


def coexact_support(d):
    """Support of each column of del1c = M1c^{-1} d1c^T M2c."""
    c = d["coarse"]
    e2f = {}
    for f, (_, le) in enumerate(c["faces"]):
        for e in le:
            e2f.setdefault(e, set()).add(f)
    cols = []
    for j in range(d["del1c"].shape[1]):
        touched = set()
        nnz = 0
        for i in range(d["del1c"].shape[0]):
            v = rat(d["del1c"][i, j])
            if v != 0:
                nnz += 1
                touched.update(e2f.get(i, ()))
        cols.append({"col": j, "nnz_edges": nnz,
                     "n_faces_touched": len(touched),
                     "own_face_only": touched == {j}})
    return cols


def midpoint_cancellation(nc, nf):
    """Edge-by-edge certificate for (1,2): interior edges vanish, frame closed."""
    assert (nc, nf) == (1, 2)
    d = case_matrices(nc, nf)
    c = d["coarse"]
    # the single coarse face circulation column
    cf = [rat(d["del1c"][i, 0]) for i in range(d["del1c"].shape[0])]
    pf = [sum(rat(d["P1"][e, j]) * cf[j]
              for j in range(len(cf))) for e in range(d["P1"].shape[0])]
    r = nf // nc
    interior_zero = 0
    boundary_nonzero = 0
    interior_nonzero = []
    for e, (a, b) in enumerate(d["fine"]["edges"]):
        va, vb = d["fine"]["verts"][a], d["fine"]["verts"][b]
        axis = 0 if va[0] != vb[0] else 1
        fixed = vb[1] if axis == 0 else vb[0]
        on_grid = fixed % r == 0
        if on_grid:
            boundary_nonzero += 1 if pf[e] != 0 else 0
        else:
            if pf[e] == 0:
                interior_zero += 1
            else:
                interior_nonzero.append({"edge": e, "value": str(pf[e])})
    div = [sum(rat(d["f_d0t"][v, e]) * pf[e]
               for e in range(len(pf))) for v in range(d["fine"]["nv"])]
    return {
        "prolongated_values": {"interior_edges_zero": interior_zero,
                               "boundary_edges_nonzero": boundary_nonzero,
                               "interior_edges_nonzero": interior_nonzero},
        "vertex_divergence_all_zero": all(v == 0 for v in div),
        "coarse_circulation": [str(x) for x in cf],
    }


def circulation_prolongation(nc, nf):
    """Exact prolongated values of interior fine edges for nc = 1.

    With a single coarse face, c_f = 6 s where s is the boundary circulation
    (opposite edges carry opposite signs).  A fine edge parallel to an axis
    at transverse offset o = j % r has parents weighted (1-t)/r, t/r with
    t = o/r, hence value (6/r)(1-2t) up to orientation sign; it vanishes
    exactly at the midpoint offset o = r/2 (r even).
    """
    assert nc == 1
    d = case_matrices(nc, nf)
    r = nf
    cf = [rat(d["del1c"][i, 0]) for i in range(d["del1c"].shape[0])]
    by_offset = {}
    formula_residual = Fraction(0)
    for e, (a, b) in enumerate(d["fine"]["edges"]):
        va, vb = d["fine"]["verts"][a], d["fine"]["verts"][b]
        axis = 0 if va[0] != vb[0] else 1
        fixed = vb[1] if axis == 0 else vb[0]
        o = fixed % r
        if o == 0:
            continue                       # on coarse grid line: frame edge
        t = Fraction(o, r)
        pf = sum(rat(d["P1"][e, j]) * cf[j] for j in range(len(cf)))
        # predicted magnitude (6/r)|1-2t|; sign tracked per axis/orientation
        pred = Fraction(6, r) * (1 - 2 * t)
        key = f"axis{axis}_off{o}"
        by_offset.setdefault(key, []).append(str(pf))
        # allow global sign per axis: compare |pf| with |pred|
        formula_residual = max(formula_residual,
                               abs(abs(pf) - abs(pred)))
    return {
        "offset_values": by_offset,
        "max_abs_deviation_from_formula": str(formula_residual),
        "midpoint_offsets": [o for o in range(1, r) if 2 * o == r],
        "midpoint_values_all_zero": all(
            all(Fraction(v) == 0 for v in vals)
            for key, vals in by_offset.items()
            for o in [int(key.split("off")[1])]
            if 2 * o == r),
    }


def edge_face_degrees(mesh):
    """Distribution of the number of incident faces per edge."""
    from collections import Counter
    deg = Counter()
    for _, le in mesh["faces"]:
        deg.update(le)
    return {str(k): v for k, v in sorted(Counter(deg.values()).items())}


def stratum_certificate(d):
    """Group nonzero rows of H_u by vertex stratum and transverse offset."""
    nc, nf = d["nc"], d["nf"]
    r = nf // nc
    verts = d["fine"]["verts"]
    groups = {}
    for vtx, (i, j) in enumerate(verts):
        interior = [k for k, x in enumerate((i, j)) if x % r != 0]
        k = len(interior)
        if k == 0:
            key = "k0_corner"
        elif k == 1:
            coord = interior[0]
            off = (i, j)[coord] % r
            key = f"k1_edge_int_off{off}"
        else:
            key = "k2_face_int"
        row_nonzero = any(rat(d["H_u"][vtx, j2]) != 0
                          for j2 in range(d["H_u"].shape[1]))
        g = groups.setdefault(key, {"vertices": 0, "nonzero_rows": 0})
        g["vertices"] += 1
        g["nonzero_rows"] += int(row_nonzero)
    return groups


def build_report():
    report = {"model": "2D unit square, n x n cubical Whitney complex",
              "prolongation": "Nedelec weights (1-v)/r, v/r; grid-line 1/r",
              "cases": {}}
    for nc, nf in CASES:
        d = case_matrices(nc, nf)
        Hw_zero = is_zero(d["H_w"])
        Hu_zero = is_zero(d["H_u"])
        PG_zero = is_zero(d["PG"])
        entry = {
            "dims": {"V_c": d["coarse"]["nv"], "E_c": d["coarse"]["ne"],
                     "F_c": d["coarse"]["nf"], "V_f": d["fine"]["nv"],
                     "E_f": d["fine"]["ne"], "F_f": d["fine"]["nf"]},
            "complex": complex_certificates(d),
            "H_weighted_zero": Hw_zero,
            "H_unweighted_zero": Hu_zero,
            "H_w_fro_sq": str(fro_norm2(d["H_w"])),
            "H_u_fro_sq": str(fro_norm2(d["H_u"])),
            "PG_zero": PG_zero,
            "PG_eq_nc2_HwT": is_zero(
                _sub(d["PG"], _scale(tr(d["H_w"]), d["nc"] ** 2))),
            "H_w_witness": first_nonzero(d["H_w"]),
            "H_u_witness": first_nonzero(d["H_u"]),
            "coexact_support": coexact_support(d),
            "edge_face_degrees": d["edge_face_degrees"],
            "edge_regular": d["edge_regular"],
            "strata": stratum_certificate(d),
            "skeleton_prolongation": skeleton_probe(d),
            "coexact_projection": coexact_projection_probe(d),
        }
        if (nc, nf) == (1, 2):
            entry["midpoint_cancellation"] = midpoint_cancellation(nc, nf)
        if nc == 1:
            entry["circulation_prolongation"] = circulation_prolongation(nc, nf)
        report["cases"][f"{nc}->{nf}"] = entry
    report["nedelec_eigen"] = eigen_certificate()
    report["q6_reference"] = q6_edge_degree_reference()
    return report


def q6_edge_degree_reference():
    """Edge face-degree distribution of the Q6 Whitney skeletons n = 1, 2.

    Reference data for the edge-regularity conjecture: the Q6 n = 1
    complex is edge-regular (every edge in exactly 5 faces) while every
    refinement n >= 2 is not (degrees split into {2, 5}).
    """
    import sys
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from scripts.audit_q6_whitney_spectral_refinement import (
        build_q6_whitney_mesh, _edge)
    out = {}
    for n in (1, 2):
        mesh = build_q6_whitney_mesh(n)
        ei = {e: i for i, e in enumerate(mesh.edges)}
        deg = {}
        for face in mesh.faces:
            p00, p10, p11, p01 = face
            for e in (_edge(p00, p10), _edge(p10, p11),
                      _edge(p01, p11), _edge(p00, p01)):
                deg[ei[e]] = deg.get(ei[e], 0) + 1
        from collections import Counter
        dist = {str(k): v for k, v in sorted(Counter(deg.values()).items())}
        out[f"q6_n{n}"] = {"edge_face_degrees": dist,
                          "edge_regular": len(dist) == 1,
                          "counts": list(mesh.cell_counts)}
    return out


    return report


def _scale(m, s):
    return DomainMatrix.from_list(
        [[q(rat(m[i, j]) * s) for j in range(m.shape[1])]
         for i in range(m.shape[0])], QQ)


def _sub(a, b):
    return DomainMatrix.from_list(
        [[q(rat(a[i, j]) - rat(b[i, j]))
          for j in range(a.shape[1])] for i in range(a.shape[0])], QQ)


def main():
    report = build_report()
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(json.dumps(report, indent=2) + "\n")
    for name, c in report["cases"].items():
        print(f"{name}: H_w_zero={c['H_weighted_zero']} "
              f"H_u_zero={c['H_unweighted_zero']} PG_zero={c['PG_zero']} "
              f"PG=nc^2 H_w^T:{c['PG_eq_nc2_HwT']}")
    print(f"eigen 1/6 exact: {report['nedelec_eigen']['exact']}")
    print(f"wrote {REPORT_PATH}")


if __name__ == "__main__":
    main()
