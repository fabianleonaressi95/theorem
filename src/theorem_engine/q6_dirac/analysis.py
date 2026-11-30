"""Funzioni di analisi: nuclei, specie, cariche chirali, locality. Nessuna e' una dimostrazione."""
import itertools, numpy as np
from . import operators as op
from .gamma import gamma5, gammas

def kernel_dim(D, tol=1e-9):
    return int((np.linalg.svd(D, compute_uv=False) < tol).sum())

def kernel_projector(D, tol=1e-9):
    U, s, Vh = np.linalg.svd(D); V = Vh.conj().T[:, s < tol]
    return V @ V.conj().T

def chirality_trace_on_kernel(D, d, N):
    """tr(Gamma P_ker): bilancio di chiralita' dei modi zero (Gamma agisce sull'indice di spinore)."""
    ns = N ** d; G = np.kron(np.eye(ns), gamma5(d))
    return float(np.real(np.trace(G @ kernel_projector(D))))

def symbol_zero_count(d, N):
    """Numero di momenti con sin(theta_mu)=0 per ogni mu (zeri del simbolo naive)."""
    k = np.arange(N); z = np.isclose(np.sin(2 * np.pi * k / N), 0, atol=1e-12).sum()
    return int(z) ** d

def corner_charges(d, h=1e-6):
    """Carica chirale di ogni zero del simbolo naive: sign det(d s_mu / d theta_nu), con s=sin(theta), Jacobiano numerico."""
    out = []
    for eta in itertools.product([0, 1], repeat=d):
        th0 = np.pi * np.array(eta, float)
        J = np.zeros((d, d))
        for nu in range(d):
            e = np.zeros(d); e[nu] = h
            J[:, nu] = (np.sin(th0 + e) - np.sin(th0 - e)) / (2 * h)
        out.append(int(np.sign(np.linalg.det(J))))
    return out

def staggered_epsilon(d, N):
    coords = np.array(np.unravel_index(np.arange(N ** d), (N,) * d)).T
    return np.diag((-1.0) ** coords.sum(axis=1))

def physical_branch_error(kind, k, n, d=6, **kw):
    """Distanza dell'autovalore piu' vicino a i|p| al livello n (L=1, p=2 pi k)."""
    N = 2 ** (n + 1); a = 1.0 / N; th = 2 * np.pi * np.array(k, float) / N
    ev = np.linalg.eigvals(op.symbol(kind, d, th, a=a, **kw))
    return float(np.abs(ev - 1j * 2 * np.pi * np.linalg.norm(k)).min())

def kernel_decay_overlap_2d(N=64, rho=1.0):
    d, s = 2, 2; ths = op.momenta(d, N)
    sym = np.array([op.symbol("overlap", d, t, rho=rho) for t in ths]).reshape(N, N, s, s)
    K = np.fft.ifft2(sym, axes=(0, 1))
    norms = np.array([np.linalg.norm(K[x, 0]) for x in range(N // 2)])
    xs = np.arange(2, 14)
    return norms, float(np.polyfit(xs, np.log(norms[xs]), 1)[0])

def slac_kernel_1d(N=256):
    k = np.fft.fftfreq(N, 1 / N); p = 2 * np.pi * k / N; p[N // 2] = 0.0
    return np.fft.ifft(1j * p)
