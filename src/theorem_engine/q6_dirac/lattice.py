"""Famiglia Q6_n (DEFINIZIONE di questo teorema, da allineare a T012/T013 se diversa).

Q6_n := reticolo periodico Lambda_n = (Z/N_n)^6, N_n = 2^(n+1), passo a_n = L/N_n, sul toro fisico T^6=(R/LZ)^6.
- n=0: (Z/2)^6 con archi raddoppiati (multigrafo); il suo grafo semplice sottostante e' l'ipercubo Q6 (64 vertici).
- Spazio di Hilbert: H_n = l^2(Lambda_n; C^s), s=2^(d/2), prodotto <f,g>_n = a_n^d sum conj(f) g.
- Raffinamento R_n: H_n -> H_{n+1}, (R f)(y)=f(floor(y/2)) (costante a tratti).
Un grafo finito NON e' un reticolo infinito: ogni livello e' un toro finito; il limite n->inf e' una costruzione a parte.
"""
import numpy as np, scipy.sparse as sp

class Level:
    def __init__(self, d, n, L=1.0):
        self.d, self.n, self.L = d, n, L
        self.N = 2 ** (n + 1); self.a = L / self.N; self.nsites = self.N ** d
    def shift(self, mu, sign):
        """S f(x) = f(x + sign*e_mu) come matrice di permutazione sparsa."""
        N, d = self.N, self.d
        idx = np.arange(self.nsites).reshape((N,) * d)
        tgt = np.roll(idx, -sign, axis=mu).ravel()
        return sp.csr_matrix((np.ones(self.nsites), (np.arange(self.nsites), tgt)), shape=(self.nsites,) * 2)

def refinement(d, n, s=1):
    """Matrice di R_n (scalare, s=1) da Lambda_n a Lambda_{n+1}."""
    N = 2 ** (n + 1); M = 2 * N
    coarse = np.arange(N ** d).reshape((N,) * d)
    up = coarse
    for ax in range(d): up = np.repeat(up, 2, axis=ax)
    rows = np.arange(M ** d); cols = up.ravel()
    R = sp.csr_matrix((np.ones(M ** d), (rows, cols)), shape=(M ** d, N ** d))
    return R if s == 1 else sp.kron(R, sp.eye(s), format="csr")
