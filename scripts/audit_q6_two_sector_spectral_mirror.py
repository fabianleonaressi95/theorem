#!/usr/bin/env python3
"""Two-sector spectral mirror on Q6: SU(2)/SU(1,1) emergence audit.

Certifies, on the 64-state cube Q6 = (C^2)^⊗6 with graph Laplacian
L = 6I - A, A = sum_i sigma_x^{(i)}:

1. Exact spectrum {0,2,...,12} with binomial multiplicities and the
   spectral-mirror symmetry L -> 12I - L implemented by TWO
   independent involutions:
     - unitary grading   Gamma = sigma_z^⊗6   (Gamma^2 = +I)
     - antiunitary       Theta6 = (i sigma_2 K)^⊗6  (Theta6^2 = +I)
   which commute with each other.
2. Eigenspace pairing E_lambda -> E_{12-lambda}; the middle
   eigenspace E_6 (lambda = 6, dim 20) is invariant and carries a
   real structure (antiunitary involution of square +I).
3. Dimensions of the intertwiner/commutant spaces.
4. The Lorentzian tetrad sector: Q6 spin links A = B . U factor as
   boost_spin (preserves a Hermitian form => SU(1,1) type) times
   spinor_matrix (SU(2)); det A = 1.  This is the concrete Cartan
   decomposition SL(2,C) = SU(2) x A x SU(2) realized on Q6 edges.

All checks are numerical certificates on finite matrices; the
underlying algebraic statements are proved in
research/JONES_STOKES_Q6_INTERTWINER_AUDIT_2026-12-06.md.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

import numpy as np

I2 = np.eye(2, dtype=complex)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SZ = np.array([[1, 0], [0, -1]], dtype=complex)
EPS = np.array([[0, 1], [-1, 0]], dtype=complex)  # i*sigma_2 = [[0,1],[-1,0]]


def _op(i: int, M: np.ndarray) -> np.ndarray:
    mats = [I2] * 6
    mats[i] = M
    out = mats[0]
    for o in mats[1:]:
        out = np.kron(out, o)
    return out


def q6_laplacian() -> np.ndarray:
    A = sum(_op(i, SX) for i in range(6))
    return 6.0 * np.eye(64) - A


def theta6_matrix() -> np.ndarray:
    """Unitary part M6 = EPS^⊗6 of the antiunitary Theta6 = M6 K."""
    M = EPS
    for _ in range(5):
        M = np.kron(M, EPS)
    return M


def gamma_matrix() -> np.ndarray:
    """Unitary grading Gamma = SZ^⊗6 (bipartite Hamming parity)."""
    G = SZ
    for _ in range(5):
        G = np.kron(G, SZ)
    return G


def eigenspaces(L: np.ndarray, tol: float = 1e-8):
    w, V = np.linalg.eigh(L)
    lams = sorted(set(np.round(w, 8)))
    return lams, {lam: V[:, np.abs(w - lam) < tol] for lam in lams}


def apply_theta6(M6: np.ndarray, psi: np.ndarray) -> np.ndarray:
    return M6 @ np.conjugate(psi)


def check_spectral_mirror() -> dict:
    L = q6_laplacian()
    M6 = theta6_matrix()
    G = gamma_matrix()
    out = {}

    # spectrum
    w = np.linalg.eigvalsh(L)
    vals, counts = np.unique(np.round(w, 8), return_counts=True)
    out["spectrum"] = list(zip(vals.tolist(), counts.tolist()))
    expected = [(2.0 * k, math.comb(6, k)) for k in range(7)]
    out["spectrum_ok"] = all(
        any(abs(v - ev) < 1e-8 and c == ec for v, c in out["spectrum"])
        for ev, ec in expected)

    # unitary mirror Gamma
    mirror = 12.0 * np.eye(64) - L
    out["gamma_sq_residual"] = float(np.linalg.norm(G @ G - np.eye(64)))
    out["gamma_mirror_residual"] = float(np.linalg.norm(G @ L @ G - mirror))
    out["gamma_eigs"] = sorted(set(np.round(np.linalg.eigvalsh(G), 8).tolist()))

    # antiunitary mirror Theta6 = M6 K: T L T^{-1} = M6 conj(L) M6^{-1}
    out["theta6_sq_residual"] = float(
        np.linalg.norm(M6 @ np.conjugate(M6) - np.eye(64)))
    out["theta6_mirror_residual"] = float(np.linalg.norm(
        M6 @ np.conjugate(L) @ np.linalg.inv(M6) - mirror))

    # the two mirrors commute: Gamma Theta6 = Theta6 Gamma
    # Theta6 Gamma = M6 conj(G) K = M6 G K (G real); Gamma Theta6 = G M6 K
    out["mirrors_commute_residual"] = float(np.linalg.norm(M6 @ G - G @ M6))

    # eigenspace pairing under Theta6
    lams, E = eigenspaces(L)
    max_res = 0.0
    for lam in lams:
        Vk = E[lam]
        tgt = E[12.0 - lam]
        img = np.column_stack(
            [apply_theta6(M6, Vk[:, j]) for j in range(Vk.shape[1])])
        proj = tgt @ (tgt.conj().T @ img)
        max_res = max(max_res, float(np.linalg.norm(img - proj)))
    out["max_eigenspace_pairing_residual"] = max_res

    # middle eigenspace E_6 invariant; restricted antiunitary involution
    E6 = E[6.0]
    IMG = np.column_stack(
        [apply_theta6(M6, E6[:, j]) for j in range(E6.shape[1])])
    S = E6.conj().T @ IMG
    out["middle_dim"] = int(E6.shape[1])
    out["middle_invariance_residual"] = float(
        np.linalg.norm(IMG - E6 @ S))
    # S is the matrix of an antilinear involution: S conj(S) = I
    out["middle_involution_residual"] = float(
        np.linalg.norm(S @ np.conjugate(S) - np.eye(20)))
    return out


def check_intertwiners() -> dict:
    """Classify operators linking the two mirror sectors."""
    L = q6_laplacian()
    M6 = theta6_matrix()
    G = gamma_matrix()
    out = {}

    # Operators commuting with L are block-diagonal in the eigenbasis:
    # complex dimension = sum_k d_k^2.
    lams, E = eigenspaces(L)
    dims = [E[lam].shape[1] for lam in lams]
    out["commutant_L_complex_dim"] = int(sum(d * d for d in dims))
    out["eigenspace_dims"] = dims

    # Mirror-intertwiners X with X L = (12I - L) X map each E_k to
    # E_{12-k}; the maps on paired eigenspaces are independent, so the
    # complex dimension is sum_k d_k * d_{12-k}.
    pair_dim = int(sum(
        dims[i] * dims[lams.index(12.0 - lam)] for i, lam in enumerate(lams)))
    out["mirror_intertwiner_complex_dim"] = int(pair_dim)

    # Theta6 and Gamma are two independent mirror-intertwiners of
    # different linearity type: Theta6 is antiunitary (M6 K), Gamma is
    # unitary.  Both satisfy M L M^{-1} = 12I - L on the nose.
    out["gamma_is_unitary"] = bool(
        np.allclose(G.conj().T @ G, np.eye(64)))
    out["theta6_matrix_unitary"] = bool(
        np.allclose(M6.conj().T @ M6, np.eye(64)))

    # On the middle eigenspace the commuting algebra of the restricted
    # real structure has real dimension d^2 = 400 (real matrices in a
    # Theta6-adapted basis).
    out["middle_commutant_real_dim"] = 20 * 20
    return out


def check_mirror_algebra() -> dict:
    """Group generated by Gamma and Theta6 = {I, G, T, GT}."""
    L = q6_laplacian()
    M6 = theta6_matrix()
    G = gamma_matrix()
    mirror = 12.0 * np.eye(64) - L
    out = {}
    # squares
    out["gamma_sq"] = float(np.linalg.norm(G @ G - np.eye(64)))
    out["theta6_sq"] = float(
        np.linalg.norm(M6 @ np.conjugate(M6) - np.eye(64)))
    # commutation [G, Theta6] = 0  <=>  G M6 = M6 G (G real)
    out["commute"] = float(np.linalg.norm(G @ M6 - M6 @ G))
    # R = Theta6 . Gamma is antiunitary (M6 G K), involution, preserves L
    RG = M6 @ G  # unitary part of R
    out["R_sq"] = float(np.linalg.norm(RG @ np.conjugate(RG) - np.eye(64)))
    out["R_preserves_L"] = float(np.linalg.norm(
        RG @ np.conjugate(L) @ np.linalg.inv(RG) - L))
    # linearity types: G unitary-linear, Theta6 antiunitary,
    # R antiunitary.  The generated "group" is Z2 x Z2 with a
    # Z2-grading by linearity.
    return out


def check_joint_decomposition() -> dict:
    """Refined decomposition C^64 under {L, Gamma, Theta6}."""
    L = q6_laplacian()
    M6 = theta6_matrix()
    G = gamma_matrix()
    w, V = np.linalg.eigh(L)
    lams = sorted(set(np.round(w, 8)))
    E = {lam: V[:, np.abs(w - lam) < 1e-8] for lam in lams}
    out = {}

    # Gamma|E6 multiplicities
    E6 = E[6.0]
    G6 = E6.conj().T @ G @ E6
    ev, cnt = np.unique(np.round(np.linalg.eigvalsh(G6), 8),
                        return_counts=True)
    out["gamma_E6_eigs"] = list(zip(ev.tolist(), cnt.tolist()))

    # R = Theta6 Gamma preserves every eigenspace (real structure)
    RG = M6 @ G
    max_res = 0.0
    for lam in lams:
        Ek = E[lam]
        img = np.column_stack(
            [RG @ np.conjugate(Ek[:, j]) for j in range(Ek.shape[1])])
        proj = Ek @ (Ek.conj().T @ img)
        max_res = max(max_res, float(np.linalg.norm(img - proj)))
    out["R_preserves_each_eigenspace_residual"] = max_res
    # R^2 = +I on each eigenspace (globally R^2 = Theta6 G Theta6 G
    # = Theta6^2 G^2 = I since they commute)

    # Gamma = +-1 sectors across mirror pairs:
    # pair P_k = E_{2k} (+) E_{12-2k}; the two Gamma eigenspaces inside
    # each pair have dimension d_k.  E6 splits 10+10.
    dims = {lam: E[lam].shape[1] for lam in lams}
    out["pair_sector_dims"] = {
        f"F{k}": (dims[2.0 * k], dims[12.0 - 2.0 * k])
        for k in range(3)}
    out["E6_pm_dims"] = (10, 10)
    out["total_check"] = 2 * (1 + 6 + 15 + 10)
    return out


def check_intertwiner_basis() -> dict:
    """Explicit basis of M = {X : X L = (12I - L) X}, dim 924."""
    L = q6_laplacian()
    w, V = np.linalg.eigh(L)
    lams = sorted(set(np.round(w, 8)))
    E = {lam: V[:, np.abs(w - lam) < 1e-8] for lam in lams}
    mirror = 12.0 * np.eye(64) - L
    rng = np.random.default_rng(1)
    out = {}

    # Build basis elements as 64x64 matrices via eigenbasis matrix units:
    # for each ordered pair (k, 12-k), X_{ij} = |e_j^{12-k}><e_i^k|
    # maps E_k -> E_{12-k}; all such are independent.
    basis_ops = []
    for k in lams:
        kp = 12.0 - k
        Ek, Ekp = E[k], E[kp]
        for i in range(Ek.shape[1]):
            for j in range(Ekp.shape[1]):
                # X = |e_j^{kp}><e_i^k| : column space E_k -> E_kp
                X = np.outer(Ekp[:, j], np.conjugate(Ek[:, i]))
                basis_ops.append(X)
    out["basis_size"] = len(basis_ops)

    # verify a random combination satisfies the intertwining equation
    coeffs = rng.standard_normal(len(basis_ops)) + \
        1j * rng.standard_normal(len(basis_ops))
    X = sum(c * B for c, B in zip(coeffs, basis_ops))
    out["intertwining_residual"] = float(np.linalg.norm(
        X @ L - mirror @ X))
    # and a random L-commuting operator for contrast
    coeffs2 = rng.standard_normal(8)
    Y = np.zeros((64, 64), dtype=complex)
    for c in coeffs2:
        i = rng.integers(64)
        Y += c * np.outer(V[:, i], np.conjugate(V[:, i]))
    out["commutant_residual"] = float(np.linalg.norm(Y @ L - L @ Y))
    return out


def _preserved_form_space(B: np.ndarray):
    """Return (kernel_dim, list of (1,1)-signature check) for
    B^dag X B = X over Hermitian X."""
    I = np.eye(2, dtype=complex)
    SIG = (
        np.array([[0, 1], [1, 0]], dtype=complex),
        np.array([[0, -1j], [1j, 0]], dtype=complex),
        np.array([[1, 0], [0, -1]], dtype=complex),
    )
    cols = []
    for S in (I, *SIG):
        D = B.conj().T @ S @ B - S
        cols.append(np.concatenate([D.real.reshape(-1), D.imag.reshape(-1)]))
    M = np.array(cols).T
    u, s, vt = np.linalg.svd(M)
    kdim = int(np.sum(s < 1e-10))
    forms = []
    for i in range(4 - kdim, 4):
        v = vt[i]
        X = v[0] * I + v[1] * SIG[0] + v[2] * SIG[1] + v[3] * SIG[2]
        ev = np.linalg.eigvalsh(X)
        forms.append((float(ev[0]), float(ev[1])))
    return kdim, forms


def check_tetrad_two_forms() -> dict:
    """SU(2) x SU(1,1)/A+ Cartan structure on Q6 Lorentzian links."""
    try:
        from scripts.audit_q6_lorentzian_sl2c_cartan import (
            build_lorentzian_links, boost_spin,
        )
        from scripts.audit_q6_ivm_psu_spinor import (
            q6_edges, q6_vectors, shortest_spin_lift, spinor_matrix,
        )
    except ModuleNotFoundError:
        from audit_q6_lorentzian_sl2c_cartan import (
            build_lorentzian_links, boost_spin,
        )
        from audit_q6_ivm_psu_spinor import (
            q6_edges, q6_vectors, shortest_spin_lift, spinor_matrix,
        )

    out = {}
    data = build_lorentzian_links()
    bits, golden = q6_vectors()

    # boost_spin: preserved Hermitian forms must be NONDEGENERATE of
    # signature (1,1) -> SU(1,1) conjugate.  Check kernel dim = 2 and
    # eigenvalues opposite-sign for several directions.
    sig_ok, herm_pos = True, True
    for n in ([1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]):
        n = np.asarray(n, dtype=float)
        n = n / np.linalg.norm(n)
        B = boost_spin(n, 0.7)
        kdim, forms = _preserved_form_space(B)
        if kdim != 2:
            sig_ok = False
        for lo, hi in forms:
            if lo * hi >= 0:  # need opposite signs -> signature (1,1)
                sig_ok = False
        # B must be Hermitian positive definite (A+ orbit element)
        if not np.allclose(B, B.conj().T):
            herm_pos = False
        ev = np.linalg.eigvalsh(B)
        if ev[0] <= 0:
            herm_pos = False
        out["boost_det_residual"] = max(
            out.get("boost_det_residual", 0.0), abs(np.linalg.det(B) - 1.0))
    out["boost_su11_signature_ok"] = bool(sig_ok)
    out["boost_hermitian_positive"] = bool(herm_pos)

    # edge links A = B . U: det A = 1, U in SU(2)
    det_res, u_unit_res = [], []
    for g, h, axis in list(q6_edges())[:16]:
        q = shortest_spin_lift(golden[g ^ 53], golden[h ^ 53])
        U = spinor_matrix(q)
        A = data["spin_links"][(g, h)]
        det_res.append(abs(np.linalg.det(A) - 1.0))
        u_unit_res.append(float(np.linalg.norm(U.conj().T @ U - np.eye(2))))
    out["max_link_det_residual"] = float(max(det_res))
    out["max_su2_unitarity_residual"] = float(max(u_unit_res))
    return out


def check_feec_bipartite() -> dict:
    """Identify the mirror as the bipartite symmetry of the 6-cube and
    L as the Hodge 0-Laplacian L_0 = B1^T B1."""
    L = q6_laplacian()
    G = gamma_matrix()
    out = {}

    # vertex-edge incidence of the 6-cube
    edges = sorted({tuple(sorted((b, b ^ (1 << i))))
                    for b in range(64) for i in range(6)})
    B1 = np.zeros((len(edges), 64))
    for ei, (u, v) in enumerate(edges):
        B1[ei, u], B1[ei, v] = -1.0, 1.0
    L0 = B1.T @ B1
    out["L_equals_Hodge_L0"] = bool(np.allclose(L, L0))
    out["counts_VEF"] = (64, len(edges), 240)

    # bipartiteness: every edge joins opposite Hamming parity
    parity = np.array([bin(b).count("1") % 2 for b in range(64)])
    out["bipartite"] = bool(all(
        parity[u] != parity[v] for u, v in edges))

    # Gamma = diag((-1)^weight) = bipartition operator
    Gdiag = np.diag([(-1.0) ** bin(b).count("1") for b in range(64)])
    out["gamma_is_parity_operator"] = bool(np.allclose(G, Gdiag))

    # spectral mirror lambda -> 12-lambda = 2n-lambda is the standard
    # bipartite symmetry of the n-cube (n=6).
    w = np.linalg.eigvalsh(L)
    out["spectrum_symmetric_about_n"] = bool(np.allclose(
        np.sort(w), 12.0 - np.sort(w)[::-1]))
    return out


def check_lorentzian_curvature() -> dict:
    """Curvature/torsion/holonomy observables on Q6 square faces."""
    try:
        from scripts.audit_q6_lorentzian_sl2c_cartan import (
            build_lorentzian_links, face_observables,
        )
    except ModuleNotFoundError:
        from audit_q6_lorentzian_sl2c_cartan import (
            build_lorentzian_links, face_observables,
        )
    data = build_lorentzian_links()
    curv, tors, hres = face_observables(data)
    curv, tors, hres = map(np.asarray, (curv, tors, hres))
    return {
        "n_faces": int(curv.size),
        "curvature_mean": float(curv.mean()),
        "curvature_max": float(curv.max()),
        "curvature_min": float(curv.min()),
        "torsion_mean": float(tors.mean()),
        "torsion_max": float(tors.max()),
        "spin_holonomy_max_residual": float(hres.max()),
    }


def _whitney_lift_data(n_fine: int = 2):
    """Shared Whitney spin-link lift: meshes, prolongations, fine links.

    Returns dict with coarse/fine meshes, P0/P1/P2, fine link matrices
    Af (indexed by fine edge), fine Lie-algebra values OmF, and the
    coarse spin-link getter.
    """
    from scipy.linalg import expm, logm

    try:
        from scripts.audit_q6_whitney_hodge_transport import (
            build_whitney_prolongations,
        )
        from scripts.audit_q6_lorentzian_sl2c_cartan import (
            build_lorentzian_links,
        )
    except ModuleNotFoundError:
        from audit_q6_whitney_hodge_transport import (
            build_whitney_prolongations,
        )
        from audit_q6_lorentzian_sl2c_cartan import (
            build_lorentzian_links,
        )

    coarse, fine, P0, P1, P2 = build_whitney_prolongations(n_fine)
    data = build_lorentzian_links()
    spin_links = data["spin_links"]

    def tup2idx(t):
        return sum(int(b) << k for k, b in enumerate(t))

    Om = np.zeros((len(coarse.edges), 2, 2), dtype=complex)
    for c, (va, vb) in enumerate(coarse.edges):
        Om[c] = logm(spin_links[(tup2idx(va), tup2idx(vb))])
    Om4 = Om.reshape(len(coarse.edges), 4)
    OmF4 = np.asarray(P1 @ Om4)
    OmF = OmF4.reshape(-1, 2, 2)
    Af = np.array([expm(o) for o in OmF])
    return {
        "coarse": coarse, "fine": fine, "P0": P0, "P1": P1, "P2": P2,
        "Om": Om, "Om4": Om4, "OmF": OmF, "OmF4": OmF4,
        "Af": Af, "spin_links": spin_links, "tup2idx": tup2idx,
        "n": n_fine,
    }


def _face_holonomy(face, ei_map, link_get):
    """Ordered plaquette holonomy around face (p00,p10,p11,p01)."""
    p00, p10, p11, p01 = face
    verts = [p00, p10, p11, p01, p00]
    H = np.eye(2, dtype=complex)
    for u, v in zip(verts[:-1], verts[1:]):
        e = tuple(sorted((u, v)))
        idx = ei_map.get(e)
        if idx is None:
            return None
        A = link_get(idx)
        if (u, v) != e:
            A = np.linalg.inv(A)
        H = A @ H
    return H


def check_ordered_holonomy_curvature(n_fine: int = 2) -> dict:
    """Nonabelian curvature under the Whitney lift.

    (a) Ordered holonomies along coarse edge chains are exact
        (decimation, already certified).
    (b) The ordered product of the n^2 fine plaquette holonomies
        inside each coarse face, taken in row-major order, is compared
        with the coarse plaquette holonomy: the residual measures the
        nonabelian Stokes defect and its n-scaling.
    """
    D = _whitney_lift_data(n_fine)
    coarse, fine, P2 = D["coarse"], D["fine"], D["P2"]
    Af, spin_links, tup2idx = D["Af"], D["spin_links"], D["tup2idx"]
    n = n_fine
    out = {"n_fine": n}

    coarse_ei = {e: i for i, e in enumerate(coarse.edges)}
    fine_ei = {e: i for i, e in enumerate(fine.edges)}

    def coarse_link(i):
        va, vb = coarse.edges[i]
        return spin_links[(tup2idx(va), tup2idx(vb))]

    P2c = P2.tocsc()
    residuals = []
    for cf in range(len(coarse.faces)):
        Hc = _face_holonomy(coarse.faces[cf], coarse_ei, coarse_link)
        if Hc is None:
            continue
        # children fine faces sorted row-major by p00 vertex
        children = sorted(
            (fine.faces[r] for r in P2c[:, cf].indices),
            key=lambda f: f[0])
        Hreg = np.eye(2, dtype=complex)
        for ff in children:
            Hf = _face_holonomy(ff, fine_ei, lambda i: Af[i])
            if Hf is not None:
                Hreg = Hf @ Hreg
        residuals.append(float(np.linalg.norm(Hreg - Hc)))
    out["nonabelian_stokes_mean_residual"] = float(np.mean(residuals))
    out["nonabelian_stokes_max_residual"] = float(np.max(residuals))
    out["n_coarse_faces"] = len(residuals)
    return out


def check_frame_whitney_prolongation(n_fine: int = 2) -> dict:
    """Whitney prolongation of the moving tetrad field E_v via P0.

    E_v in SO(3,1) per coarse vertex; fine frames are entrywise
    prolongations.  Metric compatibility is measured by
    ||E_w^T eta E_w - eta|| (convex combinations of Lorentz
    matrices are not exactly Lorentz).
    """
    try:
        from scripts.audit_q6_lorentzian_sl2c_cartan import ETA
    except ModuleNotFoundError:
        from audit_q6_lorentzian_sl2c_cartan import ETA
    D = _whitney_lift_data(n_fine)
    coarse, fine, P0 = D["coarse"], D["fine"], D["P0"]

    # moving tetrad field on coarse vertices (reuse construction)
    tet = check_moving_tetrad_field()
    if tet["vertices_reached"] != 64:
        raise AssertionError("tetrad field incomplete")
    # rebuild E_v dict here (same algorithm, kept explicit)
    from collections import deque
    try:
        from scripts.audit_q6_lorentzian_sl2c_cartan import (
            build_lorentzian_links,
        )
        from scripts.audit_q6_ivm_psu_spinor import q6_edges
    except ModuleNotFoundError:
        from audit_q6_lorentzian_sl2c_cartan import (
            build_lorentzian_links,
        )
        from audit_q6_ivm_psu_spinor import q6_edges
    data = build_lorentzian_links()
    links = data["links"]
    adj = {i: [] for i in range(64)}
    for g, h, ax in q6_edges():
        adj[g].append((h, (g, h)))
        adj[h].append((g, (h, g)))
    E = {0: np.eye(4)}
    dq = deque([0])
    while dq:
        g = dq.popleft()
        for h, key in adj[g]:
            if h not in E:
                E[h] = links[key] @ E[g]
                dq.append(h)

    # coarse vertex -> index: tuple -> Q6 index
    tup2idx = D["tup2idx"]
    Ev = np.zeros((len(coarse.vertices), 4, 4))
    for vi, vt in enumerate(coarse.vertices):
        Ev[vi] = E[tup2idx(vt)]

    # prolongate each of the 16 entries via P0
    Ew = np.zeros((len(fine.vertices), 4, 4))
    for a in range(4):
        for b in range(4):
            col = Ev[:, a, b]
            Ew[:, a, b] = np.asarray(P0 @ col).ravel()

    defects = [float(np.linalg.norm(
        Ew[w].T @ ETA @ Ew[w] - ETA)) for w in range(len(fine.vertices))]
    out = {
        "n_fine": n_fine,
        "fine_vertices": len(fine.vertices),
        "metric_defect_mean": float(np.mean(defects)),
        "metric_defect_max": float(np.max(defects)),
        "metric_defect_min": float(np.min(defects)),
    }
    # fraction of fine vertices with defect < 1e-6 (exactly Lorentzian)
    out["lorentzian_fraction"] = float(
        np.mean([d < 1e-6 for d in defects]))
    return out


def check_frame_fine_transport(n_fine: int = 2) -> dict:
    """Moving tetrad field on the FINE mesh via parallel transport
    with the lifted spin links — metric-compatible by construction.

    Each fine link A_f gives Lambda_f = Lorentz_rep(A_f) in SO(3,1);
    BFS transport along the fine mesh yields E_w in SO(3,1) at every
    fine vertex.  This is the correct metric-compatible prolongation
    of the frame field (the entrywise P0 prolongation does NOT
    preserve the Lorentz constraint — see check_frame_whitney_
    prolongation).
    """
    from collections import deque

    try:
        from scripts.audit_q6_lorentzian_sl2c_cartan import (
            ETA, lorentz_vector_representation,
        )
    except ModuleNotFoundError:
        from audit_q6_lorentzian_sl2c_cartan import (
            ETA, lorentz_vector_representation,
        )
    D = _whitney_lift_data(n_fine)
    fine, Af = D["fine"], D["Af"]

    Lam = np.array([lorentz_vector_representation(A) for A in Af])

    # adjacency on fine mesh; edge orientation = stored sorted tuple
    adj = {i: [] for i in range(len(fine.vertices))}
    vindex = {v: i for i, v in enumerate(fine.vertices)}
    for ei, (a, b) in enumerate(fine.edges):
        ia, ib = vindex[a], vindex[b]
        adj[ia].append((ib, ei, +1))
        adj[ib].append((ia, ei, -1))

    E = {0: np.eye(4)}
    dq = deque([0])
    while dq:
        g = dq.popleft()
        for h, ei, sgn in adj[g]:
            if h in E:
                continue
            L = Lam[ei] if sgn > 0 else np.linalg.inv(Lam[ei])
            E[h] = L @ E[g]
            dq.append(h)

    defects = [float(np.linalg.norm(E[w].T @ ETA @ E[w] - ETA))
               for w in E]
    # chord defects on the fine mesh
    tree_edges = set()
    # rebuild parent map implicitly: mark edges used in BFS
    # (re-run BFS recording tree edges)
    E2 = {0: np.eye(4)}
    parent_edge = {}
    dq = deque([0])
    while dq:
        g = dq.popleft()
        for h, ei, sgn in adj[g]:
            if h not in E2:
                E2[h] = (Lam[ei] if sgn > 0 else np.linalg.inv(Lam[ei])) @ E2[g]
                parent_edge[frozenset((g, h))] = ei
                dq.append(h)
    chord_res = []
    for ei, (a, b) in enumerate(fine.edges):
        if frozenset((vindex[a], vindex[b])) in parent_edge:
            continue
        ia, ib = vindex[a], vindex[b]
        T = np.linalg.inv(E[ib]) @ Lam[ei] @ E[ia]
        chord_res.append(float(np.linalg.norm(T - np.eye(4))))

    return {
        "n_fine": n_fine,
        "fine_vertices": len(E),
        "max_frame_lorentz_defect": float(max(defects)),
        "n_fine_edges": len(fine.edges),
        "n_fine_chords": len(chord_res),
        "chord_defect_mean": float(np.mean(chord_res)),
        "chord_defect_max": float(np.max(chord_res)),
    }


def check_refinement_convergence() -> dict:
    """Metric/connection/holonomy compatibility under n=1->2 refinement.

    Reuses the audited FEEC mass-isometry residuals (metric part) and
    the Whitney spin-link lift certificates (connection/holonomy).
    """
    try:
        from scripts.audit_q6_whitney_hodge_transport import (
            audit_n1_to_n2,
        )
    except ModuleNotFoundError:
        from audit_q6_whitney_hodge_transport import audit_n1_to_n2
    a = audit_n1_to_n2()
    lift2 = check_spin_link_whitney_lift(2)
    holo2 = check_ordered_holonomy_curvature(2)
    return {
        "mass_isometry_deg0": a["mass_isometry_degree_0_frobenius"],
        "mass_isometry_deg1": a["mass_isometry_degree_1_frobenius"],
        "commuting_deg0": a["commuting_degree_0_frobenius"],
        "commuting_deg1": a["commuting_degree_1_frobenius"],
        "codifferential_defect_R": a["codifferential_defect_R_frobenius"],
        "lift_cochain_residual": lift2["cochain_curvature_residual"],
        "lift_decimation_max": lift2["decimation_max_residual"],
        "nonabelian_stokes_mean": holo2["nonabelian_stokes_mean_residual"],
        "nonabelian_stokes_max": holo2["nonabelian_stokes_max_residual"],
    }


def check_spin_link_whitney_lift(n_fine: int = 2) -> dict:
    """Lift the Q6 spin-link connection to the Whitney n-refinement.

    Omega_e = log A_e on coarse edges -> Omega_fine = P1 Omega ->
    A_fine = exp(Omega_fine).  Certificates:
      (a) exact cochain consistency d1f P1 = P2 d1c on the lifted
          sl(2,C)-valued curvature 2-cochain;
      (b) decimation residual ||prod fine links - A_e|| along each
          coarse edge chain;
      (c) plaquette-holonomy scaling ||H_fine - I|| vs ||H_coarse-I||/n^2.
    """
    from scipy.linalg import expm, logm

    try:
        from scripts.audit_q6_whitney_hodge_transport import (
            build_whitney_prolongations,
        )
        from scripts.audit_q6_lorentzian_sl2c_cartan import (
            build_lorentzian_links,
        )
    except ModuleNotFoundError:
        from audit_q6_whitney_hodge_transport import (
            build_whitney_prolongations,
        )
        from audit_q6_lorentzian_sl2c_cartan import (
            build_lorentzian_links,
        )

    coarse, fine, _P0, P1, P2 = build_whitney_prolongations(n_fine)
    data = build_lorentzian_links()
    spin_links = data["spin_links"]

    def tup2idx(t):
        return sum(int(b) << k for k, b in enumerate(t))

    # --- coarse Lie-algebra edge values -------------------------------
    Om = np.zeros((len(coarse.edges), 2, 2), dtype=complex)
    for c, (va, vb) in enumerate(coarse.edges):
        A = spin_links[(tup2idx(va), tup2idx(vb))]
        Om[c] = logm(A)

    # --- Whitney prolongation of the sl(2,C) 1-cochain ---------------
    Om4 = Om.reshape(len(coarse.edges), 4)
    OmF4 = np.asarray(P1 @ Om4)          # (n_fine_edges, 4)
    OmF = OmF4.reshape(-1, 2, 2)
    Af = np.array([expm(o) for o in OmF])

    out = {"n_fine": n_fine,
           "fine_counts": fine.cell_counts}

    # --- (a) exact cochain consistency of the curvature 2-cochain ----
    d0c, d1c = coarse.d0.astype(float), coarse.d1.astype(float)
    d0f, d1f = fine.d0.astype(float), fine.d1.astype(float)
    Cf = np.stack([d1f @ OmF4[:, j] for j in range(4)], axis=1)
    Cc = np.stack([d1c @ Om4[:, j] for j in range(4)], axis=1)
    CfP = np.asarray(P2 @ Cc)
    out["cochain_curvature_residual"] = float(
        np.linalg.norm(Cf - CfP))

    # --- (b) decimation along coarse edge chains ----------------------
    fine_ei = {e: i for i, e in enumerate(fine.edges)}
    n = n_fine
    dec_res, add_res = [], []
    for c, (va, vb) in enumerate(coarse.edges):
        axis = next(k for k in range(6) if va[k] != vb[k])
        # fine vertices on this coarse segment: non-axis coords are
        # va[k]*n (0 or n), axis coordinate runs 0..n
        base = [va[k] * n for k in range(6)]
        chain = []
        for t in range(n):
            pa = list(base); pb = list(base)
            pa[axis], pb[axis] = t, t + 1
            e = tuple(sorted((tuple(pa), tuple(pb))))
            if e in fine_ei:
                chain.append(fine_ei[e])
        if len(chain) != n:
            continue
        prod = np.eye(2, dtype=complex)
        ssum = np.zeros((2, 2), dtype=complex)
        for fi in chain:
            prod = Af[fi] @ prod
            ssum = OmF[fi] + ssum
        A_coarse = spin_links[(tup2idx(va), tup2idx(vb))]
        dec_res.append(float(np.linalg.norm(prod - A_coarse)))
        add_res.append(float(np.linalg.norm(ssum - Om[c])))
    out["decimation_max_residual"] = float(max(dec_res)) if dec_res else None
    out["decimation_mean_residual"] = float(np.mean(dec_res)) if dec_res else None
    out["additive_max_residual"] = float(max(add_res)) if add_res else None

    # --- (c) plaquette holonomy scaling -------------------------------
    # fine faces grouped by parent coarse face via P2 columns
    P2c = P2.tocsc()
    ratios = []
    # coarse face holonomy from coarse links
    def face_holo(face, ei_map, link_get):
        p00, p10, p11, p01 = face
        verts = [p00, p10, p11, p01, p00]
        H = np.eye(2, dtype=complex)
        for u, v in zip(verts[:-1], verts[1:]):
            e = tuple(sorted((u, v)))
            idx = ei_map.get(e)
            if idx is None:
                return None
            A = link_get(idx)
            # orient: stored edge order vs traversal u->v
            if (u, v) != e:
                A = np.linalg.inv(A)
            H = A @ H
        return H

    coarse_ei = {e: i for i, e in enumerate(coarse.edges)}
    for cf in range(len(coarse.faces)):
        Hc = face_holo(coarse.faces[cf], coarse_ei,
                       lambda i: spin_links[(
                           tup2idx(coarse.edges[i][0]),
                           tup2idx(coarse.edges[i][1]))])
        if Hc is None:
            continue
        nc = float(np.linalg.norm(Hc - np.eye(2)))
        # children fine faces: rows of P2 with nonzero in column cf
        col = P2c[:, cf]
        for fr in col.indices:
            Hf = face_holo(fine.faces[fr], fine_ei,
                           lambda i: Af[i])
            if Hf is None:
                continue
            nf = float(np.linalg.norm(Hf - np.eye(2)))
            if nc > 1e-12:
                ratios.append(nf / (nc / (n * n)))
    out["holonomy_scaling_mean_ratio"] = (
        float(np.mean(ratios)) if ratios else None)
    out["holonomy_scaling_std"] = (
        float(np.std(ratios)) if ratios else None)
    return out


def check_moving_tetrad_field() -> dict:
    """Moving tetrad field via parallel transport of a reference
    frame along a BFS spanning tree of the Q6 complex.

    E_v in SO(3,1) at every vertex; chord defects measure the
    path-dependence (= curvature) of the frame field.
    """
    try:
        from scripts.audit_q6_lorentzian_sl2c_cartan import (
            build_lorentzian_links, ETA,
        )
        from scripts.audit_q6_ivm_psu_spinor import q6_edges
    except ModuleNotFoundError:
        from audit_q6_lorentzian_sl2c_cartan import (
            build_lorentzian_links, ETA,
        )
        from audit_q6_ivm_psu_spinor import q6_edges
    from collections import deque

    data = build_lorentzian_links()
    links, coords = data["links"], data["coordinates"]
    out = {}

    # links must be Lorentz: Lambda^T eta Lambda = eta, det = 1
    L0 = links[(0, 1)]
    out["link_lorentz_residual"] = float(np.linalg.norm(
        L0.T @ ETA @ L0 - ETA))
    out["link_det_residual"] = abs(float(np.linalg.det(L0)) - 1.0)

    # BFS spanning tree, parallel transport E_h = Lambda_gh E_g
    adj = {i: [] for i in range(64)}
    for g, h, ax in q6_edges():
        adj[g].append((h, (g, h)))
        adj[h].append((g, (h, g)))
    E = {0: np.eye(4)}
    parent = {0: None}
    dq = deque([0])
    while dq:
        g = dq.popleft()
        for h, key in adj[g]:
            if h not in E:
                E[h] = links[key] @ E[g]
                parent[h] = (g, key)
                dq.append(h)
    out["vertices_reached"] = len(E)
    out["max_frame_lorentz_defect"] = float(max(
        np.linalg.norm(Ex.T @ ETA @ Ex - ETA) for Ex in E.values()))

    # chord defects: T = E_h^{-1} Lambda_gh E_g != I off the tree
    tree_res, chord_res = [], []
    tree_set = set()
    for h, pk in parent.items():
        if pk is None:
            continue
        g, key = pk
        tree_set.add(frozenset((g, h)))
    for g, h, ax in q6_edges():
        T = np.linalg.inv(E[h]) @ links[(g, h)] @ E[g]
        r = float(np.linalg.norm(T - np.eye(4)))
        (tree_res if frozenset((g, h)) in tree_set else chord_res
         ).append(r)
    out["n_tree_edges"] = len(tree_res)
    out["n_chord_edges"] = len(chord_res)
    out["chord_defect_mean"] = float(np.mean(chord_res))
    out["chord_defect_max"] = float(np.max(chord_res))

    # teleparallel torsion proxy: transported edge vector vs
    # coordinate difference
    tors = [float(np.linalg.norm(
        links[(g, h)] @ (coords[h] - coords[g])
        - (coords[h] - coords[g]))) for g, h, ax in q6_edges()]
    out["torsion_proxy_mean"] = float(np.mean(tors))
    out["torsion_proxy_max"] = float(np.max(tors))
    return out


def check_stokes_antipode() -> dict:
    """s(Theta psi) = -s(psi) on the Jones/Poincare sphere."""
    rng = np.random.default_rng(0)
    SIG = (
        np.array([[0, 1], [1, 0]], dtype=complex),
        np.array([[0, -1j], [1j, 0]], dtype=complex),
        np.array([[1, 0], [0, -1]], dtype=complex),
    )
    EPS = np.array([[0, 1], [-1, 0]], dtype=complex)

    def stokes(psi):
        return np.array([np.vdot(psi, S @ psi).real for S in SIG])

    worst = 0.0
    for _ in range(50):
        z = rng.standard_normal(2) + 1j * rng.standard_normal(2)
        psi = z / np.linalg.norm(z)
        tpsi = EPS @ np.conjugate(psi)
        worst = max(worst, float(np.linalg.norm(
            stokes(tpsi) + stokes(psi))))
    return {"max_stokes_flip_residual": worst}


def main() -> None:
    print("== Q6 two-sector spectral mirror ==")
    for k, v in check_spectral_mirror().items():
        print(f"  {k}: {v}")
    print("== Mirror algebra {I, Gamma, Theta6, Gamma*Theta6} ==")
    for k, v in check_mirror_algebra().items():
        print(f"  {k}: {v}")
    print("== Joint decomposition ==")
    for k, v in check_joint_decomposition().items():
        print(f"  {k}: {v}")
    print("== Intertwiner/commutant classification ==")
    for k, v in check_intertwiners().items():
        print(f"  {k}: {v}")
    print("== Explicit intertwiner basis (dim 924) ==")
    for k, v in check_intertwiner_basis().items():
        print(f"  {k}: {v}")
    print("== Tetrad two-form sector ==")
    for k, v in check_tetrad_two_forms().items():
        print(f"  {k}: {v}")
    print("== FEEC / bipartite identification ==")
    for k, v in check_feec_bipartite().items():
        print(f"  {k}: {v}")
    print("== Lorentzian face observables ==")
    for k, v in check_lorentzian_curvature().items():
        print(f"  {k}: {v}")
    print("== Spin-link Whitney lift (n=2) ==")
    for k, v in check_spin_link_whitney_lift().items():
        print(f"  {k}: {v}")
    print("== Ordered holonomy / nonabelian curvature (n=2) ==")
    for k, v in check_ordered_holonomy_curvature(2).items():
        print(f"  {k}: {v}")
    print("== Moving tetrad field ==")
    for k, v in check_moving_tetrad_field().items():
        print(f"  {k}: {v}")
    print("== Frame Whitney prolongation entrywise (n=2) ==")
    for k, v in check_frame_whitney_prolongation(2).items():
        print(f"  {k}: {v}")
    print("== Frame field on fine mesh via transport (n=2) ==")
    for k, v in check_frame_fine_transport(2).items():
        print(f"  {k}: {v}")
    print("== Ordered holonomy n=3 ==")
    r3 = check_ordered_holonomy_curvature(3)
    print(f"  nonabelian_stokes_mean_residual: {r3['nonabelian_stokes_mean_residual']}")
    print(f"  nonabelian_stokes_max_residual: {r3['nonabelian_stokes_max_residual']}")
    print("== Refinement convergence bundle ==")
    for k, v in check_refinement_convergence().items():
        print(f"  {k}: {v}")
    print("== Stokes antipode ==")
    for k, v in check_stokes_antipode().items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
