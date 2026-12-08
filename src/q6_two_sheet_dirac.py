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


def derive_q6_spin_links_from_lorentz_connection(
    positions,
    lorentz_connection_lower,
    barbero_immirzi=1.0,
    antisymmetry_tolerance=1e-10,
):
    """Derive SU(2) Ashtekar-Barbero edge transports from sampled Lorentz omega.

    Inputs
    ------
    positions:
        (64,3) or (2,64,3) spatial coordinates in a common time gauge.
    lorentz_connection_lower:
        omega_{ab mu} sampled at each edge midpoint, shape (2,192,4,4,4).
        The first two indices are Lorentz-lowered and must be antisymmetric.
        Coordinate index mu=0,1,2,3; the supplied graph edge has dx^0=0.
    barbero_immirzi:
        Real Barbero-Immirzi parameter gamma.

    Convention
    ----------
    This adapter adopts the repository convention
        Gamma^i = -1/2 epsilon^i_jk omega^{jk},
        K^i = -omega^{0i},
        A^i = Gamma^i + gamma K^i.
    With eta=(-,+,+,+) and omega_lower=omega_{ab}, this is
        Gamma^i = -1/2 epsilon^i_jk omega_lower[j,k],
        K^i = +omega_lower[0,i].
    The returned link is the transporter from endpoint j back to i, matching
    the (i,j) Hamiltonian block which multiplies psi_j. Midpoint quadrature is
    used; no path ordering error estimate is claimed.

    This is the time-gauge SU(2) Ashtekar-Barbero reduction, not the full
    Spin(1,3) holonomy. It assumes a common spatial triad/time gauge along
    each edge and a declared coframe coordinate chart.
    """
    x, data, _lengths, _tangents = _validate_positions(positions)
    omega = np.asarray(lorentz_connection_lower, dtype=float)
    if omega.shape != (2, 192, 4, 4, 4) or not np.all(np.isfinite(omega)):
        raise ValueError("lorentz_connection_lower must be finite with shape (2,192,4,4,4)")
    gamma = float(barbero_immirzi)
    if not np.isfinite(gamma):
        raise ValueError("barbero_immirzi must be finite")
    if not np.isfinite(antisymmetry_tolerance) or antisymmetry_tolerance <= 0:
        raise ValueError("antisymmetry_tolerance must be positive and finite")

    antisymmetry = omega + omega.swapaxes(2, 3)
    antisymmetry_residual = float(np.max(np.abs(antisymmetry)))
    if antisymmetry_residual > antisymmetry_tolerance:
        raise ValueError("Lorentz connection must be antisymmetric in its lowered Lorentz indices")

    pauli = (
        np.array([[0, 1], [1, 0]], dtype=complex),
        np.array([[0, -1j], [1j, 0]], dtype=complex),
        np.array([[1, 0], [0, -1]], dtype=complex),
    )
    epsilon = np.zeros((3, 3, 3), dtype=float)
    epsilon[0, 1, 2] = epsilon[1, 2, 0] = epsilon[2, 0, 1] = 1.0
    epsilon[0, 2, 1] = epsilon[2, 1, 0] = epsilon[1, 0, 2] = -1.0

    links = np.empty((2, 192, 2, 2), dtype=complex)
    integrated_barbero = np.zeros((2, 192, 3), dtype=float)
    edges = data["edges"]
    for s in range(2):
        for e, (i, j, _direction) in enumerate(edges):
            dx = np.zeros(4, dtype=float)
            dx[1:] = x[s, j] - x[s, i]
            omega_edge = np.einsum("abm,m->ab", omega[s, e], dx)
            rotation = np.array([
                -0.5 * sum(epsilon[a, b, k] * omega_edge[b + 1, k + 1]
                           for b in range(3) for k in range(3))
                for a in range(3)
            ])
            boost = np.array([omega_edge[0, a + 1] for a in range(3)])
            a_integral = rotation + gamma * boost
            integrated_barbero[s, e] = a_integral
            magnitude = float(np.linalg.norm(a_integral))
            if magnitude < 1e-14:
                links[s, e] = np.eye(2, dtype=complex)
            else:
                generator = sum(a_integral[k] * pauli[k] for k in range(3))
                links[s, e] = (
                    np.cos(0.5 * magnitude) * np.eye(2, dtype=complex)
                    - 1j * np.sin(0.5 * magnitude) * generator / magnitude
                )

    return {
        "spin_links": _validate_spin_links(links),
        "integrated_ashtekar_barbero": integrated_barbero,
        "lorentz_antisymmetry_residual": antisymmetry_residual,
        "quadrature": "edge-midpoint, single-sample",
        "connection_reduction": "time-gauge SU(2) Ashtekar-Barbero",
        "link_orientation": "j-to-i, compatible with Hamiltonian block H[i,j]",
        "barbero_immirzi": gamma,
        "epistemic_scope": (
            "Derived from supplied midpoint samples of omega_lower under the "
            "declared time-gauge convention; not a full Spin(1,3) holonomy."
        ),
    }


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
    lorentz_connection_lower=None,
    barbero_immirzi=1.0,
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
        Optional explicit SU(2) parallel transports, shape (2,192,2,2).
    lorentz_connection_lower:
        Optional omega_{IJ mu} samples, shape (2,192,4,4,4), at edge
        midpoints. If supplied, derive time-gauge Ashtekar-Barbero links.
        Cannot be supplied together with spin_links.
    barbero_immirzi:
        Real Barbero-Immirzi parameter used in A=Gamma+gamma*K.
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
    if spin_links is not None and lorentz_connection_lower is not None:
        raise ValueError("provide spin_links or lorentz_connection_lower, not both")
    link_derivation = None
    if lorentz_connection_lower is not None:
        link_derivation = derive_q6_spin_links_from_lorentz_connection(
            x, lorentz_connection_lower, barbero_immirzi=barbero_immirzi
        )
        links = link_derivation["spin_links"]
    elif spin_links is None:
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
        "link_derivation": link_derivation,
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
                "the supplied Lorentz-connection samples, time-gauge Ashtekar-Barbero reduction, and embeddings",
            ],
            "not_established": [
                "full local Spin(1,3) covariance or the complete Lorentzian Dirac operator",
                "path-ordered Lorentz holonomies beyond the midpoint approximation",
                "intrinsic two-dimensional horizon Dirac operator",
                "absence of fermion doublers on this irregular finite graph",
                "a continuum limit or recovery of the Standard Model",
                "a derivation of fermion spin from the PSU",
                "LQG Hamiltonian/diffeomorphism constraint solution",
                "a physical Planck-scale calibration of edge lengths",
            ],
        },
    }
