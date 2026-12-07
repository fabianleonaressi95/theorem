#!/usr/bin/env python3
"""Overlap audit: PSU hourglass field sectors vs Hodge-Whitney triplets.

Decisive test proposed after PR #846 / the PSU vector-field model:
do the two anisotropic FEEC triplets reappear in the decomposition of
the PSU field on the hourglass?

Spaces bridged:
  - HW side: six M1-orthonormal low H^1 eigenmodes X (192 edges) of the
    Q6 two-skeleton at refinement n=1, split as triplet A = cols 0:3,
    triplet B = cols 3:6 (cluster_size=3 convention of
    audit_q6_feec_excess_mode_localization).
  - PSU side: V = V^c + V^r (+ optional frame-dragging V^rot) sampled
    on edge midpoints, contracted with edge tangents -> 1-cochains
    F^c, F^r, F^rot in the SAME edge space.

Embedding ansatz (documented, not derived):
  vertex p in {0,1}^6 -> sign vector s = 2p-1.
  Orthogonal frame in R^6: n=(1..1)/sqrt6 (certified polar axis),
  a=(1,-1,0,0,0,0)/sqrt2, b=(0,0,1,-1,0,0)/sqrt2.
  phi = atan2(s.b, s.a)  (fallback atan2(s6,s5) on the 16 degenerate
  vertices), z = (s.n)/sqrt6 scaled to [-0.95,0.95].
  Position = (r_hg(z) cos phi, r_hg(z) sin phi, z) with a |s5+s6|
  radius modulation to resolve the remaining 2-to-1 fibres.
  The certified antipode A(h)=-h induces central inversion
  x -> -x on the hourglass (equatorial reflection + pi rotation).

Outputs:
  - overlap matrix C = X^T M1 [F^c F^r F^rot] (6 x 3)
  - block Frobenius norms per (triplet, sector)
  - Z2 parity content of each HW mode and each PSU cochain under the
    edge permutation induced by A(h) = -h
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_q6_singular_feec_refinement import (
    build_q6_two_skeleton_refinement)
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
from scripts.audit_q6_feec_eigenspace_transport import _hodge1_eigensystem
from scripts.psu_hourglass_vector_field import (
    hourglass_radius, psu_lattice, psu_field, sector_fields,
    frame_dragging)

SQ6 = np.sqrt(6.0)
NHAT = np.ones(6) / SQ6
AHAT = np.array([1, -1, 0, 0, 0, 0], dtype=float) / np.sqrt(2)
BHAT = np.array([0, 0, 1, -1, 0, 0], dtype=float) / np.sqrt(2)


def vertex_signs(p):
    return 2.0 * np.asarray(p, dtype=float) - 1.0


def embed_vertex(s, r_e=0.35, r_p=1.0, L=1.0, p=2.0):
    """Embed one sign vector s in {+-1}^6 onto the hourglass."""
    x6, y6, z6 = float(s @ AHAT), float(s @ BHAT), float(s @ NHAT)
    rho = np.hypot(x6, y6)
    if rho > 1e-12:
        phi = np.arctan2(y6, x6)
    else:
        # degenerate fibre: use remaining bits (odd under antipode)
        phi = np.arctan2(s[5], s[4])
    z = 0.95 * L * z6 / SQ6
    mod = 1.0 + 0.10 * abs(s[4] + s[5]) / 2.0   # |.| is A-invariant
    r = hourglass_radius(z, r_e=r_e, r_p=r_p, L=L, p=p) * mod
    return np.array([r * np.cos(phi), r * np.sin(phi), z])


def embed_all(vertices, **kw):
    return np.stack([embed_vertex(vertex_signs(v), **kw)
                     for v in vertices])


def edge_data(complex_):
    """Return edge endpoint vertex indices, midpoints, unit tangents."""
    edges = complex_.edges
    vi = {v: i for i, v in enumerate(complex_.vertices)}
    eu = np.array([vi[e[0]] for e in edges])
    ev = np.array([vi[e[1]] for e in edges])
    return eu, ev


def antipode_edge_perm(complex_):
    """Permutation of edge indices under vertex antipode p -> 1-p.

    The bit-complement is order-reversing on vertex tuples, so the
    canonical (sorted) edge key flips orientation for EVERY edge:
    the induced action on 1-cochains is the SIGNED permutation
    A1 = -P, not P.  Returns (perm, signs) with signs = -1.
    """
    edges = complex_.edges
    eidx = {e: i for i, e in enumerate(edges)}
    perm = np.empty(len(edges), dtype=int)
    signs = np.empty(len(edges))
    for i, (a, b) in enumerate(edges):
        aa = tuple(1 - np.asarray(a))
        bb = tuple(1 - np.asarray(b))
        # canonical edges have a < b; complement reverses the order,
        # so aa > bb for EVERY edge -> the cochain sign is always -1
        assert aa > bb
        key, s = (bb, aa), -1.0
        perm[i] = eidx[key]
        signs[i] = s
    return perm, signs


def cochain_from_field(Xe, edges_uv, Vfun):
    """F_e = V(midpoint) . tangent for each edge."""
    eu, ev = edges_uv
    mids = 0.5 * (Xe[eu] + Xe[ev])
    tang = Xe[ev] - Xe[eu]
    tang /= np.linalg.norm(tang, axis=1, keepdims=True)
    Vm = Vfun(mids)
    return np.sum(Vm * tang, axis=1)


def signed_action(F, perm, signs):
    """(A1 F)_e = sign_e * F_{perm(e)}  for a 1-cochain F."""
    return signs * F[perm]


def parity_content(F, perm, signs):
    """Even/odd decomposition under the SIGNED antipodal action."""
    Fp = signed_action(F, perm, signs)
    Fe = 0.5 * (F + Fp)
    Fo = 0.5 * (F - Fp)
    n2 = np.sum(F * F)
    return (float(np.sum(Fe * Fe) / max(n2, 1e-300)),
            float(np.sum(Fo * Fo) / max(n2, 1e-300)))


def run(n_lobe=16, seed=7, include_rotation=True):
    complex_ = build_q6_two_skeleton_refinement(1)
    nv, ne, nf = complex_.cell_counts
    assert (nv, ne, nf) == (64, 192, 240), complex_.cell_counts

    M0, M1, M2 = assemble_l2_masses(complex_)
    M0 = M0.toarray() if hasattr(M0, "toarray") else np.asarray(M0)
    M1c = M1.toarray() if hasattr(M1, "toarray") else np.asarray(M1)
    M2 = M2.toarray() if hasattr(M2, "toarray") else np.asarray(M2)

    _, _, values, X, _ = _hodge1_eigensystem(1, 6)
    assert X.shape == (ne, 6)

    Xe = embed_all(complex_.vertices)
    eu, ev = edge_data(complex_)

    lat = psu_lattice(n_per_lobe=n_lobe, seed=seed)

    def Vc(x):
        return sector_fields(x, lat, strength=0.05, screen=0.8,
                             chunk=512)[2]

    def Vr(x):
        return sector_fields(x, lat, strength=0.05, screen=0.8,
                             chunk=512)[3]

    def Vrot(x):
        return frame_dragging(np.atleast_2d(x), Omega0=1.5,
                              r0=0.35, width=0.3)

    def VN(x):   # north (PSU) lobe only
        latN = {"X": lat["X"][lat["sector"] > 0],
                "D": lat["D"][lat["sector"] > 0]}
        return psu_field(x, latN, strength=0.05, screen=0.8,
                         chunk=512)

    def VS(x):   # south (Anti-Twin) lobe only
        latS = {"X": lat["X"][lat["sector"] < 0],
                "D": lat["D"][lat["sector"] < 0]}
        return psu_field(x, latS, strength=0.05, screen=0.8,
                         chunk=512)

    def Vtot(x):
        return (sector_fields(x, lat, strength=0.05, screen=0.8,
                              chunk=512)[0]
                + frame_dragging(np.atleast_2d(x), Omega0=1.5,
                                 r0=0.35, width=0.3))

    Fc = cochain_from_field(Xe, (eu, ev), Vc)
    Fr = cochain_from_field(Xe, (eu, ev), Vr)
    Frot = cochain_from_field(Xe, (eu, ev), Vrot) if include_rotation \
        else np.zeros(ne)
    Ft = cochain_from_field(Xe, (eu, ev), Vtot)
    FN = cochain_from_field(Xe, (eu, ev), VN)
    FS = cochain_from_field(Xe, (eu, ev), VS)

    # overlaps: C[i_mode, j_sector] = <psi_i, F_j>_{M1}
    sectors = {"c": Fc, "r": Fr, "rot": Frot, "tot": Ft,
               "N": FN, "S": FS}
    C = {}
    for name, F in sectors.items():
        C[name] = X.T @ (M1c @ F)
    Cmat = np.stack([C["c"], C["r"], C["rot"]], axis=1)  # 6 x 3

    # block structure: triplet A rows 0:3, triplet B rows 3:6
    blocks = {}
    for tname, sl in (("A", slice(0, 3)), ("B", slice(3, 6))):
        for sname in ("c", "r", "rot"):
            blk = Cmat[sl, {"c": 0, "r": 1, "rot": 2}[sname]]
            blocks[(tname, sname)] = float(np.linalg.norm(blk))

    # parity under the SIGNED antipodal action A1 = -P on 1-cochains
    perm, signs = antipode_edge_perm(complex_)
    parity_modes = [parity_content(X[:, j], perm, signs)
                    for j in range(6)]
    parity_sectors = {k: parity_content(F, perm, signs)
                      for k, F in sectors.items()}

    # algebraic checks on the signed action
    A1 = np.diag(signs)[:, perm]          # (A1 F)_e = s_e F_{perm(e)}
    # A1^2 = I ?
    A1sq = A1 @ A1
    involution_err = float(np.abs(A1sq - np.eye(ne)).max())
    # A1^T M1 A1 = M1 ?  (M1-orthogonality of the symmetry)
    isom_err = float(np.abs(A1.T @ M1c @ A1 - M1c).max())
    # [A1, FEEC operator] = 0 ?  operator as in _hodge1_eigensystem
    d0 = complex_.d0.toarray().astype(float)
    d1 = complex_.d1.toarray().astype(float)
    Aop = (M1c @ d0 @ np.linalg.solve(M0, d0.T @ M1c)
           + d1.T @ M2 @ d1)
    comm_err = float(np.abs(A1 @ Aop - Aop @ A1).max()
                     / max(np.abs(Aop).max(), 1e-300))

    # parity-projected overlaps: since HW modes are pure Z2 eigenstates,
    # <psi_even, F> only sees the even part of F.  Compare sector
    # content of F_even (couples to triplet A) vs F_odd (triplet B).
    parity_overlap = {}
    for name, F in sectors.items():
        Fp = signed_action(F, perm, signs)
        for pname, Fp_ in (("even", 0.5 * (F + Fp)),
                           ("odd", 0.5 * (F - Fp))):
            coeff = X.T @ (M1c @ Fp_)
            parity_overlap[f"{name}|{pname}"] = {
                "tripletA_norm": float(np.linalg.norm(coeff[0:3])),
                "tripletB_norm": float(np.linalg.norm(coeff[3:6])),
            }

    # energy ratio of the parity sectors of the total field,
    # in the M1 inner product -- compare with FEEC residual ratio
    Ft_p = signed_action(Ft, perm, signs)
    Ft_even = 0.5 * (Ft + Ft_p)
    Ft_odd = 0.5 * (Ft - Ft_p)
    E_even = float(Ft_even @ M1c @ Ft_even)
    E_odd = float(Ft_odd @ M1c @ Ft_odd)

    return {
        "n_lobe": n_lobe, "seed": seed,
        "hodge_eigenvalues": [float(v) for v in values],
        "overlap_C_6x3": Cmat.tolist(),
        "block_frobenius": {f"{a}|{b}": v for (a, b), v in
                            blocks.items()},
        "mode_parity_even_odd": parity_modes,
        "sector_parity_even_odd": parity_sectors,
        "parity_projected_overlaps": parity_overlap,
        "signed_action_checks": {
            "A1_squared_minus_I_max": involution_err,
            "A1T_M1_A1_minus_M1_max": isom_err,
            "commutator_A1_FEECop_relative": comm_err,
        },
        "parity_sector_energies_M1": {
            "even": E_even, "odd": E_odd,
            "ratio_even_over_odd": E_even / max(E_odd, 1e-300),
        },
        "edge_perm_fixed_points": int(np.sum(perm == np.arange(ne))),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2))
