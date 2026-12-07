"""Four-component graph Dirac Hamiltonian on the two-sheet Q6 graph.

The 64 Q6 vertices are configurations in T x T (8 x 8), not six physical
spacetime coordinates. Edge tangents are taken from supplied R^3 embeddings.
The operator is therefore an ambient 3+1 Dirac Hamiltonian sampled on Q6;
it is not yet the intrinsic Dirac operator of a 2-surface or a full SL(2,C)
Lorentz-covariant discretization.

Spin links are SU(2) lifts in a common spatial tetrad and act identically on
the upper/lower two-component blocks of a Dirac spinor. The Wilson graph
Laplacian is a regulator ansatz; absence of doublers is not assumed.
"""
from __future__ import annotations

import numpy as np

from src.rgs_q6_equivariant_cochains import build_q6_cochain_complex


def dirac_matrices():
    """Return Hermitian alpha_i and beta in the standard Dirac basis."""
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
    sz = np.array([[1, 0], [0, -1]], dtype=complex)
    zero = np.zeros((2, 2), dtype=complex)
    alpha = tuple(np.block([[zero, s], [s, zero]]) for s in (sx, sy, sz))
    beta = np.block([[np.eye(2), zero], [zero, -np.eye(2)]])
    return alpha, beta


def q6_mode_basis():
    """Orthonormal vertex basis ordered as 1 + 7 + 7 + 49.

    Vertex labels are (u << 3) | v, with u,v in {0,...,7}.
    The two 7-dimensional factors are the zero-sum subspaces of each
    trigram's 8-dimensional configuration space.
    """
    q0 = np.ones((8, 1), dtype=float) / np.sqrt(8.0)
    seed = np.vstack((np.eye(7), -np.ones((1, 7))))
    q7, _ = np.linalg.qr(seed, mode="reduced")
    basis = np.column_stack((
        np.kron(q0, q0),
        np.kron(q7, q0),
        np.kron(q0, q7),
        np.kron(q7, q7),
    ))
    if basis.shape != (64, 64) or not np.allclose(basis.T @ basis, np.eye(64), atol=1e-12):
        raise ArithmeticError("Q6 1+7+7+49 mode basis is not orthonormal")
    return basis


def _validate_spin_links(links, tolerance=1e-10):
    U = np.asarray(links, dtype=complex)
    if U.shape != (2, 192, 2, 2):
        raise ValueError("spin_links must have shape (2,192,2,2)")
    if not np.all(np.isfinite(U)):
        raise ValueError("spin_links must be finite")
    eye = np.eye(2, dtype=complex)
    for s in range(2):
        for e in range(192):
            u = U[s, e]
            if not np.allclose(u.conj().T @ u, eye, atol=tolerance, rtol=tolerance):
                raise ValueError("every spin link must be unitary")
            if not np.allclose(np.linalg.det(u), 1.0, atol=tolerance, rtol=tolerance):
                raise ValueError("every spin link must lie in SU(2)")
    return U


def _spin_lift(u):
    """Spin(3) fundamental lift acting on both Dirac two-spinor blocks."""
    out = np.zeros((4, 4), dtype=complex)
    out[:2, :2] = u
    out[2:, 2:] = u
    return out


def _validate_positions(positions, tolerance=1e-12):
    x = np.asarray(positions, dtype=float)
    if x.shape == (64, 3):
        x = np.broadcast_to(x, (2, 64, 3)).copy()
    if x.shape != (2, 64, 3) or not np.all(np.isfinite(x)):
        raise ValueError("positions must have shape (64,3) or (2,64,3)")
    data = build_q6_cochain_complex()
    edges = data["edges"]
    lengths = np.empty((2, 192), dtype=float)
    tangents = np.empty((2, 192, 3), dtype=float)
    for s in range(2):
        for e, (i, j, _direction) in enumerate(edges):
            delta = x[s, j] - x[s, i]
            length = float(np.linalg.norm(delta))
            if length <= tolerance:
                raise ValueError("Q6 edge has zero or degenerate embedded length")
            lengths[s, e] = length
            tangents[s, e] = delta / length
    return x, data, lengths, tangents


def _build_one_sheet_hamiltonian(positions, edges, lengths, tangents, links,
                                  mass, wilson_r, hbar, c):
    alpha, beta = dirac_matrices()
    n_dof = 64 * 4
    H = np.zeros((n_dof, n_dof), dtype=complex)
    eye4 = np.eye(4, dtype=complex)
    for v in range(64):
        sl = slice(4 * v, 4 * (v + 1))
        H[sl, sl] += mass * c**2 * beta

    for e, (i, j, _direction) in enumerate(edges):
        ell = lengths[e]
        n = tangents[e]
        alpha_n = sum(n[k] * alpha[k] for k in range(3))
        U4 = _spin_lift(links[e])
        si = slice(4 * i, 4 * (i + 1))
        sj = slice(4 * j, 4 * (j + 1))

        # Central covariant difference. The reverse block is set by adjoint,
        # making Hermiticity exact up to floating-point assembly.
        kinetic_ij = -1j * hbar * c / (2.0 * ell) * (alpha_n @ U4)
        H[si, sj] += kinetic_ij
        H[sj, si] += kinetic_ij.conj().T

        # Positive covariant graph Laplacian (Wilson regulator).
        w = wilson_r * hbar * c / (2.0 * ell)
        H[si, si] += w * eye4
        H[sj, sj] += w * eye4
        H[si, sj] -= w * U4
        H[sj, si] -= w * U4.conj().T

    return H


def _sector_block_norms(H, mode_basis):
    """Frobenius norms of all 4x4 blocks in the 1+7+7+49 decomposition."""
    transform = np.kron(mode_basis, np.eye(4, dtype=complex))
    hm = transform.conj().T @ H @ transform
    sizes = (1, 7, 7, 49)
    labels = ("base_1", "upper_7", "lower_7", "mixed_49")
    offsets = np.cumsum((0,) + tuple(4 * n for n in sizes))
    norms = {}
    for a, la in enumerate(labels):
        norms[la] = {}
        for b, lb in enumerate(labels):
            block = hm[offsets[a]:offsets[a + 1], offsets[b]:offsets[b + 1]]
            norms[la][lb] = float(np.linalg.norm(block, ord="fro"))
    return norms


def build_q6_two_sheet_dirac(
    positions,
    spin_links=None,
    mass=0.0,
    wilson_r=1.0,
    sheet_coupling=0.0,
    hbar=1.0,
    c=1.0,
    hermiticity_tolerance=1e-10,
):
    """Build the 512x512 two-sheet Dirac-Wilson Hamiltonian.

    Parameters
    ----------
    positions:
        (64,3) common embedding or (2,64,3) independent sheet embeddings.
        Coordinates and hbar,c,mass must use a consistent unit system.
    spin_links:
        Optional SU(2) parallel transports, shape (2,192,2,2), one per
        oriented Q6 edge (i<j) and sheet. They are lifted to Spin(3) and act
        on both Weyl blocks. Identity links are the flat benchmark.
    mass:
        Dirac mass in the chosen units.
    wilson_r:
        Nonnegative Wilson regulator parameter.
    sheet_coupling:
        Nonnegative energy mu in mu(I-S_sheet); symmetric sheet states receive
        zero shift and antisymmetric states receive 2*mu when H+=H-.
    hbar,c:
        Positive constants. Defaults use natural units hbar=c=1.
    """
    mass = float(mass)
    wilson_r = float(wilson_r)
    mu = float(sheet_coupling)
    hbar = float(hbar)
    c = float(c)
    if not np.all(np.isfinite([mass, wilson_r, mu, hbar, c])):
        raise ValueError("all scalar parameters must be finite")
    if wilson_r < 0 or mu < 0 or hbar <= 0 or c <= 0:
        raise ValueError("wilson_r and sheet_coupling must be nonnegative; hbar,c positive")

    x, data, lengths, tangents = _validate_positions(positions)
    edges = data["edges"]
    if spin_links is None:
        links = np.broadcast_to(
            np.eye(2, dtype=complex), (2, 192, 2, 2)
        ).copy()
    else:
        links = _validate_spin_links(spin_links)

    sheets = []
    for s in range(2):
        sheets.append(_build_one_sheet_hamiltonian(
            x[s], edges, lengths[s], tangents[s], links[s],
            mass, wilson_r, hbar, c
        ))

    eye256 = np.eye(256, dtype=complex)
    Hpp = sheets[0] + mu * eye256
    Hmm = sheets[1] + mu * eye256
    Hpm = -mu * eye256
    H = np.block([[Hpp, Hpm], [Hpm, Hmm]])

    hermiticity_residual = float(np.linalg.norm(H - H.conj().T, ord="fro"))
    if hermiticity_residual > hermiticity_tolerance * max(1.0, np.linalg.norm(H, ord="fro")):
        raise ArithmeticError("assembled two-sheet Dirac Hamiltonian is not Hermitian")

    basis = q6_mode_basis()
    sector_norms = {
        "PSU": _sector_block_norms(sheets[0], basis),
        "AntiTwin": _sector_block_norms(sheets[1], basis),
        "intersheet": _sector_block_norms(Hpm, basis),
    }
    identical_sheets = bool(np.allclose(sheets[0], sheets[1], atol=1e-12, rtol=1e-12))

    return {
        "hamiltonian": H,
        "hamiltonian_by_sheet": np.asarray(sheets),
        "edge_lengths": lengths,
        "edge_tangents": tangents,
        "q6_edges": edges,
        "mode_basis": basis,
        "mode_sector_dimensions": {"base_1": 1, "upper_7": 7, "lower_7": 7, "mixed_49": 49},
        "sector_block_frobenius_norms": sector_norms,
        "dimension": int(H.shape[0]),
        "hermiticity_residual": hermiticity_residual,
        "identical_sheet_operators": identical_sheets,
        "sheet_exchange_prediction": (
            "For identical sheet operators, the symmetric sector has H_Q6 "
            "and the antisymmetric sector has H_Q6 + 2*mu*I."
        ),
        "epistemic_scope": {
            "exact": [
                "Q6 has 64 vertices and 192 edges in the supplied cubical graph",
                "the 1+7+7+49 orthogonal mode decomposition",
                "Hermiticity of the assembled finite matrix",
                "positive semidefiniteness of the covariant Wilson graph Laplacian",
                "the 2*mu antisymmetric sheet shift for identical sheets",
            ],
            "model_dependent": [
                "the ambient embedded-edge Dirac hopping prescription",
                "the Wilson graph regulator and its parameter",
                "the PSU-AntiTwin sheet coupling mu",
                "the supplied SU(2) spin-connection links and embeddings",
            ],
            "not_established": [
                "full local Spin(1,3) covariance or the complete Lorentzian Dirac operator",
                "intrinsic two-dimensional horizon Dirac operator",
                "absence of fermion doublers on this irregular finite graph",
                "a continuum limit or recovery of the Standard Model",
                "a derivation of fermion spin from the PSU",
                "LQG Hamiltonian/diffeomorphism constraint solution",
                "a physical Planck-scale calibration of edge lengths",
            ],
        },
    }
