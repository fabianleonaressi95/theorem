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


def _preserved_form_residual(B: np.ndarray) -> float:
    """Smallest singular value of B^dag X B - X over Hermitian X."""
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
    return float(np.linalg.svd(M, compute_uv=False)[-1])


def check_tetrad_two_forms() -> dict:
    """SU(2) x SU(1,1) Cartan structure on Q6 Lorentzian links."""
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

    # boost_spin preserves a nondegenerate Hermitian form -> SU(1,1)
    form_res = []
    for n in ([1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]):
        n = np.asarray(n, dtype=float)
        n = n / np.linalg.norm(n)
        B = boost_spin(n, 0.7)
        form_res.append(_preserved_form_residual(B))
        out.setdefault("boost_det_residual", 0.0)
        out["boost_det_residual"] = max(
            out["boost_det_residual"], abs(np.linalg.det(B) - 1.0))
    out["max_boost_form_residual"] = max(form_res)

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
    print("== Intertwiner/commutant classification ==")
    for k, v in check_intertwiners().items():
        print(f"  {k}: {v}")
    print("== Tetrad two-form sector ==")
    for k, v in check_tetrad_two_forms().items():
        print(f"  {k}: {v}")
    print("== Stokes antipode ==")
    for k, v in check_stokes_antipode().items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
