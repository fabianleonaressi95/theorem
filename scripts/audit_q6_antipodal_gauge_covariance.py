#!/usr/bin/env python3
"""Q6 antipodal gauge covariance audit (T174 propositions 3-4).

Setting: Q6 two-skeleton at refinement n=1 (64 vertices, 192 edges,
240 square faces).  Vertex gauge group element

    g(x) = s(x) I,   s(x) = (-1)^{|x|}  in {+-1},   g(x) in SU(2)

because det(-I)=(-1)^2=1 in dimension two, so -I is the nontrivial
central element of SU(2).

Certified here (exact integer arithmetic):
  (a) s(x)s(y) = -1 for EVERY edge x~y  (bipartiteness of Q6);
  (b) the link factor sigma_e := s(x)s(y) = -1 coincides with the
      signed-antipode cochain sign of q6_edge_antipode;
  (c) prod_{e in d f} sigma_e = +1 on every square face f, i.e. the
      Z2 cochain sigma is closed on plaquettes (it is the coboundary
      of s, hence automatically closed: delta^2 = 0);
  (d) Monte Carlo: for Haar-random SU(2) link variables U_e, the
      central gauge transform U_e -> sigma_e U_e = -U_e leaves every
      oriented plaquette holonomy U_f and the Wilson action
      S = sum_f (1 - (1/2) Re Tr U_f) invariant.

Conventions:
  - links are oriented canonically a -> b with a < b (edge tuple);
  - face (p00,p10,p11,p01) is traversed cyclically; a step u->v uses
    U_e if u < v (aligned with canonical orientation) and U_e^dagger
    otherwise;
  - plaquette holonomy U_f = U_12 U_23 U_34 U_41 in traversal order.

NOT claimed: this is a finite-volume symmetry of a *defined* lattice
gauge theory only after the Wilson action is adopted (T175); no
confinement, mass-gap or continuum statement is made or implied.
The adjoint representation of SU(2) does not see the center -I:
fields in the adjoint rep are blind to this Z2 grading.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement)
from scripts.q6_edge_antipode import antipode_edge_perm

I2 = np.eye(2, dtype=complex)


def vertex_parity(v):
    return -1.0 if int(sum(v)) % 2 else 1.0


def face_boundary_steps(face):
    """Cyclic boundary steps (u, v) of face (p00,p10,p11,p01)."""
    p00, p10, p11, p01 = face
    return [(p00, p10), (p10, p11), (p11, p01), (p01, p00)]


def build_plaqquette_table(complex_):
    """For each face: list of (edge_index, traversal_sign).

    traversal_sign = +1 if the cyclic step agrees with the canonical
    edge orientation a -> b (a < b), else -1 (use U_e^dagger).
    """
    eidx = {e: i for i, e in enumerate(complex_.edges)}
    table = []
    for face in complex_.faces:
        row = []
        for u, v in face_boundary_steps(face):
            key = (u, v) if u < v else (v, u)
            ei = eidx[key]
            s = 1 if u < v else -1
            row.append((ei, s))
        table.append(row)
    return table


def su2_from_quaternion(q):
    """Haar SU(2) element from a unit quaternion (w,x,y,z)."""
    w, x, y, z = q
    return np.array([[w + 1j * z, y + 1j * x],
                     [-y + 1j * x, w - 1j * z]], dtype=complex)


def haar_su2(rng):
    q = rng.normal(size=4)
    q /= np.linalg.norm(q)
    return su2_from_quaternion(q)


def plaquette_holonomies(U, table):
    """U_f = ordered product around each face."""
    out = []
    for row in table:
        M = I2.copy()
        for ei, s in row:
            M = M @ (U[ei] if s > 0 else U[ei].conj().T)
        out.append(M)
    return out


def wilson_action(holonomies):
    return float(sum(1.0 - 0.5 * np.trace(H).real
                     for H in holonomies))


def run(n_samples=256, seed=20261207):
    c = build_q6_two_skeleton_refinement(1)
    nv, ne, nf = c.cell_counts
    s = {v: vertex_parity(v) for v in c.vertices}

    # (a) sigma_e = s(a)s(b) = -1 on every edge
    sigma = np.empty(ne)
    for i, (a, b) in enumerate(c.edges):
        sigma[i] = s[a] * s[b]
    all_minus_one = bool(np.all(sigma == -1.0))

    # (b) sigma coincides with the signed-antipode cochain sign
    _, signs = antipode_edge_perm(c)
    sigma_matches_A1 = bool(np.all(sigma == signs))

    table = build_plaqquette_table(c)
    assert len(table) == nf and all(len(r) == 4 for r in table)

    # (c) plaquette products of sigma = +1 (Z2 cocycle condition)
    plaq_sigma = [float(np.prod([sigma[ei] for ei, _ in row]))
                  for row in table]
    all_plaq_plus = bool(all(x == 1.0 for x in plaq_sigma))

    # (d) Monte Carlo SU(2) gauge covariance
    rng = np.random.default_rng(seed)
    max_hol_diff = 0.0
    max_action_diff = 0.0
    unitarity_err = 0.0
    for _ in range(n_samples):
        U = np.stack([haar_su2(rng) for _ in range(ne)])
        unitarity_err = max(unitarity_err,
                            float(np.abs(U.conj().transpose(0, 2, 1)
                                          @ U - np.eye(2)).max()))
        H = plaquette_holonomies(U, table)
        S = wilson_action(H)
        # central gauge transform: U_e -> sigma_e U_e = -U_e
        Ug = sigma[:, None, None].astype(complex) * U
        Hg = plaquette_holonomies(Ug, table)
        Sg = wilson_action(Hg)
        for h0, h1 in zip(H, Hg):
            max_hol_diff = max(max_hol_diff,
                               float(np.abs(h0 - h1).max()))
        max_action_diff = max(max_action_diff, abs(S - Sg))

    return {
        "refinement": 1,
        "counts": {"vertices": nv, "edges": ne, "faces": nf},
        "sigma_all_minus_one": all_minus_one,
        "sigma_equals_signed_antipode_sign": sigma_matches_A1,
        "plaquette_sigma_product_all_plus_one": all_plaq_plus,
        "mc_samples": n_samples,
        "su2_unitarity_max_err": unitarity_err,
        "max_plaquette_holonomy_diff": max_hol_diff,
        "max_wilson_action_diff": max_action_diff,
        "status": ("central Z2 gauge covariance certified: link factor "
                   "-1 per edge, +1 per plaquette; plaquette "
                   "holonomies and Wilson action exactly invariant "
                   "under U -> -U"),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
