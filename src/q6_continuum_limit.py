"""Non-periodic cubical refinements and continuum diagnostics for Q6.

K_h is the cubical subdivision of the unit d-cube [0,1]^d with h=1/n.
Q6 is exactly K_1 in dimension six: 64 vertices, 192 edges, 240 squares,
and 160 3-cells. No periodic identifications are made.

Links act on column vectors and map the source fibre to the target fibre.
The face loop is +mu,+nu,-mu,-nu, based at its lower corner. The convention
is U_f = I - h^2 F_{mu,nu} + O(h^3), with
F=d_mu A_nu-d_nu A_mu+[A_mu,A_nu].

The lattice cube identity is an integrated groupoid identity. The
curvature-shadow and spectral routines are numerical convergence
experiments, not analytic convergence theorems. Cartan torsion/curvature
and spacetime interpretations are not inferred here.
"""
from __future__ import annotations

from itertools import combinations, product as iproduct
import numpy as np
from scipy.linalg import expm

J2 = np.array([[0.0, -1.0], [1.0, 0.0]])


def grid_vertices(d: int, n: int):
    """Vertices of [0,1]^d subdivided into n intervals per axis."""
    if d < 1 or n < 1:
        raise ValueError("d and n must be positive")
    return list(iproduct(range(n + 1), repeat=d))


def grid_edges(d: int, n: int):
    """Positively oriented nearest-neighbour edges (v,w,axis)."""
    out = []
    for v in grid_vertices(d, n):
        for mu in range(d):
            if v[mu] < n:
                w = list(v)
                w[mu] += 1
                out.append((v, tuple(w), mu))
    return out


def grid_squares(d: int, n: int):
    """Plaquettes (v00,v10,v11,v01,mu,nu), mu<nu."""
    out = []
    for v in grid_vertices(d, n):
        for mu, nu in combinations(range(d), 2):
            if v[mu] == n or v[nu] == n:
                continue
            v10, v01 = list(v), list(v)
            v10[mu] += 1
            v01[nu] += 1
            v11 = list(v10)
            v11[nu] += 1
            out.append((v, tuple(v10), tuple(v11), tuple(v01), mu, nu))
    return out


def grid_cubes(d: int, n: int):
    """Elementary 3-cells (base, sorted axes)."""
    out = []
    for v in grid_vertices(d, n):
        for axes in combinations(range(d), 3):
            if all(v[a] < n for a in axes):
                out.append((v, axes))
    return out


def cell_counts(d: int, n: int):
    return {
        "vertices": len(grid_vertices(d, n)),
        "edges": len(grid_edges(d, n)),
        "squares": len(grid_squares(d, n)),
        "cubes": len(grid_cubes(d, n)),
    }


def _step(v, axis, n, sign=1):
    w = list(v)
    w[axis] += sign
    if not 0 <= w[axis] <= n:
        raise ValueError("step leaves the non-periodic cube")
    return tuple(w)


def make_links(d: int, n: int, A_func_phys, n_sub: int = 16):
    """Sample smooth A on positive edges by midpoint-ordered exponentials.

    A_func_phys(x,mu) returns a Lie-algebra matrix at x in [0,1]^d.
    Reverse links are exact matrix inverses.
    """
    if n_sub < 1:
        raise ValueError("n_sub must be positive")
    h = 1.0 / n
    links = {}
    for v, w, mu in grid_edges(d, n):
        total = np.eye(np.asarray(A_func_phys(tuple(x / n for x in v), mu)).shape[0])
        for k in range(n_sub):
            t = (k + 0.5) / n_sub
            x = [xi / n for xi in v]
            x[mu] = (v[mu] + t) / n
            step = expm(-(h / n_sub) * A_func_phys(tuple(x), mu))
            total = step @ total
        links[(v, w)] = total
        links[(w, v)] = np.linalg.inv(total)
    return links


def flat_links(d: int, n: int, dim: int = 2):
    links = {}
    I = np.eye(dim)
    for v, w, _ in grid_edges(d, n):
        links[(v, w)] = I.copy()
        links[(w, v)] = I.copy()
    return links


def face_holonomy(links, square):
    """Holonomy of +mu,+nu,-mu,-nu around a square."""
    v00, v10, v11, v01, mu, nu = square
    return (links[(v01, v00)] @ links[(v11, v01)]
            @ links[(v10, v11)] @ links[(v00, v10)])


def _path_transport(links, start, axes, n):
    cur = tuple(start)
    total = None
    for axis in axes:
        nxt = _step(cur, axis, n, +1)
        T = links[(cur, nxt)]
        total = T if total is None else T @ total
        cur = nxt
    if total is None:
        return np.eye(next(iter(links.values())).shape[0])
    return total


def _oriented_face_loop(links, base, i, j):
    """Oriented square loop +i,+j,-i,-j based at base."""
    bi = list(base); bi[i] += 1
    bj = list(base); bj[j] += 1
    bij = list(bi); bij[j] += 1
    bi, bj, bij = tuple(bi), tuple(bj), tuple(bij)
    return (links[(bj, base)] @ links[(bij, bj)]
            @ links[(bi, bij)] @ links[(base, bi)])


def cube_bianchi_residuals(d, n, links=None, A_func_phys=None,
                           max_cubes=None, seed=0):
    """Six-face path-ordered cube identity, one residual per 3-cell."""
    if links is None:
        links = make_links(d, n, A_func_phys) if A_func_phys else flat_links(d, n)
    cubes = grid_cubes(d, n)
    if max_cubes is not None and len(cubes) > max_cubes:
        rng = np.random.default_rng(seed)
        idx = rng.choice(len(cubes), max_cubes, replace=False)
        cubes = [cubes[i] for i in idx]
    dim = next(iter(links.values())).shape[0]
    residuals = []
    for base, (a, b, c) in cubes:
        perms = [(a,b,c), (b,a,c), (b,c,a), (c,b,a),
                 (c,a,b), (a,c,b), (a,b,c)]
        total = np.eye(dim)
        for p, q in zip(perms[:-1], perms[1:]):
            swap = next(k for k in range(2) if p[k] != q[k])
            prefix = p[:swap]
            i, j = p[swap], p[swap + 1]
            face_base = list(base)
            for axis in prefix:
                face_base[axis] += 1
            face_base = tuple(face_base)
            H = _oriented_face_loop(links, face_base, i, j)
            P = _path_transport(links, base, prefix, n)
            total = (np.linalg.inv(P) @ H @ P) @ total
        residuals.append(float(np.linalg.norm(total - np.eye(dim))))
    return residuals


def curvature_shadow(d, n, links, max_cubes=200, seed=1):
    """Norm of the transported, signed face-curvature sum per cube.

    This is a numerical shadow of D_A F=0. Its decay is an experiment,
    not by itself a proof of continuum convergence.
    """
    h = 1.0 / n
    cubes = grid_cubes(d, n)
    if len(cubes) > max_cubes:
        rng = np.random.default_rng(seed)
        idx = rng.choice(len(cubes), max_cubes, replace=False)
        cubes = [cubes[i] for i in idx]
    out = []
    for base, (a, b, c) in cubes:
        perms = [(a,b,c), (b,a,c), (b,c,a), (c,b,a),
                 (c,a,b), (a,c,b), (a,b,c)]
        acc = None
        for p, q in zip(perms[:-1], perms[1:]):
            swap = next(k for k in range(2) if p[k] != q[k])
            prefix = p[:swap]
            i, j = p[swap], p[swap + 1]
            fb = list(base)
            for axis in prefix:
                fb[axis] += 1
            fb = tuple(fb)
            H = _oriented_face_loop(links, fb, i, j)
            P = _path_transport(links, base, prefix, n)
            term = np.linalg.inv(P) @ (np.eye(H.shape[0]) - H) @ P / h**2
            acc = term if acc is None else acc + term
        out.append(float(np.linalg.norm(acc)))
    return {"n_cubes": len(out), "max": float(max(out, default=0.0)),
            "mean": float(np.mean(out)) if out else 0.0}


def face_curvature_numeric(A_func_phys, x, mu, nu, eps=1e-5):
    """F_mu_nu at x by centred finite differences."""
    x = list(x)
    def A(y, axis):
        return np.asarray(A_func_phys(tuple(y), axis), dtype=float)
    xp, xm = x.copy(), x.copy()
    xp[mu] += eps; xm[mu] -= eps
    dmu = (A(xp, nu) - A(xm, nu)) / (2 * eps)
    xp, xm = x.copy(), x.copy()
    xp[nu] += eps; xm[nu] -= eps
    dnu = (A(xp, mu) - A(xm, mu)) / (2 * eps)
    Amu, Anu = A(x, mu), A(x, nu)
    return dmu - dnu + Amu @ Anu - Anu @ Amu


def holonomy_expansion_check(d, n_list, A_func_phys, n_squares=10,
                             seed=0, n_sub=32):
    """Measure ||U_f-(I-h^2 F)|| on sampled faces at each refinement."""
    rng = np.random.default_rng(seed)
    rows = []
    for n in n_list:
        h = 1.0 / n
        links = make_links(d, n, A_func_phys, n_sub=n_sub)
        squares = grid_squares(d, n)
        ids = rng.choice(len(squares), min(n_squares, len(squares)), replace=False)
        worst = 0.0
        for idx in ids:
            sq = squares[int(idx)]
            U = face_holonomy(links, sq)
            v00, _, _, _, mu, nu = sq
            xc = [(v00[k] + (0.5 if k in (mu, nu) else 0.0)) / n
                  for k in range(d)]
            F = face_curvature_numeric(A_func_phys, xc, mu, nu)
            worst = max(worst, float(np.linalg.norm(U - (np.eye(U.shape[0]) - h*h*F))))
        rows.append({"n": n, "h": h, "max_residual": worst})
    order = None
    if len(rows) >= 2 and rows[-2]["max_residual"] > 0 and rows[-1]["max_residual"] > 0:
        order = float(np.log(rows[-2]["max_residual"] / rows[-1]["max_residual"])
                      / np.log(rows[-2]["h"] / rows[-1]["h"]))
    return {"levels": rows, "estimated_order": order}


def const_so2_connection(theta):
    """Constant commuting connection A_mu=theta_mu J."""
    theta = np.asarray(theta, dtype=float)
    return lambda x, mu: theta[mu] * J2


def smooth_so2_connection():
    """Smooth abelian connection with coordinate-dependent components."""
    def A(x, mu):
        d = len(x)
        f = (np.sin(2*np.pi*(x[mu] + 0.3*x[(mu+1) % d]))
             + 0.5*np.cos(2*np.pi*x[(mu+2) % d]))
        return f * J2
    return A


def smooth_so3_connection(seed=7):
    """Smooth non-abelian test field with axis-dependent generators."""
    rng = np.random.default_rng(seed)
    generators = []
    for _ in range(3):
        M = rng.normal(size=(3,3))
        generators.append(0.15 * (M - M.T))
    def A(x, mu):
        out = np.zeros((3,3))
        for k, G in enumerate(generators):
            out += np.sin(2*np.pi*x[k % len(x)] + 0.17*mu) * G
        return out
    return A


def covariant_laplacian_spectrum(d, n, theta, n_eig=12):
    """Dirichlet covariant graph-Laplacian spectrum on the unit cube.

    A constant abelian connection is gauge-equivalent to zero on the
    simply connected cube. The continuum comparison is the Dirichlet
    spectrum sum_mu (pi*k_mu)^2, k_mu>=1, each repeated twice.
    """
    if d < 1 or n < 2:
        raise ValueError("Dirichlet interior spectrum requires d>=1, n>=2")
    links = make_links(d, n, const_so2_connection(theta), n_sub=8)
    interior = [v for v in grid_vertices(d, n) if all(0 < z < n for z in v)]
    index = {v: i for i, v in enumerate(interior)}
    N = len(interior)
    L = np.zeros((2*N, 2*N))
    for v in interior:
        i = index[v]
        si = slice(2*i, 2*i+2)
        L[si, si] += 2*d*np.eye(2)
    # Add each undirected interior edge exactly once and keep L symmetric.
    for v, w, _axis in grid_edges(d, n):
        if v not in index or w not in index:
            continue
        i, j = index[v], index[w]
        si, sj = slice(2*i, 2*i+2), slice(2*j, 2*j+2)
        U = links[(v, w)]
        L[si, sj] -= U.T
        L[sj, si] -= U
    vals = np.linalg.eigvalsh(L) * n*n
    vals = np.sort(vals)
    # Generate enough positive integer multi-indices for the requested modes.
    R = max(3, int(np.ceil((n_eig + 1)**(1/d))) + 2)
    analytic = []
    for k in iproduct(range(1, R+1), repeat=d):
        lam = sum((np.pi * ki)**2 for ki in k)
        analytic.extend([lam, lam])
    analytic = np.sort(np.asarray(analytic))
    m = min(n_eig, len(vals), len(analytic))
    return {"discrete": vals[:m].tolist(), "analytic": analytic[:m].tolist(),
            "max_abs_diff": float(np.max(np.abs(vals[:m] - analytic[:m])))}
