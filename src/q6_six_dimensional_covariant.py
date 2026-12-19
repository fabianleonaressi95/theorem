"""Six-dimensional cubical covariant Hodge operators with smooth SO(3) links.

K_n is the non-periodic cubical subdivision of [0,1]^6 with n intervals
per coordinate. K_1 is exactly the 64-vertex Q6 cube. A smooth so(3)
connection is sampled at edge midpoints and exponentiated to orthogonal
parallel transports.

D0:C0->C1 and D1:C1->C2 are assembled with target-stalk edge values and
face-basepoint 2-cochains. For curved links D1 D0 is the plaquette-holonomy
obstruction, not zero. The degree-one Hodge operator is

    Delta_1 = D0 D0* + D1* D1,

with delta represented by the Euclidean adjoints. This is an exact finite
matrix construction. The reported spectrum is NUMERIC and its refinement
is exploratory; no operator-norm or spectral convergence theorem is claimed.

This module does NOT yet implement a discrete rough Laplacian plus an
independent curvature-action term. Thus a full discrete Weitzenboeck
identity remains OPEN, rather than being inferred from the Hodge definition.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations, product
from math import pi
import numpy as np
from scipy.linalg import expm
from scipy.sparse import coo_matrix, csr_matrix
from scipy.sparse.linalg import eigsh


_J = (
    np.array([[0., 0., 0.], [0., 0., -1.], [0., 1., 0.]]),
    np.array([[0., 0., 1.], [0., 0., 0.], [-1., 0., 0.]]),
    np.array([[0., -1., 0.], [1., 0., 0.], [0., 0., 0.]]),
)
_I3 = np.eye(3)


def smooth_so3_connection(x: np.ndarray, scale: float = 1.0) -> np.ndarray:
    """Six so(3)-valued components with genuine noncommuting variation."""
    x = np.asarray(x, dtype=float)
    if not np.isfinite(scale):
        raise ValueError("connection scale must be finite")
def smooth_so3_connection(x: np.ndarray) -> np.ndarray:
    """Six so(3)-valued components with genuine noncommuting variation."""
    x = np.asarray(x, dtype=float)
    if x.shape != (6,):
        raise ValueError("x must have six coordinates")
    out = []
    for mu in range(6):
        a, b, c = mu % 3, (mu + 1) % 3, (mu + 2) % 3
        out.append(
            (0.18 + 0.045*np.sin(2*pi*x[(mu + 3) % 6])) * _J[a]
            + 0.075*np.sin(2*pi*x[(mu + 1) % 6]) * _J[b]
            + 0.055*np.cos(2*pi*x[(mu + 2) % 6]) * _J[c]
        )
    return float(scale) * np.asarray(out)
    return np.asarray(out)


def _vertices(n: int):
    coords = tuple(product(range(n + 1), repeat=6))
    return coords, {p: i for i, p in enumerate(coords)}


def _edge_cells(n: int, coords, index):
    edges = []
    for p in coords:
        for mu in range(6):
            if p[mu] < n:
                q = list(p)
                q[mu] += 1
                edges.append((p, tuple(q), mu))
    return tuple(edges), {(p, mu): i for i, (p, _q, mu) in enumerate(edges)}


def _face_cells(n: int, coords, index):
    faces = []
    for p in coords:
        for mu, nu in combinations(range(6), 2):
            if p[mu] < n and p[nu] < n:
                p_mu = list(p)
                p_mu[mu] += 1
                p_nu = list(p)
                p_nu[nu] += 1
                p_munu = list(p)
                p_munu[mu] += 1
                p_munu[nu] += 1
                faces.append((p, tuple(p_mu), tuple(p_munu), tuple(p_nu), mu, nu))
    return tuple(faces)


def _edge_transport(p, mu, h, connection_scale=1.0):
    midpoint = np.asarray(p, dtype=float) * h
    midpoint[mu] += 0.5*h
    return expm(h * smooth_so3_connection(midpoint, connection_scale)[mu])
def _edge_transport(p, mu, h):
    midpoint = np.asarray(p, dtype=float) * h
    midpoint[mu] += 0.5*h
    return expm(h * smooth_so3_connection(midpoint)[mu])


@dataclass
class CovariantCubicalComplex:
    n: int
    vertices: tuple
    edges: tuple
    faces: tuple
    d0: csr_matrix
    d1: csr_matrix
    links: dict
    edge_index: dict

    @property
    def vertex_count(self):
        return len(self.vertices)

    @property
    def edge_count(self):
        return len(self.edges)

    @property
    def face_count(self):
        return len(self.faces)

    def laplacian_degree_one(self) -> csr_matrix:
        """Positive semidefinite Delta_1 = D0 D0* + D1* D1."""
        out = self.d0 @ self.d0.T + self.d1.T @ self.d1
        return (0.5 * (out + out.T)).tocsr()

    def face_holonomy(self, face):
        p0, p1, p2, p3, mu, nu = face
        U01 = self.links[(p0, mu)]
        U12 = self.links[(p1, nu)]
        U23 = self.links[(p3, mu)].T
        U30 = self.links[(p0, nu)].T
        return U30 @ U23 @ U12 @ U01

    def holonomy_defect_norm(self):
        return float(np.sqrt(sum(
            np.linalg.norm(self.face_holonomy(f) - _I3, ord="fro")**2
            for f in self.faces
        )))

    def d1d0_holonomy_defect_norm(self):
        return float(np.linalg.norm((self.d1 @ self.d0).data))


def build_covariant_complex(
    n: int, *, flat: bool = False, connection_scale: float = 1.0
) -> CovariantCubicalComplex:
    """Build K_n and rank-three coboundaries; scale=0 is the flat limit."""
    if int(n) != n or n < 1:
        raise ValueError("n must be a positive integer")
    if not np.isfinite(connection_scale):
        raise ValueError("connection_scale must be finite")
def build_covariant_complex(n: int, *, flat: bool = False) -> CovariantCubicalComplex:
    """Build K_n and its rank-three covariant cellular coboundaries."""
    if int(n) != n or n < 1:
        raise ValueError("n must be a positive integer")
    n = int(n)
    coords, vertex_index = _vertices(n)
    edges, edge_index = _edge_cells(n, coords, vertex_index)
    faces = _face_cells(n, coords, vertex_index)

    links = {}
    for p, _q, mu in edges:
        links[(p, mu)] = _I3.copy() if flat else _edge_transport(p, mu, 1.0/n, connection_scale)
        links[(p, mu)] = _I3.copy() if flat else _edge_transport(p, mu, 1.0/n)

    # Block sparse D0: edge cochain at its positive endpoint q.
    r0, c0, v0 = [], [], []
    for ei, (p, q, mu) in enumerate(edges):
        U = links[(p, mu)]
        ip, iq = vertex_index[p], vertex_index[q]
        for a in range(3):
            for b in range(3):
                r0.append(3*ei+a); c0.append(3*ip+b); v0.append(-U[a, b])
                if a == b:
                    r0.append(3*ei+a); c0.append(3*iq+b); v0.append(1.0)
    d0 = coo_matrix(
        (v0, (r0, c0)), shape=(3*len(edges), 3*len(coords))
    ).tocsr()

    # D1 transports each oriented boundary edge value back to the face base.
    r1, c1, v1 = [], [], []
    for fi, face in enumerate(faces):
        p0, p1, p2, p3, mu, nu = face
        path = (p0, p1, p2, p3, p0)
        prefix_to_base = _I3.copy()  # current path vertex -> p0
        for s in range(4):
            a, b = path[s], path[s+1]
            axis = mu if s in (0, 2) else nu
            lo, hi = (a, b) if a[axis] < b[axis] else (b, a)
            ei = edge_index[(lo, axis)]
            positive = (a == lo)
            if positive:
                # The canonical edge value lives at b; transport b -> base.
                U_ba = links[(lo, axis)].T
                coefficient = prefix_to_base @ U_ba
                sign = 1.0
            else:
                # The canonical edge value lives at a; transport a -> base.
                coefficient = prefix_to_base
                sign = -1.0
                U_ba = links[(lo, axis)]
            block = sign * coefficient
            for aa in range(3):
                for bb in range(3):
                    value = block[aa, bb]
                    if value != 0.0:
                        r1.append(3*fi+aa)
                        c1.append(3*ei+bb)
                        v1.append(float(value))
            prefix_to_base = prefix_to_base @ U_ba

    d1 = coo_matrix(
        (v1, (r1, c1)), shape=(3*len(faces), 3*len(edges))
    ).tocsr()

    return CovariantCubicalComplex(
        n=n, vertices=coords, edges=edges, faces=faces,
        d0=d0, d1=d1, links=links, edge_index=edge_index,
    )


def low_spectrum(laplacian: csr_matrix, k: int = 6) -> list[float]:
    """Smallest eigenvalues of the symmetric degree-one Hodge matrix."""
    if laplacian.shape[0] <= 3*k:
        vals = np.linalg.eigvalsh(laplacian.toarray())[:k]
    else:
        vals = eigsh(laplacian, k=k, which="SM", return_eigenvectors=False,
                     tol=2e-7, maxiter=5000)
        vals = np.sort(vals)
    return [float(max(0.0, x)) for x in vals]


def refinement_report(levels=(1, 2)) -> dict:
    """Report exact cell counts, curvature obstruction, PSD and low spectrum."""
    rows = []
    for n in levels:
        complex_ = build_covariant_complex(n)
        L1 = complex_.laplacian_degree_one()
        spectrum = low_spectrum(L1)
        holonomy = complex_.holonomy_defect_norm()
        composition = complex_.d1d0_holonomy_defect_norm()
        rows.append({
            "n": int(n), "h": 1.0/int(n),
            "vertices": complex_.vertex_count,
            "edges": complex_.edge_count,
            "squares": complex_.face_count,
            "d0_shape": list(complex_.d0.shape),
            "d1_shape": list(complex_.d1.shape),
            "d1d0_fro": composition,
            "independent_face_holonomy_defect_fro": holonomy,
            "d1d0_holonomy_match_abs": abs(composition-holonomy),
            "laplacian_shape": list(L1.shape),
            "laplacian_symmetry_fro": float(np.linalg.norm((L1-L1.T).data)),
            "laplacian_min_eigenvalue_estimate": spectrum[0],
            "lowest_six_eigenvalues": spectrum,
            "h2_scaled_lowest_six": [float(x/(1.0/int(n))**2) for x in spectrum],
        })
    return {
        "status": "NUMERIC_6D_COVARIANT_CUBICAL_HODGE_REFINEMENT",
        "domain": "non-periodic Euclidean [0,1]^6",
        "n1_identification": "K_1 is the 64-vertex, 192-edge, 240-square Q6 2-skeleton",
        "fiber": "R^3 with smooth non-Abelian SO(3) edge parallel transports",
        "operators": [
            "D0:C0->C1 with edge values in target stalks",
            "D1:C1->C2 with face values transported to the face basepoint",
            "delta_0=D0*, delta_1=D1* under Euclidean counting inner products",
            "Delta_1=D0 D0* + D1* D1",
        ],
        "curvature": "D1 D0 is the plaquette holonomy obstruction; it is nonzero for the sampled curved connection",
        "rows": rows,
        "epistemic_limits": [
            "Cell counts and sparse matrix identities are exact finite-dimensional constructions.",
            "The smooth connection is sampled by midpoint exponential links; spectral values are NUMERIC.",
            "The degree-one Hodge operator is PSD by construction; numerical eigenvalues are only a diagnostic.",
            "No operator-norm, strong-resolvent, Mosco, or spectral convergence theorem is established.",
            "The independent discrete rough-Laplacian plus curvature-action side of a full Weitzenboeck formula is NOT YET IMPLEMENTED.",
            "No Lorentzian, Spin(1,3), or TEGR conclusion follows.",
        ],
    }
