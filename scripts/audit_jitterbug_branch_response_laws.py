#!/usr/bin/env python3
"""Response-law analysis of the Extended Jitterbug kinematic branch.

Applies the four RGS-PRISM-Q6 modules to the certified 1-DOF branch
(arc <= 2.02, closure residuals <= 1.3e-13) saved by
`audit_jitterbug_extended_kinematic_closure.py`:

  M1  gradient-centroid law: dc/dtau = Cov_p(v,phi) = Sigma_p g for
      affine potentials.  We compute the landmark covariance Sigma(s),
      the centroid velocity dc/ds along the branch, the effective
      gradient g*(s) = Sigma^{-1} dc/ds, per-face planar response, and
      the non-conformal strain eps_ij relative to the vertex-skeleton
      similarity scale lambda_V(s).

  M2  Green-Kubo proxy: stress observable = deviatoric landmark
      covariance; arc-lag autocorrelation and its integral.  The branch
      parameter is pseudo-arclength, NOT physical time: all transport
      numbers are arc-time proxies, not Pa*s viscosities.

  M3  Liouville generator: L = d/ds along the branch
      ((e^{sL} f)(q0) = f(q(s))).  Conserved quantities checked
      numerically (dihedral angles are first integrals).

  M4  Q6 hypercube law: holonomy/curvature invariants along the branch.
      The Q6 plaquette correspondence is NOT established; we report
      only what the Jitterbug geometry itself certifies.

Classification tags: EXACT / NUMERIC / CONDITIONAL / OPEN.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import scripts.audit_jitterbug_extended_kinematic_closure as KC
from scripts.audit_jitterbug_octahedron_face_midpoint_kinematics import (
    EDGES, FACES, face_edges,
)

BRANCH_NPZ = "/tmp/jitterbug_branch_hist.npz"


# ---------------------------------------------------------------- M1 ----
def landmark_covariance(X, weights=None):
    """Covariance Sigma_p = sum_i p_i (v_i-c)(v_i-c)^T of landmark cloud."""
    X = np.asarray(X, float)
    n = len(X)
    if weights is None:
        p = np.full(n, 1.0 / n)
    else:
        p = np.asarray(weights, float)
        p = p / p.sum()
    c = p @ X
    D = X - c
    return c, (D * p[:, None]).T @ D


def support_series(qs):
    """(n_steps, 42, 3) support landmark trajectories."""
    return np.array([KC.support_landmarks(KC.unpack(q)) for q in qs])


def face_index_lists():
    """For each face f: indices into SUPPORT_KEYS of its 6 hexagon
    vertices (3 edge midpoints + 3 Cardan points)."""
    out = []
    for fi in range(8):
        idx = []
        fes = set(face_edges(fi))
        for k, key in enumerate(KC.SUPPORT_KEYS):
            if key[0] == "M" and key[1] in fes:
                idx.append(k)
            elif key[0] == "C" and key[1] == fi:
                idx.append(k)
        assert len(idx) == 6, (fi, idx)
        out.append(idx)
    return out


def strain_vs_vertex_scale(X0, X1, lam_v):
    """eps_ij = d_ij(X1) / (lam_v * d_ij(X0)) - 1 over all landmark pairs
    with d0 > tol.  lam_v is the vertex-skeleton similarity scale."""
    n = len(X0)
    iu = np.triu_indices(n, 1)
    D0 = np.linalg.norm(X0[:, None] - X0[None], axis=-1)[iu]
    D1 = np.linalg.norm(X1[:, None] - X1[None], axis=-1)[iu]
    m = D0 > 1e-9
    return (D1[m] / (lam_v * D0[m]) - 1.0), D0[m]


def module1(Xs, arcs):
    """Gradient-centroid + metric response along the branch."""
    n = len(Xs)
    cents = np.array([x.mean(axis=0) for x in Xs])
    dc_ds = np.gradient(cents, arcs, axis=0, edge_order=2)
    sig = np.array([landmark_covariance(x)[1] for x in Xs])
    cents_cov = np.array([landmark_covariance(x)[0] for x in Xs])
    # effective gradient g*(s) = Sigma^{-1} dc/ds (uniform weights)
    gstar = np.array([np.linalg.lstsq(sig[i], dc_ds[i], rcond=None)[0]
                      for i in range(n)])
    gnorm = np.linalg.norm(gstar, axis=1)
    # strain relative to vertex similarity scale
    X0 = Xs[0]
    strains = []
    lams = []
    for i in range(n):
        # vertex subset = last 6 support keys
        lam = KC.similarity_metrics(KC.REF_SUPPORT[36:], Xs[i][36:])["lambda"]
        lams.append(lam)
        e, _ = strain_vs_vertex_scale(X0, Xs[i], lam)
        strains.append(e)
    strains = np.array(strains)  # (n, npairs)
    return {
        "cents": cents, "dc_ds": dc_ds, "sigma": sig,
        "gstar": gstar, "gnorm": gnorm,
        "lams": np.array(lams),
        "strains": strains,
        "strain_rms": np.sqrt((strains ** 2).mean(axis=1)),
        "strain_max": np.abs(strains).max(axis=1),
    }


def module1_faces(qs, Xs, arcs):
    """Per-face centroid response: is dc_f/ds tangent to the face plane?

    The 6 landmarks of face f are coplanar (they are the vertices of the
    rigid HEX body).  The covariance-gradient law predicts an in-plane
    response only (Sigma_f has rank 2, null = face normal).  We measure
    the normal fraction |n_f . dc_f/ds| / |dc_f/ds|.
    """
    fidx = face_index_lists()
    n = len(qs)
    cents = np.zeros((n, 8, 3))
    for i in range(n):
        for fi, idx in enumerate(fidx):
            cents[i, fi] = Xs[i][idx].mean(axis=0)
    dc = np.gradient(cents, arcs, axis=0, edge_order=2)  # (n,8,3)
    # face normals from HEX poses
    normals = np.zeros((n, 8, 3))
    for i in range(n):
        poses = KC.unpack(qs[i])
        for fi in range(8):
            R, _ = poses[KC.HEX[fi]]
            normals[i, fi] = R @ KC.FACE_DATA[fi]["n"]
    speed = np.linalg.norm(dc, axis=2)  # (n,8)
    normal_comp = np.abs(np.einsum("nij,nij->ni", dc, normals))
    frac = np.where(speed > 1e-12, normal_comp / np.maximum(speed, 1e-30),
                    0.0)
    return {"frac_normal": frac, "speed": speed}


# ---------------------------------------------------------------- M2 ----
def module2(strain_series, arcs, max_lag=None):
    """Green-Kubo proxy on the non-conformal strain observable.

    Pi(s) = eps_ij(s) = d_ij(s)/(lambda_V d_ij(0)) - 1, the per-pair
    strain relative to the vertex-skeleton similarity (861-dim).
    C(d) = <Pi(s) . Pi(s+d)> arc-uniform; eta_GK proxy = int C dd.
    ARC-TIME units (strain^2 * arc), not physical viscosity: the branch
    parameter is pseudo-arclength, and no fluctuation-dissipation
    measure has been identified.
    """
    n = len(strain_series)
    if max_lag is None:
        max_lag = n - 1
    # flatten strain field to vector per step
    V = strain_series.reshape(n, -1)
    V = V - V.mean(axis=0)
    C = []
    lags = []
    for lag in range(0, min(max_lag, n - 1) + 1):
        a = V[:-lag or None]
        b = V[lag:]
        m = min(len(a), len(b))
        a, b = a[:m], b[:m]
        c = float(np.mean(np.sum(a * b, axis=1)))
        C.append(c)
        lags.append(float(arcs[min(lag, len(arcs) - 1)]
                          - arcs[0]) if lag < len(arcs) else np.nan)
    # convert lag index -> arc lag
    arc_lags = np.array([arcs[l] - arcs[0] for l in range(len(C))])
    eta = float(np.trapezoid(np.array(C), arc_lags))
    return {"lags": arc_lags, "C": np.array(C), "eta_gk_proxy": eta}


# ---------------------------------------------------------------- M3 ----
def module3(qs, arcs, observables):
    """Liouville/transport analysis.

    L = d/ds: the branch is a 1-D integral curve; (e^{sL} f) = f(s).
    Conserved quantities: report drift of each observable's first
    integral candidate (dihedrals are exactly constant -> L delta = 0).
    """
    out = {}
    for name, series in observables.items():
        series = np.asarray(series, float)
        if series.ndim == 1:
            d = np.gradient(series, arcs)
            out[name] = {"mean": float(series.mean()),
                         "std": float(series.std()),
                         "max_abs_d_ds": float(np.abs(d).max())}
        else:
            d = np.gradient(series, arcs, axis=0)
            out[name] = {"mean": float(series.mean()),
                         "std": float(series.std()),
                         "max_abs_d_ds": float(np.abs(d).max())}
    return out


# ------------------------------------------------------------- T171 ----
def softmax_weights(a, phi, tau):
    """p_i(tau) = a_i e^{tau phi_i} / Z(tau)."""
    w = np.asarray(a, float) * np.exp(tau * np.asarray(phi, float)
                                      - tau * np.max(phi))
    return w / w.sum()


def barycentric_law_check(X, a, phi, tau, h=1e-7):
    """Verify dc/dtau = Cov_p(v,phi) = Sigma_p g (affine case) by
    central differences on the softmax centroid.  Returns max abs err
    for the general-potential and affine-potential formulations."""
    X = np.asarray(X, float)

    def centroid(tt):
        p = softmax_weights(a, phi, tt)
        return p @ X

    dc = (centroid(tau + h) - centroid(tau - h)) / (2 * h)
    p = softmax_weights(a, phi, tau)
    c = p @ X
    D = X - c
    # general potential
    cov_vphi = np.einsum("i,ij->j", p * (phi - p @ phi), D)
    err_gen = float(np.linalg.norm(dc - cov_vphi))
    # affine potential phi_i = g.v_i (+ const): dc/dtau = Sigma g
    g = np.linalg.lstsq(np.column_stack([X, np.ones(len(X))]), phi,
                        rcond=None)[0][:3]
    Sigma = (D * p[:, None]).T @ D
    err_aff = float(np.linalg.norm(dc - Sigma @ g))
    return {"dc": dc, "err_general": err_gen, "err_affine": err_aff,
            "Sigma": Sigma, "p": p, "c": c}


def log_partition_check(X, a, theta):
    """Psi(theta) = log sum a_i e^{theta.v_i}: verify grad Psi = c and
    Hess Psi = Sigma (covariance), i.e. convexity of log-partition."""
    X = np.asarray(X, float)
    z = np.asarray(theta, float) @ X.T + np.log(np.asarray(a, float))
    z = z - z.max()
    w = np.exp(z)
    Z = w.sum()
    p = w / Z
    c = p @ X
    D = X - c
    Sigma = (D * p[:, None]).T @ D
    # numeric gradient of logZ
    h = 1e-6
    def logZ(th):
        zz = th @ X.T + np.log(np.asarray(a, float))
        return float(zz.max() + np.log(np.exp(zz - zz.max()).sum()))
    grad = np.array([(logZ(np.asarray(theta) + np.eye(3)[k] * h)
                      - logZ(np.asarray(theta) - np.eye(3)[k] * h))
                     / (2 * h) for k in range(3)])
    hess_err = float(np.linalg.norm(Sigma
                                    - _numeric_hessian_logZ(X, a, theta)))
    return {"grad_err": float(np.linalg.norm(grad - c)),
            "hess_err": hess_err,
            "eig_min": float(np.linalg.eigvalsh(Sigma).min())}


def _numeric_hessian_logZ(X, a, theta, h=1e-4):
    def logZ(th):
        zz = th @ X.T + np.log(np.asarray(a, float))
        return float(zz.max() + np.log(np.exp(zz - zz.max()).sum()))
    H = np.empty((3, 3))
    for i in range(3):
        for j in range(3):
            ei = np.eye(3)[i] * h
            ej = np.eye(3)[j] * h
            H[i, j] = (logZ(np.asarray(theta) + ei + ej)
                       - logZ(np.asarray(theta) + ei - ej)
                       - logZ(np.asarray(theta) - ei + ej)
                       + logZ(np.asarray(theta) - ei - ej)) / (4 * h * h)
    return H


def face_covariance_spectra(Xs):
    """Per-face covariance spectra Spec(Sigma_f) along the branch.

    Each face has 6 coplanar landmarks -> Sigma_f rank <= 2; the null
    direction is the face normal.  Tracks eigenvalues and the alignment
    of the smallest-eigenvalue eigenvector with the HEX normal (computed
    separately from poses in run()).
    """
    fidx = face_index_lists()
    n = len(Xs)
    evals = np.zeros((n, 8, 3))
    for i in range(n):
        for fi, idx in enumerate(fidx):
            _, Sig = landmark_covariance(Xs[i][idx])
            evals[i, fi] = np.linalg.eigvalsh(Sig)[::-1]
    return evals


def module4(arcs, dih_series):
    """Holonomy/curvature invariants along the branch.

    The per-vertex development angles depend only on the incident
    dihedral angles; all 12 dihedrals are constant -> the frame-field
    holonomy (120 deg/vertex, 720 deg total, axis = development-plane
    normal) is an exact invariant of the branch.  The Q6 plaquette map
    (240 squares of Q6=Q3xQ3) has NO established correspondence with
    Jitterbug cells: reported as OPEN.
    """
    arr = np.asarray(dih_series)
    return {
        "dih_min": float(arr.min()), "dih_max": float(arr.max()),
        "dih_drift": float(arr.max() - arr.min()),
        "q6_correspondence": "OPEN",
    }


# ------------------------------------------------------------------ ----
def run(branch_npz=BRANCH_NPZ):
    d = np.load(branch_npz)
    qs = d["qs"]
    arcs = d["arc"]
    dih_lo = d["dih_lo"]
    dih_hi = d["dih_hi"]

    Xs = support_series(qs)
    m1 = module1(Xs, arcs)
    m1f = module1_faces(qs, Xs, arcs)

    # non-conformal strain field for GK
    m2 = module2(m1["strains"], arcs)

    # observables for L-analysis: centroid speed, strain rms, lambda_V,
    # dihedral (should have L delta = 0)
    obs = {
        "lambda_V": m1["lams"],
        "strain_rms": m1["strain_rms"],
        "strain_max": m1["strain_max"],
        "centroid_speed": np.linalg.norm(m1["dc_ds"], axis=1),
        "gnorm": m1["gnorm"],
        "dih_mean": (dih_lo + dih_hi) / 2.0,
        "face_normal_frac_max": m1f["frac_normal"].max(axis=1),
    }
    m3 = module3(qs, arcs, obs)
    m4 = module4(arcs, np.stack([dih_lo, dih_hi], axis=1))

    # ---- T171: covariance-mediated barycentric response law ----
    rng = np.random.default_rng(7)
    a_uni = np.ones(len(KC.REF_SUPPORT))
    # (a) general potential phi_i = |v_i|^2 + noise (non-affine)
    phi_gen = np.linalg.norm(KC.REF_SUPPORT, axis=1) ** 2 \
        + rng.normal(0, 1.0, len(KC.REF_SUPPORT))
    t171_gen = barycentric_law_check(KC.REF_SUPPORT, a_uni, phi_gen, 0.3)
    # (b) affine potential phi_i = g.v_i
    g_aff = rng.normal(0, 1.0, 3)
    phi_aff = KC.REF_SUPPORT @ g_aff
    t171_aff = barycentric_law_check(KC.REF_SUPPORT, a_uni, phi_aff, 0.3)
    # (c) log-partition convexity at random theta
    lp = log_partition_check(KC.REF_SUPPORT, a_uni,
                             rng.normal(0, 0.01, 3))
    # (d) per-face covariance spectra + normal alignment along branch
    evals = face_covariance_spectra(Xs)
    fidx = face_index_lists()
    align_min = np.zeros((len(qs), 8))
    for i in range(len(qs)):
        poses = KC.unpack(qs[i])
        for fi, idx in enumerate(fidx):
            _, Sig = landmark_covariance(Xs[i][idx])
            w, V = np.linalg.eigh(Sig)
            n_f = poses[KC.HEX[fi]][0] @ KC.FACE_DATA[fi]["n"]
            align_min[i, fi] = abs(float(V[:, 0] @ n_f))
    # (e) operator-norm bound ||Sigma||_op <= D^2/4
    Dmax = float(np.linalg.norm(
        KC.REF_SUPPORT[:, None] - KC.REF_SUPPORT[None], axis=-1).max())
    sop = np.array([np.linalg.eigvalsh(s)[-1] for s in m1["sigma"]])
    bound_ok = bool(np.all(sop <= Dmax ** 2 / 4 + 1e-9))

    # ---- report ----
    print("== M1 gradient-centroid / metric response ==")
    print(f"  lambda_V: {m1['lams'][0]:.8f} -> {m1['lams'][-1]:.8f}")
    print(f"  |g*| (effective gradient): min {m1['gnorm'].min():.4e} "
          f"max {m1['gnorm'].max():.4e}")
    print(f"  strain vs lambda_V: rms {m1['strain_rms'][-1]:.3e} "
          f"max {m1['strain_max'][-1]:.3e} at arc {arcs[-1]:.3f}")
    print(f"  face-centroid normal fraction: "
          f"mean {m1f['frac_normal'].mean():.4f} "
          f"max {m1f['frac_normal'].max():.4f}")
    print("== M2 Green-Kubo proxy (ARC-TIME, not Pa*s) ==")
    print(f"  eta_gk_proxy = {m2['eta_gk_proxy']:.6e} "
          f"(units mm^4 * arc)")
    print(f"  C(0) = {m2['C'][0]:.6e}, C(end) = {m2['C'][-1]:.6e}")
    print("== M3 Liouville L = d/ds ==")
    for k, v in m3.items():
        print(f"  {k}: std {v['std']:.4e} max|d/ds| {v['max_abs_d_ds']:.4e}")
    print("== M4 Q6/hypercube ==")
    print(f"  dihedral drift along branch: {m4['dih_drift']:.3e} deg")
    print(f"  Q6 plaquette correspondence: {m4['q6_correspondence']}")
    print("== T171 covariance-mediated barycentric response ==")
    print(f"  dc/dtau = Cov(v,phi):  err_general {t171_gen['err_general']:.2e}"
          f"  err_affine(Sigma g) {t171_aff['err_affine']:.2e}")
    print(f"  log-partition: grad_err {lp['grad_err']:.2e} "
          f"hess_err {lp['hess_err']:.2e} eig_min {lp['eig_min']:.3e}")
    an = evals[:, :, 0] / np.maximum(evals[:, :, 1], 1e-30)
    print(f"  face spectra in-plane anisotropy lambda1/lambda2: "
          f"{an.min():.3f}..{an.max():.3f}")
    print(f"  min-eigvec/normal alignment: "
          f"mean {align_min.mean():.4f} min {align_min.min():.4f}")
    print(f"  ||Sigma||_op <= D^2/4 bound: {bound_ok} "
          f"(D={Dmax:.3f}, max op {sop.max():.1f} vs {Dmax**2/4:.1f})")

    np.savez("/tmp/jitterbug_response_laws.npz",
             arc=arcs, lams=m1["lams"], gnorm=m1["gnorm"],
             strain_rms=m1["strain_rms"], strain_max=m1["strain_max"],
             face_normal_frac=m1f["frac_normal"],
             gk_lags=m2["lags"], gk_C=m2["C"],
             eta_gk=m2["eta_gk_proxy"],
             face_evals=evals, face_align_min=align_min,
             t171_err_gen=t171_gen["err_general"],
             t171_err_aff=t171_aff["err_affine"],
             lp_grad_err=lp["grad_err"], lp_hess_err=lp["hess_err"],
             lp_eig_min=lp["eig_min"], sop_max=float(sop.max()),
             Dmax=Dmax)


if __name__ == "__main__":
    run()
