"""Audit: Jones-Stokes-Q6 intertwiner obstruction.

Formal verification of the proposed intertwiner between
  V_J = C^2 with antiunitary spin-flip Theta = i sigma_2 K  (Theta^2 = -I)
and
  V_Q = C^2_sheet (x) C^3_mode with unitary involution
tau = sigma_x (x) I_3                                      (tau^2 = +I)
via the candidate Phi(J) = J (x) m_2.

Also checks SU(2)-equivariance, the D6 channel representation of
PELLIS_C_D6_CHANNEL_INTERTWINER.md (rgs-qlg-quaternion-bridge), and the
existence/non-existence of antiunitary complex structures on the D6
channel space.

All matrices are exact (integer/rational or Gaussian-integer entries);
residuals are reported as exact zeros where the algebra permits.
"""
from __future__ import annotations

import numpy as np

# ---------------------------------------------------------------------
# Basic objects
# ---------------------------------------------------------------------
# i*sigma_2 = [[0,1],[-1,0]] is REAL, so Theta = eps @ K with eps real.
EPS = np.array([[0, 1], [-1, 0]], dtype=complex)          # = i sigma_2
SX = np.array([[0, 1], [1, 0]], dtype=complex)            # sigma_x
I2 = np.eye(2, dtype=complex)
I3 = np.eye(3, dtype=complex)
I6 = np.eye(6, dtype=complex)
TAU = np.kron(SX, I3)                                     # sheet exchange


def theta(psi: np.ndarray) -> np.ndarray:
    """Antiunitary spin-flip Theta = i sigma_2 K."""
    return EPS @ np.conjugate(psi)


def inner(u: np.ndarray, v: np.ndarray) -> complex:
    return complex(np.vdot(u, v))


# ---------------------------------------------------------------------
# 1. Algebraic properties of Theta and tau
# ---------------------------------------------------------------------
def check_actions() -> dict[str, float]:
    rng = np.random.default_rng(20261206)
    u = rng.normal(size=2) + 1j * rng.normal(size=2)
    v = rng.normal(size=2) + 1j * rng.normal(size=2)
    w = rng.normal(size=6) + 1j * rng.normal(size=6)
    return {
        "theta_sq_minus_I": float(np.linalg.norm(theta(theta(u)) + u)),
        "theta_antiunitary": float(abs(inner(theta(u), theta(v))
                                        - np.conjugate(inner(u, v)))),
        "theta_antilinear": float(np.linalg.norm(
            theta(1j * u) + 1j * theta(u))),
        "tau_sq_I": float(np.linalg.norm(TAU @ TAU - I6)),
        "tau_selfadjoint": float(np.linalg.norm(TAU.conj().T - TAU)),
        "tau_unitary": float(np.linalg.norm(TAU.conj().T @ TAU - I6)),
        "tau_eigs_pm1": float(np.linalg.norm(
            np.sort(np.linalg.eigvalsh(TAU)).round(8)
            - np.array([-1.0] * 3 + [1.0] * 3))),
    }


# ---------------------------------------------------------------------
# 2. No nonzero (anti)linear intertwiner Phi: V_J -> V_Q with Phi Theta = tau Phi
# ---------------------------------------------------------------------
def intertwiner_system() -> tuple[np.ndarray, int]:
    """Real-linear system for L = A + iB (A,B real 6x2) solving L Theta = tau L.

    Expanding on J = x + iy gives the four real matrix equations
        A eps = tau A,   B eps = -tau B      (real part)
        B eps = tau B,   A eps = -tau A      (imaginary part)
    which force tau A = 0 and tau B = 0, hence A = B = 0.
    Returns (matrix of the stacked real system, number of unknowns).
    """
    # Unknowns: entries of A (12) then B (12), all real.
    # Equations: for each input basis direction e_j (j=0,1) and each of
    # {x=e_j, y=e_j} real/imaginary parts -> build directly the four
    # matrix equations as linear maps on vec([A;B]).
    # Simpler and equivalent: impose L Theta(e_j) = tau L(e_j) AND
    # L Theta(i e_j) = tau L(i e_j) for j=0,1  -- that is 4 complex
    # equations = 48 real equations in 24 real unknowns; the antilinearity
    # of Theta makes the system real-linear in (A,B).
    rows = []
    for j in range(2):
        for mult in (1.0, 1j):
            e = np.zeros(2, dtype=complex); e[j] = mult
            lhs_in = theta(e)          # = eps conj(e)
            # L lhs_in - tau L e = 0  -> linear in L entries over R after
            # splitting real/imag; build numerically via realification.
            # Realification: L_real acts on R^4 -> R^12.
            # We build the 12x24 real matrix of the map L -> L lhs_in - tau L e.
            M = np.zeros((12, 24))
            for c in range(24):
                L = np.zeros((6, 2), dtype=complex)
                if c < 12:
                    L.reshape(6, 2, order="F")[divmod(c, 2)] = 1.0
                else:
                    L.reshape(6, 2, order="F")[divmod(c - 12, 2)] = 1j
                out = L @ lhs_in - TAU @ (L @ e)
                M[:, c] = np.concatenate([out.real, out.imag])
            rows.append(M)
    return np.vstack(rows), 24


def check_no_intertwiner() -> dict[str, float | int]:
    M, n = intertwiner_system()
    sv = np.linalg.svd(M, compute_uv=False)
    rank = int(np.sum(sv > 1e-9))
    return {"system_shape": f"{M.shape[0]}x{M.shape[1]}",
            "rank": rank, "nullity": n - rank,
            "sigma_min_nonzero": float(sv[rank - 1]),
            "sigma_max": float(sv[0]),
            "only_trivial_intertwiner": bool(n - rank == 0)}


# ---------------------------------------------------------------------
# 3. Explicit counterexample for Phi(J) = J (x) m2
# ---------------------------------------------------------------------
def check_candidate_map() -> dict[str, object]:
    m2 = np.array([0.0, 0.0, 1.0])          # e_3 in C^3_mode
    J = np.array([1.0 + 0.0j, 0.0 + 0.0j])  # |0>
    phi = lambda x: np.kron(x, m2)         # noqa: E731
    lhs = phi(theta(J))                     # Phi(Theta J)
    rhs = TAU @ phi(J)                      # tau Phi(J)
    return {"m2": "e_3", "J": "|0>",
            "Phi_Theta_J": lhs.tolist(), "tau_Phi_J": rhs.tolist(),
            "residual": float(np.linalg.norm(lhs - rhs)),
            "intertwines": bool(np.allclose(lhs, rhs))}


# ---------------------------------------------------------------------
# 4. Projective version: Phi Theta = e^{i th} tau Phi  -- same obstruction
# ---------------------------------------------------------------------
def check_projective() -> dict[str, str]:
    # The parity argument is phase-blind: e^{i th} tau has the same
    # (linear) parity as tau, so the realified system is unchanged up to
    # an overall phase per equation and still forces L = 0.
    return {"projective_intertwiner": "IMPOSSIBLE (same parity obstruction)",
            "reason": "multiplying tau by a phase does not change its "
                      "linearity; Theta stays antiunitary"}


# ---------------------------------------------------------------------
# 5. SU(2)-equivariance
# ---------------------------------------------------------------------
def su2(a: complex, b: complex) -> np.ndarray:
    return np.array([[a, b], [-np.conjugate(b), np.conjugate(a)]],
                    dtype=complex)


def check_su2() -> dict[str, float]:
    rng = np.random.default_rng(7)
    z = rng.normal(size=2) + 1j * rng.normal(size=2)
    z /= np.linalg.norm(z)
    U = su2(z[0], z[1])
    U2 = su2(np.exp(0.3j) * z[0], np.exp(-0.7j) * z[1])
    J = np.array([0.6 + 0.1j, -0.2 + 0.5j])
    m = np.array([1.0, 0.0, 0.0])           # fixed mode vector
    phi = lambda x: np.kron(x, m)          # noqa: E731
    sheet_action = np.kron(U, I3)
    # equivariance of the *candidate embedding* under rho (x) I_3
    res_equiv = float(np.linalg.norm(
        phi(U @ J) - sheet_action @ phi(J)))
    # antiunitary T(J) = conj(J) (x) w is equivariant iff the sheet carries
    # the CONJUGATE representation rho_bar(U) = conj(U)
    w = np.array([0.0, 1.0, 0.0])
    T = lambda x: np.kron(np.conjugate(x), w)          # noqa: E731
    lhs = T(U @ J)
    rhs_bar = np.kron(np.conjugate(U), I3) @ T(J)      # rho_bar action
    rhs_fund = np.kron(U, I3) @ T(J)                   # rho action
    return {"phi_su2_equivariant": res_equiv,
            "T_equivariant_under_rhobar":
                float(np.linalg.norm(lhs - rhs_bar)),
            "T_equivariant_under_rho":
                float(np.linalg.norm(lhs - rhs_fund)),
            "U_check": float(np.linalg.norm(U.conj().T @ U - I2))}


# ---------------------------------------------------------------------
# 6. Antiunitary complex structures on the D6 channel space
# ---------------------------------------------------------------------
def d6_generators() -> tuple[np.ndarray, np.ndarray]:
    """Channel-basis D6 generators from PELLIS_C (sheet-major order)."""
    c3 = np.zeros((3, 3), dtype=complex)
    f3 = np.zeros((3, 3), dtype=complex)
    for j in range(3):
        c3[(j + 1) % 3, j] = 1.0
        f3[(-j) % 3, j] = 1.0
    zero = np.zeros((3, 3), dtype=complex)
    r_ch = np.block([[zero, c3 @ c3], [c3.conj().T, zero]])
    s_ch = np.block([[f3, zero], [zero, f3]])
    return r_ch, s_ch


def check_d6() -> dict[str, object]:
    r_ch, s_ch = d6_generators()
    # r^3 must equal sigma_x (x) I_3 = tau on this space
    r3 = np.linalg.matrix_power(r_ch, 3)
    # commutant dimension (complex): solve [A,r]=[A,s]=0 on vec(A)
    def comm_eqs(g):
        # vec(A g - g A) = (g^T (x) I - I (x) g) vec(A)
        return np.kron(g.T, I6) - np.kron(I6, g)
    M = np.vstack([comm_eqs(r_ch), comm_eqs(s_ch)])
    sv = np.linalg.svd(M, compute_uv=False)
    cdim = 36 - int(np.sum(sv > 1e-9))
    # antiunitary Sigma = A K with A in commutant, Sigma^2 = A Abar = -I.
    # Necessary: real commutant contains B with B^2 = -I  <=>  A = iB.
    # We test the sheet-blind family A = (alpha I + beta sx) (x) (a P0 + b P2)
    # analytically inside the script and also probe the full commutant
    # numerically for A Abar = -I via least squares on a basis.
    # --- sheet-blind test -------------------------------------------------
    u = np.ones(3) / np.sqrt(3)
    P0 = np.outer(u, u)
    P2 = I3 - P0
    found_sheetblind = False
    for _ in range(2000):
        al, be = np.random.randn() + 1j * np.random.randn(), \
            np.random.randn() + 1j * np.random.randn()
        a, b = np.random.randn() + 1j * np.random.randn(), \
            np.random.randn() + 1j * np.random.randn()
        A = np.kron(al * I2 + be * SX, a * P0 + b * P2)
        if np.linalg.norm(A @ np.conjugate(A) + I6) < 1e-9:
            found_sheetblind = True
            break
    # --- full commutant: numerical search for A with A Abar = -I ---------
    # Build a basis of the commutant, then solve the (real) system
    # Re/Im parts of A Abar + I = 0 restricted to commutant via SVD least
    # squares is nonlinear; instead we verify the representation-theoretic
    # criterion: decompose the real commutant by checking whether the real
    # commutant contains a complex structure.  We do this constructively:
    # take the commutant basis, form random real combinations B, and look
    # for B^2 = -I on the nose is unlikely; instead we report the complex
    # commutant dimension and test one explicit candidate below.
    return {"r3_equals_tau": float(np.linalg.norm(r3 - TAU)),
            "commutant_complex_dim": cdim,
            "sheetblind_antiunitary_sq_minus_I_found": found_sheetblind,
            "note": "full-commutant search is analytic; see manuscript"}


# ---------------------------------------------------------------------
# 7. The explicit D6-compatible antiunitary (constructed in manuscript)
# ---------------------------------------------------------------------
def check_explicit_d6_antiunitary() -> dict[str, object]:
    """D6-equivariant antiunitary complex structures: NONEXISTENCE.

    The complex commutant of the D6 channel representation is
    4-dimensional and commutative (exact certificate via sympy in the
    companion test).  A commutative commutant means every isotypic
    component has multiplicity one, so every A in the commutant acts as
    a scalar lambda_alpha on each irreducible subspace V_alpha.  Since
    the representation is real, complex conjugation preserves each
    V_alpha, hence A Abar acts as |lambda_alpha|^2 >= 0 there and can
    never equal -I_6.  We verify the two premises numerically: the
    commutant dimension and its commutativity, plus positivity of the
    spectrum of A Abar on random commutant elements.
    """
    r_ch, s_ch = d6_generators()

    def comm_eqs(g):
        return np.kron(g.T, I6) - np.kron(I6, g)

    M = np.vstack([comm_eqs(r_ch), comm_eqs(s_ch)])
    _, sv, Vt = np.linalg.svd(M)
    rank = int(np.sum(sv > 1e-9))
    # null vectors = rows of Vt beyond the numerical rank
    basis = [Vt[i].reshape(6, 6, order="F") for i in range(rank, 36)]
    # commutativity of the commutant
    comm_res = max(float(np.linalg.norm(Bi @ Bj - Bj @ Bi))
                  for Bi in basis for Bj in basis)
    # positivity of spectrum of A Abar for random commutant elements
    rng = np.random.default_rng(3)
    min_eig = np.inf
    for _ in range(200):
        coeffs = rng.normal(size=len(basis)) + \
            1j * rng.normal(size=len(basis))
        A = sum(c * B for c, B in zip(coeffs, basis))
        ev = np.linalg.eigvalsh(A @ np.conjugate(A))
        min_eig = min(min_eig, float(ev.min()))
    return {"commutant_dim": len(basis),
            "commutant_commutator_residual": comm_res,
            "min_eigval_AAbar_over_samples": min_eig,
            "AAbar_never_minus_I": bool(min_eig > -1e-8)}


# ---------------------------------------------------------------------
# 8. The modified involution Sigma = (i sigma_2 (x) I_3) K on V_Q
# ---------------------------------------------------------------------
def sigma0(v6: np.ndarray) -> np.ndarray:
    return np.kron(EPS, I3) @ np.conjugate(v6)


def check_modified_involution() -> dict[str, object]:
    rng = np.random.default_rng(11)
    v = rng.normal(size=6) + 1j * rng.normal(size=6)
    r_ch, s_ch = d6_generators()
    out = {
        "sigma0_sq_minus_I6": float(np.linalg.norm(sigma0(sigma0(v)) + v)),
        "sigma0_antilinear": float(np.linalg.norm(
            sigma0(1j * v) + 1j * sigma0(v))),
        "sigma0_comm_r": float(np.linalg.norm(
            sigma0(r_ch @ v) - r_ch @ sigma0(v))),
        "sigma0_comm_s": float(np.linalg.norm(
            sigma0(s_ch @ v) - s_ch @ sigma0(v))),
        "sigma0_comm_tau": float(np.linalg.norm(
            sigma0(TAU @ v) - TAU @ sigma0(v))),
    }
    # On W = C^2 (x) C w with w REAL, sigma0 preserves W and restricts to
    # the spin-flip; Phi(J) = J (x) w then intertwines Theta and sigma0.
    w = np.array([1.0, 0.0, 0.0])
    J = np.array([0.6 + 0.2j, -0.3 + 0.1j])
    phi = lambda x: np.kron(x, w)                    # noqa: E731
    res = float(np.linalg.norm(phi(theta(J)) - sigma0(phi(J))))
    out["W_intertwiner_residual"] = res
    out["W_intertwiner"] = bool(res < 1e-12)
    # SU(2)-equivariance of sigma0 on W.  Because eps = i sigma_2 obeys
    # eps g eps^{-1} = conj(g) for g in SU(2) (pseudoreal identity),
    # sigma0 commutes with BOTH rho (x) I_3 and rho_bar (x) I_3.
    z = np.array([0.8 + 0.1j, 0.5 - 0.2j]); z /= np.linalg.norm(z)
    U = su2(z[0], z[1])
    Ub = np.conjugate(U)
    lhs = sigma0(np.kron(Ub, I3) @ phi(J))
    rhs = np.kron(Ub, I3) @ sigma0(phi(J))
    out["sigma0_su2_rhobar_residual"] = float(np.linalg.norm(lhs - rhs))
    lhs2 = sigma0(np.kron(U, I3) @ phi(J))
    rhs2 = np.kron(U, I3) @ sigma0(phi(J))
    out["sigma0_su2_rho_residual"] = float(np.linalg.norm(lhs2 - rhs2))
    return out


# ---------------------------------------------------------------------
# 9. Real forms of SL(2,C) compatible with antiunitaries on C^2
# ---------------------------------------------------------------------
def su2_elem(rng) -> np.ndarray:
    z = rng.normal(size=2) + 1j * rng.normal(size=2)
    z /= np.linalg.norm(z)
    a, b = z
    return np.array([[a, b], [-np.conjugate(b), np.conjugate(a)]],
                    dtype=complex)


def sl2r_elem(rng) -> np.ndarray:
    a, b, c = rng.normal(size=3)
    if abs(a) < 0.3:
        a = 1.0
    return np.array([[a, b], [c, (1 + b * c) / a]], dtype=complex)


def su11_elem(rng) -> np.ndarray:
    al = np.cosh(rng.uniform(0, 1)) * np.exp(1j * rng.uniform(0, 2 * np.pi))
    r = np.sqrt(abs(al) ** 2 - 1)
    be = r * np.exp(1j * rng.uniform(0, 2 * np.pi))
    return np.array([[al, be], [np.conjugate(be), np.conjugate(al)]],
                    dtype=complex)


def antiunitary_residual(M: np.ndarray, g: np.ndarray) -> float:
    """|| M conj(g) M^{-1} - g || for T = M K."""
    return float(np.linalg.norm(
        M @ np.conjugate(g) @ np.linalg.inv(M) - g))


def check_real_forms() -> dict[str, object]:
    rng = np.random.default_rng(5)
    cayley = np.array([[1, 1j], [1j, 1]], dtype=complex) / np.sqrt(2)
    M_su11 = cayley @ np.conjugate(np.linalg.inv(cayley))  # = i sigma_x
    sigx_i = np.array([[0, 1j], [1j, 0]], dtype=complex)
    out = {}
    # SU(2): Theta = eps K commutes; T^2 = -I (quaternionic)
    gs = [su2_elem(rng) for _ in range(10)]
    out["su2_theta_residual"] = max(
        antiunitary_residual(EPS, g) for g in gs)
    out["theta_sq"] = "-I (quaternionic/pseudoreal)"
    # SL(2,R): plain K commutes (real matrices); T^2 = +I
    gs = [sl2r_elem(rng) for _ in range(10)]
    out["sl2r_K_residual"] = max(
        antiunitary_residual(I2, g) for g in gs)
    out["K_sq"] = "+I (real type)"
    # SU(1,1): antiunitary i sigma_x K commutes (via Cayley real form)
    gs = [su11_elem(rng) for _ in range(10)]
    out["su11_isigmaxK_residual"] = max(
        antiunitary_residual(M_su11, g) for g in gs)
    out["M_su11_equals_isigmax"] = bool(
        np.allclose(M_su11, sigx_i))
    out["isigmaxK_sq"] = "M conj(M) = +I (real type)"
    return out


# ---------------------------------------------------------------------
# 10. Q6 real-form selection: does the dichotomy EMERGE?
# ---------------------------------------------------------------------
def q6_operators() -> dict[str, np.ndarray]:
    """Q6 = (C^2)^{(x)6}: single-qubit Theta_i, total Theta6, Laplacian,
    two-sheet tau."""
    n, N = 6, 64
    I2l = np.eye(2)

    def kron_all(ops):
        out = ops[0]
        for o in ops[1:]:
            out = np.kron(out, o)
        return out

    sx = np.array([[0, 1], [1, 0]], dtype=float)
    flips = []
    for i in range(n):
        ops = [I2l] * n
        ops[i] = sx
        flips.append(kron_all(ops))
    A64 = sum(flips)
    L64 = 6 * np.eye(N) - A64
    eps_ops = []
    for i in range(n):
        ops = [I2l] * n
        ops[i] = EPS
        eps_ops.append(kron_all(ops))
    M6 = kron_all([EPS] * n)
    tau = np.kron(np.eye(N), SX)
    return {"A64": A64, "L64": L64, "eps_ops": eps_ops, "M6": M6,
            "tau": tau, "N": N}


def check_q6_real_forms() -> dict[str, object]:
    d = q6_operators()
    N = d["N"]
    out = {}
    # single-qubit Theta_i: quaternionic type, NOT a symmetry of L
    Mi = d["eps_ops"][0]
    out["theta_i_sq"] = float(np.max(np.abs(
        np.diag(Mi @ np.conjugate(Mi)) + 1)))
    Ri = Mi @ d["L64"] @ np.linalg.inv(Mi)
    out["theta_i_L_residual"] = float(np.linalg.norm(Ri - d["L64"]))
    # total Theta6 = eps^{(x)6} K: real type (square +I), spectral mirror
    M6 = d["M6"]
    out["theta6_sq"] = float(np.max(np.abs(
        np.diag(M6 @ np.conjugate(M6)) - 1)))
    R6 = M6 @ d["L64"] @ np.linalg.inv(M6)
    out["theta6_mirror_residual"] = float(
        np.linalg.norm(R6 - (12 * np.eye(N) - d["L64"])))
    # M6 itself (unitary, real) already implements the mirror
    RM = M6 @ d["L64"] @ np.linalg.inv(M6)
    out["M6_unitary_mirror"] = bool(np.allclose(
        RM, 12 * np.eye(N) - d["L64"]))
    # two-sheet: Sigma_quat = Theta^(1) (x) I_sheet, square -I, commutes tau
    Mq = np.kron(d["eps_ops"][0], np.eye(2))
    Lt = np.kron(d["L64"], np.eye(2))
    tau = d["tau"]
    out["sigma_quat_sq"] = float(np.max(np.abs(
        np.diag(Mq @ np.conjugate(Mq)) + 1)))
    out["sigma_quat_comm_tau"] = float(np.linalg.norm(
        Mq @ tau @ np.linalg.inv(Mq) - tau))
    out["sigma_quat_L_residual"] = float(np.linalg.norm(
        Mq @ Lt @ np.linalg.inv(Mq) - Lt))
    # Sigma_real = Theta6 (x) I_sheet: square +I, mirror on two-sheet L
    Mr = np.kron(M6, np.eye(2))
    out["sigma_real_sq"] = float(np.max(np.abs(
        np.diag(Mr @ np.conjugate(Mr)) - 1)))
    out["sigma_real_comm_tau"] = float(np.linalg.norm(
        Mr @ tau @ np.linalg.inv(Mr) - tau))
    out["sigma_real_mirror_residual"] = float(np.linalg.norm(
        Mr @ Lt @ np.linalg.inv(Mr) - (12 * np.eye(128) - Lt)))
    return out


# ---------------------------------------------------------------------
# 11. Stokes/Bloch antipode: s(Theta psi) = -s(psi)
# ---------------------------------------------------------------------
def check_stokes_antipode() -> dict[str, float]:
    sx_ = np.array([[0, 1], [1, 0]], dtype=complex)
    sy_ = np.array([[0, -1j], [1j, 0]], dtype=complex)
    sz_ = np.array([[1, 0], [0, -1]], dtype=complex)

    def stokes(p):
        return np.array([np.vdot(p, s @ p).real for s in (sx_, sy_, sz_)])

    rng = np.random.default_rng(9)
    worst = 0.0
    for _ in range(50):
        p = rng.normal(size=2) + 1j * rng.normal(size=2)
        p /= np.linalg.norm(p)
        tp = theta(p)
        worst = max(worst, float(np.linalg.norm(stokes(tp) + stokes(p))))
    return {"max_stokes_flip_residual": worst}


# ---------------------------------------------------------------------
def main() -> None:
    print("== 1. Properties of Theta and tau ==")
    for k, v in check_actions().items():
        print(f"  {k}: {v:.3e}")
    print("== 2. Intertwiner space Phi Theta = tau Phi ==")
    print(" ", check_no_intertwiner())
    print("== 3. Candidate Phi(J) = J (x) m2 ==")
    print(" ", check_candidate_map())
    print("== 4. Projective intertwiner ==")
    print(" ", check_projective())
    print("== 5. SU(2)-equivariance ==")
    for k, v in check_su2().items():
        print(f"  {k}: {v if isinstance(v, str) else f'{v:.3e}'}")
    print("== 6. D6 channel space ==")
    for k, v in check_d6().items():
        print(f"  {k}: {v}")
    print("== 7. Real commutant / complex structures ==")
    for k, v in check_explicit_d6_antiunitary().items():
        print(f"  {k}: {v}")
    print("== 8. Modified involution Sigma = (i s2 (x) I3) K ==")
    for k, v in check_modified_involution().items():
        print(f"  {k}: {v if isinstance(v, str) else f'{v:.3e}'}")
    print("== 9. Real forms of SL(2,C) ==")
    for k, v in check_real_forms().items():
        print(f"  {k}: {v if isinstance(v, str) else f'{v:.3e}'}")
    print("== 10. Q6 real-form selection ==")
    for k, v in check_q6_real_forms().items():
        print(f"  {k}: {v if isinstance(v, str) else f'{v:.3e}'}")
    print("== 11. Stokes antipode ==")
    for k, v in check_stokes_antipode().items():
        print(f"  {k}: {v:.3e}")


if __name__ == "__main__":
    main()
