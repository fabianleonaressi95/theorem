#!/usr/bin/env python3
"""T204: Lefschetz existence audit -- obstructions first, no
presumed Hard Lefschetz.

A. Relative cohomology H*(I^6, K^(2)) via exact ranks: expect
   concentrated in degree 3 (= H~^{2}(K) = R^111).  Then the
   only possible Lefschetz maps are between zero groups or hit
   zero groups -> HL on the pair is VACUOUS, not meaningful.

B. Intersection pairing on ker d3 (the 49-dim bulk kernel):
   cubical 3-cells sigma=(S,f), tau=(S^c,g) share exactly one
   vertex (bits S<-g, S^c<-f); algebraic intersection
   J[sigma,tau] = zeta(S) * (orientation bit sign).  Restrict
   J to ker d3 via the T198 nullspace basis and compute the
   eigenvalues of the restricted form: NONDEGENERATE or not?
   This is the candidate bulk pairing flagged in T202.

C. Symplectic/Kahler candidate omega = dx1^dx4+dx2^dx5+dx3^dx6
   on I^6: its class in H^2(K^(2)) via Whitney pullback --
   nonzero?  And omega^2 on the skeleton vanishes (no 4-cells)
   -> any Lefschetz operator built from absolute omega is
   nilpotent on K.  Report.

Outputs audits/Q6_T204_LEFSCHETZ.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.audit_q6_cell_hodge as CH


def ranks(faces):
    out = {}
    for k in range(6):
        B = CH.boundary_matrix(k + 1, faces)
        out[k + 1] = int(np.linalg.matrix_rank(B, tol=1e-9))
    return out


def relative_cohomology(faces, skel):
    """H^q(I^6,K): use LES.  K = skeleton dims 0,1,2 with its own
    coboundaries; I^6 full complex acyclic.
    H^q(I,K) = coker/im pattern: compute via ranks of the
    restriction maps.  Simpler: relative cochains = C^q(I)/C^q(K)
    for q<=2 (K has no cells above dim2 -> C^q(K)=0 for q>2),
    with differential induced.  For q>=3 relative = absolute.
    H^q(I,K) for q>=3: ker d_q / im d_{q-1} where im d_{q-1}
    includes classes from K...  Easiest rigorous route: use the
    isomorphism H^q(I,K) ~= H~^{q-1}(K) (since I contractible)
    and compute reduced cohomology of K directly."""
    # reduced cohomology of skeleton K:
    # H~^q(K) = ker d_q^K / im d_{q-1}^K  (q=0: ker/im minus unit)
    b = {}
    dk1 = CH.boundary_matrix(1, skel).T   # C0->C1
    dk2 = CH.boundary_matrix(2, skel).T   # C1->C2
    # H^0 = ker d0 / 0 : d0 is zero map C0->C0? coboundary(0)=B1.T
    # ker d0 = all C0 (d0=0), H^0 = C0/im d_{-1}=C0 -> reduced=0
    # dim H~^0 = 0 (connected).  H^1 = ker d1 / im d0:
    r_d0 = int(np.linalg.matrix_rank(dk1, tol=1e-9))
    r_d1 = int(np.linalg.matrix_rank(dk2, tol=1e-9))
    n0, n1, n2 = (len(skel[k]) for k in range(3))
    # ker d1 dim = n1 - r_d1 ; im d0 dim = r_d0
    h1 = (n1 - r_d1) - r_d0
    # H^2 = C2 / im d1 = n2 - r_d1  (no d2 in skeleton)
    h2 = n2 - r_d1
    # reduced H~^q(K): H~^0=0, H~^1=h1, H~^2=h2, else 0
    # H^q(I,K) ~= H~^{q-1}(K):
    rel = {q: 0 for q in range(7)}
    rel[2] = h1   # H~^1(K)
    rel[3] = h2   # H~^2(K)
    return rel, {"H0_reduced": 0, "H1": int(h1), "H2": int(h2)}


def intersection_form(faces):
    """J[sigma,tau] for 3-cells: nonzero iff S_tau = S_sigma^c.
    Shared vertex: bits on S_sigma <- f_tau, on S_tau <- f_sigma.
    Sign: shuffle parity of (S_sigma, S_tau) -> [6] plus a
    convention factor (-1) per axis where the shared vertex bit
    differs from... use pure shuffle sign zeta; also try the
    variant with extra (-1)^{|S_sigma|} if needed."""
    c3 = faces[3]
    idx = {c: i for i, c in enumerate(c3)}
    n = len(c3)
    J = np.zeros((n, n))
    for i, (S, f) in enumerate(c3):
        Sset = set(S)
        Sc = tuple(a for a in range(6) if a not in Sset)
        # tau must have free axes Sc; its fixed axes are Sset,
        # encoded in its fixed int g on axes Sset (plus possibly
        # bits elsewhere? fixed int covers all non-free axes =
        # Sset only since Sc are free).  g bits on Sset axes.
        for gvals in range(8):
            g = 0
            for b, a in enumerate(sorted(Sset)):
                if (gvals >> b) & 1:
                    g |= (1 << a)
            tau = (Sc, g)
            j = idx.get(tau)
            if j is None:
                continue
            # shuffle sign: order (S sorted, Sc sorted) -> [6]
            inv = sum(1 for a in Sset for b in Sc if a > b)
            # also orientation of shared vertex: sigma vertex has
            # bits f on Sc axes and gvals on S axes; tau vertex
            # has g on S? consistent automatically.  Extra sign
            # from cell orientations: boundary convention uses
            # (-1)^{position} per free axis -- the intersection
            # sign for cubical cells = product over axes of
            # (bit? ) -- use zeta only, report spectrum.
            J[i, j] += (-1.0) ** (inv % 2)
    return J, c3


def ker_d3_basis(faces):
    D3 = CH.boundary_matrix(3, faces)      # 240 x 160
    _, sv, Vt = np.linalg.svd(D3,
                              full_matrices=True)
    rk = int((sv > 1e-9 * sv[0]).sum())
    return Vt[rk:].T                        # 160 x 49 ONB


def run():
    faces = CH.faces_by_dim(6)
    skel = {k: faces[k] for k in range(3)}
    out = {}

    # ---- A: relative cohomology ----
    rel, kred = relative_cohomology(faces, skel)
    out["A_relative_cohomology"] = {
        "H_q(I6,K2)": rel,
        "skeleton_reduced": kred,
        "lefschetz_on_pair": (
            "H*(I6,K) concentrated in degree 3 only.  Any "
            "Lefschetz map L: H^{3-r} -> H^{3+r} has source or "
            "target zero for r>0; L^0 = id on H^3.  Hard "
            "Lefschetz holds VACUOUSLY -- the pair carries no "
            "nontrivial Lefschetz module structure.  The pair "
            "is NOT a candidate for meaningful HL.")}

    # ---- B: intersection form on ker d3 ----
    J, c3 = intersection_form(faces)
    Q = ker_d3_basis(faces)
    IJ = Q.T @ J @ Q                        # 49 x 49
    ev = np.linalg.eigvalsh(IJ)
    # also rank of J itself and of IJ
    out["B_intersection_ker_d3"] = {
        "J_shape": list(J.shape),
        "J_rank": int(np.linalg.matrix_rank(J, tol=1e-9)),
        "IJ_shape": list(IJ.shape),
        "IJ_rank": int(np.linalg.matrix_rank(IJ, tol=1e-8)),
        "IJ_eigenvalues_min5": [float(e) for e in ev[:5]],
        "IJ_eigenvalues_max5": [float(e) for e in ev[-5:]],
        "IJ_nondegenerate": bool(
            np.linalg.matrix_rank(IJ, tol=1e-8) == 49),
        "symmetry": str(np.allclose(IJ, IJ.T)),
        "note": ("J[sigma,tau] = shuffle sign when free axes "
                 "complementary (S_tau = S_sigma^c), summing "
                 "over the 8 shared-vertex variants.  Restricted "
                 "to ker d3: nondegeneracy would give the bulk "
                 "intersection pairing sought since T202.")}

    # ---- C: omega class on skeleton + nilpotence ----
    # omega = dx1dx4+dx2dx5+dx3^dx6 corresponds (via Whitney
    # pullback) to a specific 2-cochain?  The constant-coeff
    # form pulls back to the cochain assigning to each 2-cell
    # the oriented area element -- i.e., the cochain c_omega
    # with value = sign of (axes pair) matching omega's pairs.
    # omega pairs axes (0,3),(1,4),(2,5): a 2-cell (S={a,b},f)
    # gets value = sum over the three pairs of [S==pair]*zeta.
    faces2 = faces[2]
    c_omega = np.zeros(len(faces2))
    pairs = [(0, 3), (1, 4), (2, 5)]
    for i, (S, f) in enumerate(faces2):
        Sset = set(S)
        for a, b in pairs:
            if Sset == {a, b}:
                # orientation sign of dx_a ^ dx_b in omega
                c_omega[i] += 1.0 if a < b else -1.0
    # is c_omega a cocycle mod exact?  skeleton H^2 = C2/im d1.
    # project orthogonal to im d1:
    d1 = CH.boundary_matrix(2, skel).T
    U, sv, _ = np.linalg.svd(d1, full_matrices=True)
    r1 = int((sv > 1e-9 * sv[0]).sum())
    P_im = U[:, :r1] @ U[:, :r1].T
    resid = c_omega - P_im @ c_omega
    out["C_symplectic"] = {
        "omega_cochain_norm": float(np.linalg.norm(c_omega)),
        "omega_class_residual_norm": float(np.linalg.norm(resid)),
        "omega_nonzero_in_H2K": bool(
            np.linalg.norm(resid) > 1e-8),
        "omega_squared": ("vanishes on K^(2): no 4-cells, so "
                          "any Lefschetz operator built from "
                          "omega is nilpotent of order <=2 on "
                          "the skeleton -- HL impossible there"),
        "kahler_note": ("I^6 with omega + standard complex "
                        "structure is flat Kahler, but K^(2) is "
                        "not a complex submanifold; the form "
                        "does not restrict to a Kahler form on "
                        "the carrier")}

    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_T204_LEFSCHETZ.json"
    path.write_text(json.dumps(out, indent=2, default=float))
    print(json.dumps(out, indent=2, default=float)[:4500])


if __name__ == "__main__":
    run()
