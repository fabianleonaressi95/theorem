"""Periodic 3D cubical DEC refinement used to test GSH Maxwell dispersion.

This is a Q6-informed *candidate spatial realization*: three orthogonal
coordinate directions are selected, then periodic boundary conditions and
refinement are added. It is not a canonical cut-and-project map from Q6,
nor a claim that the finite Q6 graph itself is periodic.

For a cubic torus of side length L and N cells per direction, h=L/N.
The primal/dual DEC Hodge weights in 3D are
    star_1 = dual_face_area / primal_edge_length = h
    star_2 = dual_edge_length / primal_face_area = 1/h.
They make both quadratic forms converge with the same h^3 cell-volume
scaling. The source-free Maxwell generalized eigenproblem is
    D1.T star_2 D1 a = omega^2 star_1 a,
on the Gauss-compatible transverse subspace.

The exact Bloch symbol has two transverse eigenvalues
    omega^2(k) = (4/h^2) sum_i sin^2(k_i h/2)
and one longitudinal gauge eigenvalue zero. This finite-difference
dispersion is derived from the incidence matrices, not fitted to a target
light speed. Its low-k limit is isotropic with c_eff=1 in the chosen
units; physical calibration of units/material constants is not supplied.
"""
from __future__ import annotations

from itertools import combinations
import numpy as np
from scipy.sparse import coo_matrix


def _vertex_id(x, n):
    return int(x[0] + n * (x[1] + n * x[2]))


def build_periodic_cubical_3d(n, length=1.0, axes=(0, 1, 2)):
    """Build C0,C1,C2 incidence matrices on an N^3 periodic cubic torus."""
    n = int(n)
    length = float(length)
    axes = tuple(int(a) for a in axes)
    if n < 3:
        raise ValueError("n must be >= 3 to avoid degenerate periodic cells")
    if not np.isfinite(length) or length <= 0:
        raise ValueError("length must be finite and positive")
    if len(axes) != 3 or len(set(axes)) != 3 or any(a < 0 or a >= 6 for a in axes):
        raise ValueError("axes must be three distinct Q6 coordinate indices in 0..5")

    vertices = [(i, j, k) for k in range(n) for j in range(n) for i in range(n)]
    V = len(vertices)
    vertex_index = {x: _vertex_id(x, n) for x in vertices}
    edges = [(v, a) for v in vertices for a in range(3)]
    edge_index = {key: i for i, key in enumerate(edges)}
    faces = [(v, i, j) for v in vertices for i, j in combinations(range(3), 2)]
    edge_rows, edge_cols, edge_vals = [], [], []
    for e, (v, axis) in enumerate(edges):
        w = list(v)
        w[axis] = (w[axis] + 1) % n
        edge_rows.extend((e, e))
        edge_cols.extend((vertex_index[v], vertex_index[tuple(w)]))
        edge_vals.extend((-1, 1))
    D0 = coo_matrix((edge_vals, (edge_rows, edge_cols)), shape=(3 * V, V), dtype=np.int8).tocsr()

    face_rows, face_cols, face_vals = [], [], []
    for f, (v, i, j) in enumerate(faces):
        vi = list(v); vi[i] = (vi[i] + 1) % n
        vj = list(v); vj[j] = (vj[j] + 1) % n
        face_boundary = (
            ((v, i), 1),
            ((tuple(vi), j), 1),
            ((tuple(vj), i), -1),
            ((v, j), -1),
        )
        for key, sign in face_boundary:
            face_rows.append(f)
            face_cols.append(edge_index[key])
            face_vals.append(sign)
    D1 = coo_matrix(
        (face_vals, (face_rows, face_cols)), shape=(3 * V, 3 * V), dtype=np.int8
    ).tocsr()

    h = length / n
    star1 = np.full(3 * V, h, dtype=float)
    star2 = np.full(3 * V, 1.0 / h, dtype=float)
    return {
        "N": n, "length": length, "h": h, "axes": axes,
        "vertices": tuple(vertices), "edges": tuple(edges), "faces": tuple(faces),
        "vertex_index": vertex_index, "edge_index": edge_index,
        "D0": D0, "D1": D1, "star1": star1, "star2": star2,
        "dims": {"C0": V, "C1": 3 * V, "C2": 3 * V},
        "hodge_convention": "star1=h; star2=1/h; unit epsilon=mu=1",
    }


def periodic_maxwell_fields(A, Adot, varphi, data):
    """Compute E=Adot-D0 varphi and B=D1 A on the periodic complex."""
    A = np.asarray(A, dtype=float)
    Adot = np.asarray(Adot, dtype=float)
    varphi = np.asarray(varphi, dtype=float)
    ne = data["D0"].shape[0]
    nv = data["D0"].shape[1]
    if A.shape != (ne,) or Adot.shape != (ne,) or varphi.shape != (nv,):
        raise ValueError("A, Adot, varphi have incompatible cochain dimensions")
    if not all(np.all(np.isfinite(x)) for x in (A, Adot, varphi)):
        raise ValueError("fields must be finite")
    return {"E": Adot - data["D0"] @ varphi, "B": data["D1"] @ A}


def periodic_gauge_transform(A, Adot, varphi, lam, lam_dot, data):
    """Apply A->A+D0 lambda, varphi->varphi+lambda_dot."""
    D0 = data["D0"]
    A = np.asarray(A, dtype=float); Adot = np.asarray(Adot, dtype=float)
    varphi = np.asarray(varphi, dtype=float)
    lam = np.asarray(lam, dtype=float); lam_dot = np.asarray(lam_dot, dtype=float)
    if A.shape != (D0.shape[0],) or Adot.shape != A.shape:
        raise ValueError("edge cochains have invalid shape")
    if varphi.shape != (D0.shape[1],) or lam.shape != varphi.shape or lam_dot.shape != varphi.shape:
        raise ValueError("vertex cochains have invalid shape")
    return {"A": A + D0 @ lam, "Adot": Adot + D0 @ lam_dot,
            "varphi": varphi + lam_dot}


def periodic_gauss_residual(E, data, charge=None):
    """Return D0.T star1 E-rho."""
    E = np.asarray(E, dtype=float)
    D0 = data["D0"]
    if E.shape != (D0.shape[0],):
        raise ValueError("E has invalid edge-cochain shape")
    rho = np.zeros(D0.shape[1]) if charge is None else np.asarray(charge, dtype=float)
    if rho.shape != (D0.shape[1],):
        raise ValueError("charge has invalid vertex-cochain shape")
    return D0.T @ (data["star1"] * E) - rho


def periodic_bloch_dispersion(mode, n, length=1.0):
    """Return the three Bloch eigenfrequencies for integer torus mode.

    The first is the longitudinal pure-gauge branch (zero); the other two
    are degenerate transverse branches.
    """
    mode = np.asarray(mode, dtype=int)
    n = int(n); length = float(length)
    if mode.shape != (3,) or n < 3 or not np.isfinite(length) or length <= 0:
        raise ValueError("mode must be a 3-vector; n>=3 and length>0 required")
    h = length / n
    k = 2.0 * np.pi * mode / length
    omega2_transverse = float(4.0 / h**2 * np.sum(np.sin(np.pi * mode / n)**2))
    return {
        "mode": tuple(int(x) for x in mode),
        "k": k,
        "k_norm": float(np.linalg.norm(k)),
        "omega_squared": np.array([0.0, omega2_transverse, omega2_transverse]),
        "omega": np.array([0.0, np.sqrt(omega2_transverse), np.sqrt(omega2_transverse)]),
        "phase_speed": float(np.sqrt(omega2_transverse) / np.linalg.norm(k)) if np.linalg.norm(k) else 0.0,
        "transverse_degeneracy": 2,
    }


def audit_periodic_refinement(n_values=(12, 24, 48), length=1.0):
    """Audit exact incidence, Hodge positivity, gauge symmetry and low-k isotropy."""
    n_values = tuple(int(n) for n in n_values)
    if not n_values or any(n < 3 for n in n_values):
        raise ValueError("n_values must be a nonempty sequence with n>=3")
    topological = []
    for n in sorted(set(n_values)):
        d = build_periodic_cubical_3d(n, length)
        defect = d["D1"] @ d["D0"]
        topological.append({
            "N": n, "h": d["h"], "vertices": d["dims"]["C0"],
            "edges": d["dims"]["C1"], "faces": d["dims"]["C2"],
            "D1D0_nnz": int(defect.nnz),
            "star1_positive": bool(np.all(d["star1"] > 0)),
            "star2_positive": bool(np.all(d["star2"] > 0)),
        })

    # Equal |k| shells: (3,0,0) and (2,2,1) both have |mode|^2=9.
    directions = ((3, 0, 0), (2, 2, 1))
    dispersion = []
    for n in sorted(set(n_values)):
        entries = [periodic_bloch_dispersion(m, n, length) for m in directions]
        speeds = [x["phase_speed"] for x in entries]
        dispersion.append({
            "N": n,
            "phase_speeds": speeds,
            "relative_directional_spread": float((max(speeds)-min(speeds))/np.mean(speeds)),
            "mean_phase_speed": float(np.mean(speeds)),
        })

    return {
        "audit": "GSH_PERIODIC_CUBICAL_DEC_REFINEMENT",
        "topology": topological,
        "low_k_isotropy": dispersion,
        "checks": {
            "D1D0_exact_all_refinements": all(x["D1D0_nnz"] == 0 for x in topological),
            "positive_geometric_hodge_weights": all(x["star1_positive"] and x["star2_positive"] for x in topological),
            "directional_spread_decreases": dispersion[-1]["relative_directional_spread"] < dispersion[0]["relative_directional_spread"],
            "phase_speed_converges_to_unit_speed": abs(dispersion[-1]["mean_phase_speed"] - 1.0) < abs(dispersion[0]["mean_phase_speed"] - 1.0),
        },
        "interpretation": {
            "continuum_candidate_speed": 1.0,
            "units": "geometric units with epsilon=mu=1",
            "scope": "periodic 3D cubic DEC surrogate using three selected Q6 axes",
            "not_established": [
                "canonical Q6 cut-and-project derivation of the 3D torus",
                "Lorentzian symmetry of the Q6 substrate",
                "physical calibration of c_eff",
                "experimental aether or preferred-frame evidence",
            ],
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit_periodic_refinement(), indent=2))
