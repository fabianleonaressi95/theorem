"""Matrici di Clifford euclidee in dimensione pari d (Jordan-Wigner) e chiralita' Gamma."""
import numpy as np
S1 = np.array([[0, 1], [1, 0]], complex); S2 = np.array([[0, -1j], [1j, 0]], complex)
S3 = np.diag([1.0, -1.0]).astype(complex); I2 = np.eye(2, dtype=complex)

def _kron(ms):
    out = np.eye(1, dtype=complex)
    for m in ms: out = np.kron(out, m)
    return out

def gammas(d):
    assert d % 2 == 0 and d >= 2
    m = d // 2; g = []
    for j in range(m):
        for s in (S1, S2):
            g.append(_kron([S3] * j + [s] + [I2] * (m - j - 1)))
    return g

def gamma5(d):
    """Gamma = sigma3^{(x) d/2}: hermitiana, Gamma^2=1, {Gamma,gamma_mu}=0."""
    return _kron([S3] * (d // 2))
