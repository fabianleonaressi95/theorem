#!/usr/bin/env python3
"""T181: spinorial identification S_i and SU(2) relative holonomy on Q6.

Builds the first non-Abelian relative connection on the Q6 two-skeleton
using ONLY structures already certified in the repository:

  * vertex positions X_i and oriented edges from audit_q6_discrete_cartan
    (RGS seed, SHA-256 certified);
  * spatial coframes E_i = SPD square root of the local covariance
    (archived prescription, spatial_coframes);
  * SO(3) edge links = minimal rotations between radial directions
    (minimal_rotation);
  * U(1) two-sheet link phases from the PSU/Anti-Twin model
    (audit_psu_q6_two_sheet_throat / audit_q6_structured_holonomy):
        phases[a,v] = 0.13*sin((a+1)*(v+2)) at bit_a(v)=0 endpoints.

CONVENTIONS (declared, not unique -- see T181 card open items):
  * Spinor space at each vertex: C^2 (fundamental rep of SU(2)).
  * Vertex frame: eigenvectors of the coframe covariance C_i, forced to
    det = +1 -> Q_i in SO(3).  S_i = SU(2) lift of Q_i (the spinor
    identification between the canonical frame and the local coframe).
  * Geometric edge link: R_ij = minimal_rotation(r_i -> r_j) in SO(3),
    lifted to SU(2) by the principal branch (rotation angle in [0,pi]).
  * Sheet links: U+_ij = D(phi_ij) * L_ij,  U-_ij = D(-phi_ij) * L_ij,
    where D(phi) = diag(e^{i phi}, e^{-i phi}) in SU(2) and L_ij is the
    SU(2) lift of R_ij (shared geometry; sheets differ only by the
    conjugate U(1) phase, matching the two-sheet model).
  * Relative vertex link (formula of the PSU program):
        W_ij = U+_ij S_j (U-_ij)^dagger S_i^dagger   in SU(2).
  * Face holonomy W_f = W_12 W_23 W_34 W_41 around each of the 240
    coordinate squares (positively oriented, q6_squares order).

Outputs audits/Q6_SPINOR_RELATIVE_HOLONOMY.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_discrete_cartan import (
    ELL2, C0, reconstruct_seed, spatial_coframes, minimal_rotation,
    skew, q6_squares)

I2 = np.eye(2, dtype=complex)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)

PHASE_AMP = 0.13


def so3_to_su2(R):
    """Principal SU(2) lift of R in SO(3): angle in [0,pi], axis from
    the skew part.  Returns U in SU(2) with Tr(U) >= 0 when possible."""
    c = float(np.clip((np.trace(R) - 1.0) / 2.0, -1.0, 1.0))
    theta = float(np.arccos(c))
    if theta < 1e-12:
        return I2.copy()
    if np.pi - theta < 1e-9:
        # pi-rotation: axis from symmetric part
        M = (R + np.eye(3)) / 2.0
        vals, vecs = np.linalg.eigh(M)
        axis = vecs[:, int(np.argmax(vals))]
        axis = axis / np.linalg.norm(axis)
    else:
        v = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0],
                      R[1, 0] - R[0, 1]])
        axis = v / (2.0 * np.sin(theta))
    nx, ny, nz = axis
    ns = nx * SX + ny * SY + nz * SZ
    return (np.cos(theta / 2.0) * I2
            + 1j * np.sin(theta / 2.0) * ns)


def coframe_frames(X):
    """Orthonormal frames Q_i (det=+1) from coframe eigenvectors.

    Recomputes the covariance C_i exactly as spatial_coframes does and
    returns the eigenvector matrix (columns = local axes in global coords).
    """
    E = spatial_coframes(X)
    Q = np.empty((len(X), 3, 3))
    min_gap = np.inf
    n_degenerate = 0
    for i in range(len(X)):
        # eigen-decompose the SPD coframe E_i (same eigenvectors as C_i)
        lam, U = np.linalg.eigh(E[i])
        gaps = np.diff(np.sort(lam))
        if len(gaps):
            min_gap = min(min_gap, float(gaps.min()))
        # Canonical gauge at degenerate sites: the coframe has axial
        # symmetry (16 polar-cap vertices, eigenvalues [a,a,b]); fix the
        # SO(2) freedom inside the degenerate plane by aligning its first
        # axis with the projection of the radial direction X_i/|X_i|.
        if lam[1] - lam[0] < 1e-8:
            n_degenerate += 1
            r = X[i] / np.linalg.norm(X[i])
            # degenerate plane = span(U[:,0], U[:,1]); unique axis U[:,2]
            proj = r - (r @ U[:, 2]) * U[:, 2]
            nrm = np.linalg.norm(proj)
            if nrm > 1e-9:
                new_e1 = proj / nrm
                # re-orthogonalize against e3 = U[:,2]
                new_e1 = new_e1 - (new_e1 @ U[:, 2]) * U[:, 2]
                new_e1 /= np.linalg.norm(new_e1)
                new_e2 = np.cross(U[:, 2], new_e1)
                U = np.column_stack([new_e1, new_e2, U[:, 2]])
        if np.linalg.det(U) < 0:
            U[:, 0] *= -1.0
        Q[i] = U
    return Q, E, min_gap, n_degenerate


def link_phases():
    """U(1) two-sheet link phases, phases[a,v] as in T180."""
    phases = np.zeros((6, 64), dtype=float)
    for a in range(6):
        for v in range(64):
            if not ((v >> a) & 1):
                phases[a, v] = PHASE_AMP * np.sin((a + 1) * (v + 2))
    return phases


def oriented_edge_data(X, edges):
    """Per stored edge (g,h,axis): radial link R (g->h), phase phi,
    SU(2) lift L, vertex frames handled separately."""
    eidx = {(int(g), int(h)): i for i, (g, h, _) in enumerate(edges)}
    links3 = []
    for g, h, _ in edges:
        links3.append(minimal_rotation(X[g] / np.linalg.norm(X[g]),
                                       X[h] / np.linalg.norm(X[h])))
    return eidx, np.asarray(links3)


def su2_link(eidx, links3, phases, a, b, sheet):
    """Oriented SU(2) sheet link for traversal a -> b (vertex ints).

    sheet = +1 (PSU) or -1 (Anti-Twin): conjugates the U(1) phase only.
    """
    if a < b and (a, b) in eidx:
        i = eidx[(a, b)]
        g, h, ax = int(edges_g[i]), int(edges_h[i]), int(edges_ax[i])
        R = links3[i]
        phi = phases[ax, g]
        rev = False
    elif (b, a) in eidx:
        i = eidx[(b, a)]
        g, h, ax = int(edges_g[i]), int(edges_h[i]), int(edges_ax[i])
        R = links3[i].T
        phi = phases[ax, g]
        rev = True
    else:
        raise KeyError(f"no edge {a}->{b}")
    # stored phase lives at the bit=0 endpoint g; traversal a->b uses +phi
    # if a==g (bit0->bit1), -phi if a==h (bit1->bit0).
    sgn = 1.0 if a == g else -1.0
    ph = sheet * sgn * phi
    D = np.diag([np.exp(1j * ph), np.exp(-1j * ph)])
    return D @ so3_to_su2(R)


def run():
    global edges_g, edges_h, edges_ax
    X, edges = reconstruct_seed()
    edges_g = edges[:, 0]
    edges_h = edges[:, 1]
    edges_ax = edges[:, 2]
    nv = len(X)

    Q, E, min_gap, n_degenerate = coframe_frames(X)
    # S_i = SU(2) lift of the local frame Q_i (local -> global)
    S = np.asarray([so3_to_su2(Q[i]) for i in range(nv)])

    eidx, links3 = oriented_edge_data(X, edges)
    phases = link_phases()

    # ---- relative vertex links W_ij on every oriented edge ----------
    # W_ij = U+_ij S_j (U-_ij)^dagger S_i^dagger
    W_edge = {}
    for a in range(nv):
        for b in range(nv):
            if a == b:
                continue
            key = (a, b) if (a, b) in eidx else ((b, a) if (b, a) in eidx else None)
            if key is None:
                continue
            Up = su2_link(eidx, links3, phases, a, b, +1.0)
            Um = su2_link(eidx, links3, phases, a, b, -1.0)
            W_edge[(a, b)] = Up @ S[b] @ Um.conj().T @ S[a].conj().T

    # ---- face holonomies ---------------------------------------------
    squares = q6_squares()
    assert len(squares) == 240
    faces = []
    for sq in squares:
        g, j, k, l = [int(t) for t in sq]
        Wf = (W_edge[(g, j)] @ W_edge[(j, k)]
              @ W_edge[(k, l)] @ W_edge[(l, g)])
        faces.append(Wf)

    # ---- per-face invariants ------------------------------------------
    rows = []
    theta_all = []
    nonab_max = 0.0
    for Wf in faces:
        # SU(2): W = w0 I + i w.sigma ; Tr/2 = w0 = cos(theta/2)... use
        # rotation angle alpha with Tr = 2 cos(alpha), alpha in [0,pi].
        tr2 = float(np.real(np.trace(Wf)) / 2.0)
        alpha = float(np.arccos(np.clip(tr2, -1.0, 1.0)))
        # non-abelian content: |Im vector part|
        w0 = tr2
        vec = np.array([np.imag(np.trace(Wf @ SX)),
                        np.imag(np.trace(Wf @ SY)),
                        np.imag(np.trace(Wf @ SZ))]) / 2.0
        # trace(W sigma_a) = 2 i w_a  -> w_a = Im tr/(2i)?? use:
        # Tr(W s_a) = 2 i w_a  =>  w_a = Tr(W s_a)/(2i) = -i Tr/2
        vec = np.array([-1j * np.trace(Wf @ SX) / 2.0,
                        -1j * np.trace(Wf @ SY) / 2.0,
                        -1j * np.trace(Wf @ SZ) / 2.0]).real
        nonab = float(np.linalg.norm(vec))
        nonab_max = max(nonab_max, nonab)
        theta_all.append(alpha)
        rows.append({
            "trace_half": tr2,
            "angle_alpha": alpha,
            "nonabelian_norm": nonab,
            "frobenius_defect_I": float(np.linalg.norm(Wf - I2)),
        })

    theta_all = np.asarray(theta_all)
    det_err = max(abs(np.linalg.det(Wf).real - 1.0)
                  + abs(np.linalg.det(Wf).imag) for Wf in faces)
    un_err = max(float(np.linalg.norm(Wf.conj().T @ Wf - I2))
                 for Wf in faces)

    # unitarity of SU(2) links sanity
    link_err = max(float(np.linalg.norm(U.conj().T @ U - I2))
                   for U in [su2_link(eidx, links3, phases, int(edges_g[i]),
                                       int(edges_h[i]), +1.0)
                             for i in range(len(edges))])

    report = {
        "construction": "T181 spinorial relative holonomy, conventions "
                        "in script docstring",
        "coframe_min_eigen_gap": min_gap,
        "degenerate_frame_sites": n_degenerate,
        "degenerate_frame_gauge": "SO(2) stabilizer fixed by aligning "
                                  "degenerate plane with radial "
                                  "projection (canonical, deterministic)",
        "det_SU2_max_err": det_err,
        "unitarity_max_err": un_err,
        "link_unitarity_max_err": link_err,
        "face_count": len(faces),
        "angle_alpha_min": float(theta_all.min()),
        "angle_alpha_max": float(theta_all.max()),
        "angle_alpha_mean": float(theta_all.mean()),
        "angle_alpha_median": float(np.median(theta_all)),
        "nonabelian_norm_max": nonab_max,
        "nonabelian_norm_mean": float(np.mean(
            [r["nonabelian_norm"] for r in rows])),
        "faces_near_identity": int(np.sum(theta_all < 1e-6)),
        "faces_near_pi": int(np.sum(theta_all > np.pi - 1e-6)),
        "sample_faces": rows[:8],
    }
    out = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_SPINOR_RELATIVE_HOLONOMY.json"
    out.write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    run()
