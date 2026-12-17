"""Continuum limit of the Q6 cubical connection: refined lattices K_h.

Phases 2-5 of the Q6 -> continuum -> Cartan bridge.

The finite Q6 complex is not a discretization family: it has a single
scale. This module builds the cubical refinement K_h of the unit
d-cube (Q6 itself is the case d=6, n=1), samples a smooth
Lie-algebra-valued connection A into edge links U_e = P exp(-int_e A),
and measures:

* the face holonomy expansion U_f = I - h^2 F_{mu nu} + O(h^3);
* the exact six-face cube Bianchi product on K_h, and the O(h) decay of
  the transported curvature combination -- the shadow that converges to
  the continuum second Bianchi identity D_A F = 0;
* the covariant 0-cochain graph Laplacian spectrum against the analytic
  Fourier spectrum of a constant SO(2) connection on the torus.

Conventions: links act on column vectors; U_{w->v} = U_{v->w}^{-1};
face holonomy is the +mu,+nu,-mu,-nu loop based at the lower corner.
Curvature F_{mu nu} = d_mu A_nu - d_nu A_mu + [A_mu, A_nu] and
U_f = I - h^2 F_{mu nu} + O(h^3). Nothing here identifies lattice
objects with Cartan torsion/curvature or with a physical continuum
connection; those bridges remain OPEN.
"""
from __future__ import annotations

from itertools import combinations, product as iproduct

import numpy as np
from scipy.linalg import expm


J2 = np.array([[0.0, -1.0], [1.0, 0.0]])


# ---------------------------------------------------------------- grids

def grid_vertices(d, n):
    return list(iproduct(range(n), repeat=d))


def grid_edges(d, n):
    """Canonical directed edges (v, w, axis): w = v + e_axis mod n."""
    edges = []
    for v in grid_vertices(d, n):
        for mu in range(d):
            w = list(v)
            w[mu] = (w[mu] + 1) % n
            edges.append((v, tuple(w), mu))
    return edges


def grid_squares(d, n):
    """Plaquettes (v00, v10, v11, v01, mu, nu), mu<nu, v00 lower corner."""
    squares = []
    for v in grid_vertices(d, n):
        for mu, nu in combinations(range(d), 2):
            v10 = list(v); v10[mu] = (v10[mu] + 1) % n
            v01 = list(v); v01[nu] = (v01[nu] + 1) % n
            v11 = list(v10); v11[nu] = (v11[nu] + 1) % n
            squares.append((tuple(v), tuple(v10), tuple(v11),
                            tuple(v01), mu, nu))
    return squares


def grid_cubes(d, n):
    """Elementary 3-cells (base, axes) with axes sorted."""
    return [(v, axes) for v in grid_vertices(d, n)
            for axes in combinations(range(d), 3)]


# ------------------------------------------------------- smooth links

def make_links(d, n, A_func_phys, n_sub=16):
    """Directed links for the periodic n^d grid.

    A_func_phys(x, mu) -> Lie algebra matrix at physical point x in
    [0,1]^d for axis mu. Edge link = ordered product of n_sub midpoint
    exponentials exp(-h/n_sub * A(x_k, mu)).
    """
    h = 1.0 / n
    links = {}
    for v, w, mu in grid_edges(d, n):
        # determine traversal direction on this canonical edge
        direction = 1 if w[mu] == (v[mu] + 1) % n and not (
            v[mu] == n - 1 and w[mu] == 0 and n == 1) else 1
        total = None
        for k in range(n_sub):
            t = (k + 0.5) / n_sub
            coord = v[mu] + t  # in grid units along +mu
            x = list(v)
            x[mu] = coord
            xphys = tuple(xi / n for xi in x)
            U = expm(-(h / n_sub) * A_func_phys(xphys, mu))
            total = U if total is None else U @ total
        links[(v, w)] = total
        links[(w, v)] = np.linalg.inv(total)
    return links


def flat_links(d, n, dim=2):
    links = {}
    for v, w, _ in grid_edges(d, n):
        links[(v, w)] = np.eye(dim)
        links[(w, v)] = np.eye(dim)
    return links


# -------------------------------------------------------- holonomies

def _step(v, axis, n, sign=1):
    w = list(v)
    w[axis] = (w[axis] + sign) % n
    return tuple(w)


def face_holonomy(links, sq):
    """+mu,+nu,-mu,-nu loop based at lower corner v00."""
    v00, v10, v11, v01, mu, nu = sq
    return (links[(v01, v00)] @ links[(v11, v01)]
            @ links[(v10, v11)] @ links[(v00, v10)])


def _path_transport(links, start, axes, n):
    cur = tuple(start)
    total = None
    for ax in axes:
        nxt = _step(cur, ax, n, +1)
        T = links[(cur, nxt)]
        total = T if total is None else T @ total
        cur = nxt
    if total is None:
        total = np.eye(next(iter(links.values())).shape[0])
    return total


def _face_loop_oriented(links, base, i, j, n):
    yi = _step(base, i, n, +1)
    yj = _step(base, j, n, +1)
    yij = _step(yi, j, n, +1)
    return (links[(yj, base)] @ links[(yij, yj)]
            @ links[(yi, yij)] @ links[(base, yi)])


def cube_bianchi_residuals(d, n, links=None, A_func_phys=None,
                           max_cubes=None, seed=0):
    """Exact six-face Bianchi product residuals on all grid 3-cubes."""
    if links is None:
        links = make_links(d, n, A_func_phys) if A_func_phys else \
            flat_links(d, n)
    cubes = grid_cubes(d, n)
    if max_cubes and len(cubes) > max_cubes:
        rng = np.random.default_rng(seed)
        cubes = [cubes[i] for i in
                 rng.choice(len(cubes), max_cubes, replace=False)]
    residuals = []
    for base, axes in cubes:
        a, b, c = axes
        perms = [(a, b, c), (b, a, c), (b, c, a),
                 (c, b, a), (c, a, b), (a, c, b), (a, b, c)]
        dim = next(iter(links.values())).shape[0]
        total = np.eye(dim)
        for p, q in zip(perms[:-1], perms[1:]):
            swap = next(k for k in range(2) if p[k] != q[k])
            prefix = p[:swap]
            i, j = p[swap], p[swap + 1]
            fb = list(base)
            for ax in prefix:
                fb[ax] = (fb[ax] + 1) % n
            fb = tuple(fb)
            H = _face_loop_oriented(links, fb, i, j, n)
            P = _path_transport(links, base, prefix, n)
            total = (np.linalg.inv(P) @ H @ P) @ total
        residuals.append(float(np.linalg.norm(total - np.eye(dim))))
    return residuals


def curvature_shadow(d, n, links, max_cubes=200, seed=1):
    """|| sum_faces P^{-1}(I-U_f)P / h^2 || per cube: O(h) shadow of
    the continuum second Bianchi identity D_A F = 0."""
    h = 1.0 / n
    cubes = grid_cubes(d, n)
    if len(cubes) > max_cubes:
        rng = np.random.default_rng(seed)
        cubes = [cubes[i] for i in
                 rng.choice(len(cubes), max_cubes, replace=False)]
    out = []
    for base, axes in cubes:
        a, b, c = axes
        perms = [(a, b, c), (b, a, c), (b, c, a),
                 (c, b, a), (c, a, b), (a, c, b), (a, b, c)]
        S = None
        for p, q in zip(perms[:-1], perms[1:]):
            swap = next(k for k in range(2) if p[k] != q[k])
            prefix = p[:swap]
            i, j = p[swap], p[swap + 1]
            fb = list(base)
            for ax in prefix:
                fb[ax] = (fb[ax] + 1) % n
            fb = tuple(fb)
            H = _face_loop_oriented(links, fb, i, j, n)
            P = _path_transport(links, base, prefix, n)
            term = np.linalg.inv(P) @ (np.eye(H.shape[0]) - H) @ P / (h * h)
            S = term if S is None else S + term
        out.append(float(np.linalg.norm(S)))
    return {"n_cubes": len(out), "max": float(max(out)),
            "mean": float(np.mean(out))}


# ---------------------------------------------------- holonomy expansion

def face_curvature_numeric(A_func_phys, x, mu, nu, eps=1e-4):
    """F_{mu nu} = d_mu A_nu - d_nu A_mu + [A_mu, A_nu] (central diff)."""
    def A(xx, m):
        return A_func_phys(tuple(xx), m)
    xp = list(x); xm = list(x); xp[mu] += eps; xm[mu] -= eps
    dmu = (A(xp, nu) - A(xm, nu)) / (2 * eps)
    xp = list(x); xm = list(x); xp[nu] += eps; xm[nu] -= eps
    dnu = (A(xp, mu) - A(xm, mu)) / (2 * eps)
    Amu, Anu = A(x, mu), A(x, nu)
    return dmu - dnu + Amu @ Anu - Anu @ Amu


def holonomy_expansion_check(d, n_list, A_func_phys, n_squares=10,
                             seed=0, n_sub=24):
    """max ||U_f - (I - h^2 F)|| over sampled plaquettes per level."""
    rng = np.random.default_rng(seed)
    rows = []
    for n in n_list:
        h = 1.0 / n
        links = make_links(d, n, A_func_phys, n_sub=n_sub)
        squares = grid_squares(d, n)
        chosen = [squares[i] for i in
                  rng.choice(len(squares), min(n_squares, len(squares)),
                             replace=False)]
        worst = 0.0
        for sq in chosen:
            U = face_holonomy(links, sq)
            v00, _, _, _, mu, nu = sq
            xc = tuple((v00[i] + 0.5) / n for i in range(d))
            F = face_curvature_numeric(A_func_phys, xc, mu, nu)
            worst = max(worst, float(np.linalg.norm(
                U - (np.eye(U.shape[0]) - h * h * F))))
        rows.append({"n": n, "h": h, "max_residual": worst})
    order = None
    if len(rows) >= 2 and rows[-2]["max_residual"] > 0 \
            and rows[-1]["max_residual"] > 0:
        order = float(np.log(rows[-2]["max_residual"]
                             / rows[-1]["max_residual"])
                      / np.log(rows[-2]["h"] / rows[-1]["h"]))
    return {"levels": rows, "estimated_order": order}


# ---------------------------------------------------- test connections

def const_so2_connection(theta):
    """A_mu(x) = theta_mu J2 for all mu: exactly integrable."""
    def A(x, mu):
        return theta[mu] * J2
    return A


def smooth_so2_connection():
    """A_mu(x) = f_mu(x) J2, smooth non-constant scalar per axis."""
    def A(x, mu):
        f = (np.sin(2 * np.pi * (x[mu] + 0.3 * x[(mu + 1) % len(x)]))
             + 0.5 * np.cos(2 * np.pi * x[(mu + 2) % len(x)]))
        return f * J2
    return A


def smooth_so3_connection(seed=7):
    """Non-abelian field: A_mu(x) = sum_k c_{mu,k} sin(2 pi x_k) E_k."""
    rng = np.random.default_rng(seed)
    E = []
    for _ in range(3):
        M = rng.normal(size=(3, 3))
        E.append(0.3 * (M - M.T))
    def A(x, mu):
        out = np.zeros((3, 3))
        for k in range(len(x)):
            out = out + np.sin(2 * np.pi * x[k]) * E[k]
        return out
    return A


# ------------------------------------------------ covariant Laplacian

def covariant_laplacian_spectrum(d, n, theta, n_eig=12):
    """Eigenvalues of the combinatorial covariant Laplacian / h^2 vs
    analytic torus spectrum for constant SO(2) connection.

    theta: per-axis connection strength (A_mu = theta_mu J2, h=1/n).
    Returns (discrete_sorted, analytic_sorted, max_abs_diff_lowest).
    """
    links = make_links(d, n, const_so2_connection(theta), n_sub=8)
    verts = grid_vertices(d, n)
    index = {v: i for i, v in enumerate(verts)}
    N = len(verts)
    L = np.zeros((N, N))  # scalar SO(2) acts diagonally in complex rep;
    # for real 2x2 we build the 2N x 2N matrix instead:
    L2 = np.zeros((2 * N, 2 * N))
    for v, w, mu in grid_edges(d, n):
        U = links[(v, w)]
        i, j = index[v], index[w]
        L2[2*i:2*i+2, 2*i:2*i+2] += U.T @ U
        L2[2*j:2*j+2, 2*j:2*j+2] += np.eye(2)
        L2[2*i:2*i+2, 2*j:2*j+2] -= U.T
        L2[2*j:2*j+2, 2*i:2*i+2] -= U
    vals = np.linalg.eigvalsh(L2) * (n * n)  # L ~ h^2 * Delta_cont
    vals = np.sort(vals)
    # analytic: modes k in Z^d, eigenvalue sum_mu (2 pi k_mu - theta_mu)^2
    # each doubly degenerate (real 2-dim rep of U(1)).
    ana = []
    R = max(2, int(np.ceil(np.sqrt(n_eig))))
    for k in iproduct(range(-R, R + 1), repeat=d):
        e = sum((2 * np.pi * k[mu] - theta[mu]) ** 2 for mu in range(d))
        ana.extend([e, e])
    ana = np.sort(np.array(ana))
    m = min(n_eig, len(vals), len(ana))
    return {"discrete": vals[:m].tolist(), "analytic": ana[:m].tolist(),
            "max_abs_diff": float(np.max(np.abs(vals[:m] - ana[:m])))}
