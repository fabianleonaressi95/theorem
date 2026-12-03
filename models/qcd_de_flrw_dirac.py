"""Euclidean 4D FLRW Dirac spectral probe (finite matrix prototype)."""
from itertools import product
import numpy as np
from src.theorem_engine.q6_dirac.gamma import gammas

def _index(c, dims):
    return int(np.ravel_multi_index(c, dims))

def _edge_matrix(dims, axis, coefficient, periodic):
    n = int(np.prod(dims)); A = np.zeros((n, n), dtype=float)
    for c in product(*(range(d) for d in dims)):
        q = list(c)
        if c[axis] + 1 < dims[axis]: q[axis] += 1
        elif periodic: q[axis] = 0
        else: continue
        i, j = _index(c, dims), _index(tuple(q), dims)
        if i != j:
            v = float(coefficient(c))/2.0
            A[i, j] += v; A[j, i] -= v
    return A

def build_dirac(nt=3, ns=3, dt=0.5, dx=1.0, scale_factor=(1., 1.05, 1.1)):
    """D=sum A_mu tensor gamma_mu; time open, space periodic."""
    a = np.asarray(scale_factor, dtype=float)
    if nt < 2 or ns < 3 or dt <= 0 or dx <= 0:
        raise ValueError("invalid lattice dimensions or spacing")
    if a.shape != (nt,) or not np.all(np.isfinite(a)) or np.any(a <= 0):
        raise ValueError("scale_factor must contain nt positive finite values")
    dims = (nt, ns, ns, ns)
    axes = [_edge_matrix(dims, 0, lambda c: 1.0/dt, False)]
    for axis in (1, 2, 3):
        axes.append(_edge_matrix(dims, axis, lambda c, aa=a: 1.0/(dx*aa[c[0]]), True))
    gs = gammas(4); nsites = int(np.prod(dims))
    D = np.zeros((4*nsites, 4*nsites), dtype=complex)
    for A, g in zip(axes, gs): D += np.kron(A, g)
    return D

def squared_spectrum(**kwargs):
    D = build_dirac(**kwargs); H = D.conj().T @ D
    ev = np.linalg.eigvalsh((H+H.conj().T)/2)
    tol = 1e-10*max(1.0, float(np.max(np.abs(ev))))
    return ev[ev > tol], ev

def effective_action(mu=1.0, **kwargs):
    if not np.isfinite(mu) or mu <= 0: raise ValueError("mu must be positive")
    pos, _ = squared_spectrum(**kwargs)
    if not len(pos): raise ArithmeticError("no positive modes")
    return float(0.5*np.sum(np.log(pos/(mu*mu))))

def heat_trace(s, **kwargs):
    if not np.isfinite(s) or s < 0: raise ValueError("proper time must be nonnegative")
    _, ev = squared_spectrum(**kwargs)
    return float(np.sum(np.exp(-s*ev)))

def scale_response(epsilon=1e-5, **kwargs):
    a = np.asarray(kwargs.get("scale_factor", (1., 1.05, 1.1)), dtype=float)
    nt = int(kwargs.get("nt", len(a)))
    if epsilon <= 0 or a.shape != (nt,): raise ValueError("invalid epsilon or scale factor")
    out = []
    for j in range(nt):
        ap, am = a.copy(), a.copy()
        ap[j] *= np.exp(epsilon); am[j] *= np.exp(-epsilon)
        kp, km = dict(kwargs, scale_factor=tuple(ap)), dict(kwargs, scale_factor=tuple(am))
        out.append((effective_action(**kp)-effective_action(**km))/(2*epsilon))
    return np.asarray(out)

if __name__ == "__main__":
    D = build_dirac(); pos, ev = squared_spectrum()
    print("matrix dimension:", D.shape[0])
    print("anti-Hermitian residual:", np.linalg.norm(D+D.conj().T))
    print("zero modes:", int(len(ev)-len(pos)))
    print("positive modes:", len(pos))
    print("Gamma proxy:", effective_action())
    print("heat trace at s=0:", heat_trace(0.0))
    print("dGamma/dlog(a_j):", scale_response())
