#!/usr/bin/env python3
"""T205: Kirchhoff-Maxwell bulk-only EM model on the Q6 cubical
complex -- no Poincare duality assumed (T204 showed it fails).

Discrete EM on cubical cochains (product metric, T203-J masses):
  E in C^1 (192 edges)         -- vector potential 1-cochain
  B = delta_1 E in C^2 (240 faces)  -- Faraday, Bianchi delta_2 B
                                     = delta^2 E = 0 automatic
  Ampere:  delta^*_2 B = J     -- J edge current in C^1
  codifferential (FEM/DEC): delta^*_k = M_{k-1}^{-1} delta_{k-1}^T M_k
  Gauss:   delta^*_1 E = rho   (vertex charge C^0)

Tests:
 1. Solvability: J must be coclosed (delta^*_1 J = rho consistent
    with charge conservation).  Solve delta^*_2 delta_1 E = J by
    pseudoinverse; report residual.
 2. Sector decomposition of E,B by bit-flip class
    (sign-edge bits 0-2 vs rep-edge bits 3-5; ss/sr/rr on faces).
 3. Throat: latitude shells lat(v)=wt(v)-3; equator lat=0 is the
    PSU/Anti-Twin interface candidate.  Measure current/flux
    concentration near lat=0 and whether net flux through the
    equatorial band vanishes (conservation) or requires jump
    sources.
 4. V6 channel: is the edge-current solution's energy
    concentrated in the mixed sector?  (edges don't carry V11
    directly -- V11 is vertex functions; instead measure the
    vertex-potential phi = delta^*_0?  Report E-field Hodge
    decomposition: exact/harmonic/coexact parts.)

Outputs audits/Q6_T205_MAXWELL.json.
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.audit_q6_cell_hodge as CH


def mass_matrix(k, faces):
    """Closed-form product-metric mass matrix M_k (T203-J):
    M(s,t) = delta_{S_s,S_t} prod_{i notin S} m_{b_i,c_i},
    m_bb=1/3, m_bc=1/6.  Faces indexed per dim."""
    fk = faces[k]
    n = len(fk)
    M = np.zeros((n, n))
    # group by free-axis set for speed
    from collections import defaultdict
    blocks = defaultdict(list)
    for i, (S, f) in enumerate(fk):
        blocks[frozenset(S)].append(i)
    for Sset, inds in blocks.items():
        S = set(Sset)
        fixed_axes = [i for i in range(6) if i not in S]
        sub = np.ones((len(inds), len(inds)))
        for a in fixed_axes:
            bits = np.array([(fk[i][1] >> a) & 1 for i in inds])
            m = np.where(bits[:, None] == bits[None, :],
                         1 / 3, 1 / 6)
            sub *= m
        for a_i, i in enumerate(inds):
            for a_j, j in enumerate(inds):
                M[i, j] = sub[a_i, a_j]
    return M


def delta(k, faces):
    return CH.boundary_matrix(k + 1, faces).T   # C^k -> C^{k+1}


def codiff(k, faces, Minv_cache):
    """delta^*_k : C^k -> C^{k-1} = M_{k-1}^{-1} delta_{k-1}^T M_k"""
    dk = delta(k - 1, faces)                    # C^{k-1}->C^k
    Mk = mass_matrix(k, faces)
    Mkm1 = mass_matrix(k - 1, faces)
    return np.linalg.solve(Mkm1, dk.T @ Mk)


def edge_class(edge_cell):
    S, f = edge_cell
    a = S[0]
    return "sign" if a < 3 else "rep"


def face_class(face_cell):
    S, f = face_cell
    bits = set(S)
    if all(b < 3 for b in bits):
        return "ss"
    if all(b >= 3 for b in bits):
        return "rr"
    return "sr"


def vertex_lat(v):
    return bin(v).count("1") - 3


def run():
    faces = CH.faces_by_dim(6)
    rng = np.random.default_rng(0)
    out = {}

    # ---- build codifferentials (k=1,2,3) ----
    d0s = codiff(1, faces, None)     # C1->C0  (192x64? no: C0 dim64)
    # careful: codiff(1): C^1->C^0 uses delta_0 = B1.T (64x192?)
    # delta(k-1)=delta(0)=boundary_matrix(1).T shape 192x64:
    # maps C0->C1.  dk.T @ Mk : (64x192)(192x192) -> C0xC1 ok.
    d1s = codiff(2, faces, None)     # C2->C1  (240? ->192)
    # shapes: codiff(k): C^k -> C^{k-1}
    # d1s: C^2 -> C^1 : matrix (192 x 240)
    # d0s: C^1 -> C^0 : (64 x 192)
    out["operator_shapes"] = {
        "delta*_1 (C1->C0)": list(d0s.shape),
        "delta*_2 (C2->C1)": list(d1s.shape)}

    # ---- consistency: delta^* delta^* = 0?  (delta*_{k} delta*_{k+1}=0)
    # check d0s @ d1s ~ 0  (C2->C1->C0)
    out["codiff_complex_err"] = float(
        np.abs(d0s @ d1s).max())

    # ---- Ampere solve: delta*_2 delta_1 E = J ----
    d1 = delta(1, faces)              # C1->C2 (240x192)
    L = d1s @ d1                      # C1->C1 vector Laplacian-ish
    out["ampere_operator"] = {
        "shape": list(L.shape),
        "symmetry_err": float(np.abs(L - L.T).max()),
        "min_eig": float(np.linalg.eigvalsh(L).min()),
        "rank": int(np.linalg.matrix_rank(L, tol=1e-8))}

    # random bulk current J in C^1, project to coclosed part
    J = rng.standard_normal(len(faces[1]))
    # consistency: J must satisfy delta*_1 J = rho arbitrary;
    # Ampere solvability needs J in im(delta*_2 delta_1)=im(L)
    # project J onto im L via pinv consistency: solve
    EJ = np.linalg.lstsq(L, J, rcond=None)[0]
    resid = np.linalg.norm(L @ EJ - J)
    out["ampere_solve"] = {
        "residual_norm": float(resid),
        "J_norm": float(np.linalg.norm(J)),
        "relative_residual": float(resid / np.linalg.norm(J)),
        "note": ("J arbitrary => generally NOT in im L; the "
                 "consistent currents are im(L).  Solvability "
                 "condition = charge conservation "
                 "delta*_1 J = rho with rho = delta*_0?  recorded")}

    # solve for a CONSISTENT J = L @ j0
    j0 = rng.standard_normal(len(faces[1]))
    Jc = L @ j0
    Ec = np.linalg.lstsq(L, Jc, rcond=None)[0]
    out["ampere_consistent"] = {
        "relative_residual": float(
            np.linalg.norm(L @ Ec - Jc) / np.linalg.norm(Jc))}

    # ---- Bianchi check: B = d1 E is automatically coclosed? --
    # B in im d1 -> delta*_2 B = J by construction; Bianchi is
    # d2 B = d2 d1 E = 0 exact (boundary_matrix(3)@d1=0).
    B = d1 @ Ec
    d2 = delta(2, faces)
    out["bianchi_err"] = float(np.abs(d2 @ B).max())

    # ---- sector decomposition of E ----
    sec = {"sign": 0.0, "rep": 0.0}
    for i, cell in enumerate(faces[1]):
        sec[edge_class(cell)] += Ec[i] ** 2
    out["E_sector_energy"] = sec
    fsec = {"ss": 0.0, "sr": 0.0, "rr": 0.0}
    for i, cell in enumerate(faces[2]):
        fsec[face_class(cell)] += B[i] ** 2
    out["B_sector_energy"] = fsec

    # ---- throat: latitude concentration ----
    # edge "latitude": mean lat of its two endpoint vertices?
    # edge cell (S={a},f): endpoints differ in bit a; vertex bits
    # = fixed bits on other axes with bit a = 0 or 1.
    def edge_lats(cell):
        S, f = cell
        a = S[0]
        lats = []
        for bit in (0, 1):
            v = f | (bit << a)
            lats.append(vertex_lat(v))
        return lats
    lat_prof = {}
    for i, cell in enumerate(faces[1]):
        la, lb = edge_lats(cell)
        lm = (la + lb) / 2
        key = int(round(lm))
        lat_prof.setdefault(key, [0.0, 0])
        lat_prof[key][0] += Ec[i] ** 2
        lat_prof[key][1] += 1
    out["E_energy_by_latitude"] = {
        str(k): {"E2": v[0], "n_edges": v[1]}
        for k, v in sorted(lat_prof.items())}

    # ---- Hodge decomposition of E: exact / coexact / harmonic --
    # E = d0 phi + d1s psi + harmonic ; harmonic dim = b1 = 0
    # (skeleton) but FULL complex b1 = 0 too (contractible) ->
    # every E decomposes exactly+coexact.
    # exact part: project onto im d0 ; coexact: rest.
    d0 = delta(0, faces)               # C0->C1 (192x64)
    U0, sv0, _ = np.linalg.svd(d0, full_matrices=True)
    r0 = int((sv0 > 1e-9 * sv0[0]).sum())
    P_ex = U0[:, :r0] @ U0[:, :r0].T
    E_ex = P_ex @ Ec
    out["E_hodge"] = {
        "exact_energy_frac": float(
            np.sum(E_ex ** 2) / np.sum(Ec ** 2)),
        "coexact_energy_frac": float(
            np.sum((Ec - E_ex) ** 2) / np.sum(Ec ** 2)),
        "harmonic_dim": 0,
        "note": ("b1(I6)=0 -> no harmonic 1-forms; E splits "
                 "exact+coexact only")}

    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_T205_MAXWELL.json"
    path.write_text(json.dumps(out, indent=2, default=float))
    print(json.dumps(out, indent=2, default=float)[:4500])


if __name__ == "__main__":
    run()
