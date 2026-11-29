"""Operatori liberi (campo di gauge banale) su Lambda_n: matrici reali e simboli di Fourier."""
import numpy as np, scipy.sparse as sp
from .gamma import gammas, gamma5

def _I(n): return sp.eye(n, format="csr")

def build(kind, d, N, a=1.0, r=1.0, rho=1.0):
    """Matrice densa dell'operatore su (Z/N)^d. kind: naive, wilson, staggered, overlap, slac."""
    from .lattice import Level
    lev = Level(d, 0); lev.N = N; lev.nsites = N ** d; lev.a = a
    Sp = [lev.shift(m, +1) for m in range(d)]; Sm = [lev.shift(m, -1) for m in range(d)]
    ns = N ** d
    if kind == "staggered":
        assert N % 2 == 0
        coords = np.array(np.unravel_index(np.arange(ns), (N,) * d)).T
        D = sp.csr_matrix((ns, ns), dtype=complex)
        for mu in range(d):
            eta = (-1.0) ** coords[:, :mu].sum(axis=1) if mu > 0 else np.ones(ns)
            D = D + sp.diags(eta) @ (Sp[mu] - Sm[mu]) / (2 * a)
        return D.toarray()
    g = gammas(d); s = len(g[0])
    if kind in ("naive", "wilson", "overlap"):
        D = sum(sp.kron((Sp[m] - Sm[m]) / (2 * a), sp.csr_matrix(g[m])) for m in range(d))
        if kind in ("wilson", "overlap"):
            rr = r if kind == "wilson" else 1.0
            W = sum(sp.kron((2 * _I(ns) - Sp[m] - Sm[m]) / (2 * a), _I(s)) for m in range(d))
            D = D + rr * W
        D = D.toarray()
        if kind == "overlap":
            G5 = np.kron(np.eye(ns), gamma5(d))
            H = G5 @ (D - rho / a * np.eye(ns * s))
            w, U = np.linalg.eigh((H + H.conj().T) / 2)
            sgn = (U * np.sign(w)) @ U.conj().T
            D = (np.eye(ns * s) + G5 @ sgn) / a
        return D
    if kind == "slac":
        k = np.fft.fftfreq(N, d=1.0 / N); p = 2 * np.pi * k / (N * a); 
        if N % 2 == 0: p[N // 2] = 0.0  # Nyquist: un simbolo dispari e anti-hermitiano DEVE annullarsi qui
        F = np.fft.fft(np.eye(N), axis=0); A = np.linalg.inv(F) @ np.diag(1j * p) @ F
        D = 0
        for m in range(d):
            ops = [np.eye(N)] * d; ops[m] = A
            M = ops[0]
            for o in ops[1:]: M = np.kron(M, o)
            D = D + np.kron(M, g[m])
        return D
    raise ValueError(kind)

# ---------------- simboli (traslazione-invarianti) ----------------
def symbol(kind, d, theta, a=1.0, r=1.0, rho=1.0):
    """Matrice s x s dell'operatore al momento theta_mu = a p_mu (staggered escluso)."""
    g = gammas(d); s = len(g[0]); th = np.asarray(theta, float)
    S = 1j * sum(np.sin(th[m]) * g[m] for m in range(d)) / a
    if kind == "naive": return S
    mW = r * np.sum(1 - np.cos(th)) / a
    if kind == "wilson": return S + mW * np.eye(s)
    if kind == "overlap":
        G5 = gamma5(d); DW = S + np.sum(1 - np.cos(th)) / a * np.eye(s)
        H = G5 @ (DW - rho / a * np.eye(s)); w, U = np.linalg.eigh((H + H.conj().T) / 2)
        return (np.eye(s) + G5 @ ((U * np.sign(w)) @ U.conj().T)) / a
    if kind == "slac":
        t = (th + np.pi) % (2 * np.pi) - np.pi; t = np.where(np.isclose(np.abs(t), np.pi), 0.0, t)
        return 1j * sum(t[m] * g[m] for m in range(d)) / a
    raise ValueError(kind)

def momenta(d, N):
    k = np.indices((N,) * d).reshape(d, -1).T
    return 2 * np.pi * k / N  # theta = a p

def spectrum_by_momentum(kind, d, N, **kw):
    ev = [np.linalg.eigvals(symbol(kind, d, th, **kw)) for th in momenta(d, N)]
    return np.concatenate(ev)

def dw_block(d, theta, Ls, M5, r=1.0):
    """Blocco 5D (Shamir, campo libero, Dirichlet in s) al momento theta. Convenzione scelta qui; non verificata su fonte."""
    g = gammas(d); G5 = gamma5(d); s = len(g[0]); I = np.eye(s)
    Pp, Pm = (I + G5) / 2, (I - G5) / 2
    th = np.asarray(theta, float)
    A = 1j * sum(np.sin(th[m]) * g[m] for m in range(d)) + r * np.sum(1 - np.cos(th)) * I + (1 - M5) * I
    B = np.zeros((Ls * s, Ls * s), complex)
    for i in range(Ls):
        B[i*s:(i+1)*s, i*s:(i+1)*s] = A
        if i + 1 < Ls: B[i*s:(i+1)*s, (i+1)*s:(i+2)*s] = -Pm
        if i > 0: B[i*s:(i+1)*s, (i-1)*s:i*s] = -Pp
    return B
