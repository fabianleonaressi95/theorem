"""Component-level numerical audit of the mixed-frame Cartan torsion.

Issue #400 conventions (see also issue #399 for the Ehresmann law):

    E^a   = e^a_mu dx^mu                     (base coframe, a = 1..nb)
    theta^m = dy^m - A_a^m e^a              (Ehresmann horizontal form)
    E^i   = phi^i_m theta^m                 (internal coframe, i,m = 1..nf)
    H_a   = e_a^mu partial_mu + A_a^n partial_n   (horizontal lift)
    w_n   = partial_{y^n}                   (vertical coordinate field)
    v_j   = (phi^{-1})^n_j w_n               (internal frame)

The audit verifies, on random smooth fields over R^(nb+nf), the
exterior-calculus identities used in
research/Q6_CARTAN_T_BPERP_DERIVATION.md:

  C1  d theta^m = -1/2 F_ab^m e^a ^ e^b + (partial_n A_a^m) e^a ^ theta^n
      (+ a fibre-anholonomy correction when e depends on y; quantified).
  C2  F_ab^m = e_a(A_b^m) - e_b(A_a^m)
      + A_a^n partial_n A_b^m - A_b^n partial_n A_a^m - C^c_ab A_c^m
      equals -d theta^m(H_a, H_b) and gives
      [H_a,H_b] = C^c_ab H_c + F_ab^m w_m.
  C3  d E^i = H_a(phi^i_m) e^a ^ theta^m
      + (partial_n phi^i_m) theta^n ^ theta^m
      - 1/2 phi^i_m F_ab^m e^a ^ e^b
      + phi^i_m (partial_n A_a^m) e^a ^ theta^n   (+ same correction as C1).
  C4  The internal torsion T^i(v_j, v_k) = dE^i(v_j, v_k) depends only on
      phi, not on e or A.

All derivatives are central finite differences; these are numerical
consistency audits of the formulas, not symbolic proofs.
"""
from __future__ import annotations

import numpy as np

H = 1e-6


def _trig_field(rng, shape, xdim, n_modes=3, amp=0.15, base=None,
                y_indices=()):
    """Smooth random field: base + sum_k a_k sin(k.X + p_k).

    Frequencies are supported on the coordinate indices listed in
    y_indices plus a few base directions; pass y_indices=range(nb,xdim)
    for full fibre dependence.
    """
    base_arr = np.zeros(shape) if base is None else np.asarray(base, float)
    modes = []
    support = list(range(xdim)) if y_indices is None else list(y_indices)
    for _ in range(n_modes):
        k = np.zeros(xdim)
        idx = rng.choice(support, size=min(len(support),
                                           rng.integers(1, 3)),
                         replace=False)
        k[idx] = rng.normal(size=len(idx))
        modes.append((k, rng.uniform(0, 2 * np.pi),
                      amp * rng.uniform(0.4, 1.0)))

    def f(x):
        out = base_arr.copy()
        for k, p, a in modes:
            out = out + a * np.sin(k @ x + p)
        return out

    return f


def make_fields(nb, nf, seed=0, e_ydep=True):
    """Return dict of smooth random field functions on R^(nb+nf)."""
    rng = np.random.default_rng(seed)
    xdim = nb + nf
    yidx = tuple(range(nb, xdim))
    xidx = tuple(range(nb))
    # e may depend on base always; on fibre only if e_ydep
    e_support = xidx + (yidx if e_ydep else ())
    e = _trig_field(rng, (nb, nb), xdim, base=np.eye(nb),
                    y_indices=e_support)
    A = _trig_field(rng, (nb, nf), xdim, amp=0.35, y_indices=None)
    phi = _trig_field(rng, (nf, nf), xdim, base=np.eye(nf), y_indices=None)
    return {"e": e, "A": A, "phi": phi, "nb": nb, "nf": nf, "xdim": xdim}


def _partials(fun, x, xdim, h=H):
    """Central-difference Jacobian of vector-valued fun at x."""
    f0 = np.asarray(fun(x), float)
    out = np.empty(f0.shape + (xdim,))
    for j in range(xdim):
        xp = x.copy(); xp[j] += h
        xm = x.copy(); xm[j] -= h
        out[..., j] = (np.asarray(fun(xp), float)
                       - np.asarray(fun(xm), float)) / (2 * h)
    return out


def _vec_field(fields, z, which):
    """Adapted frame vector field: which = ('h',a), ('w',n), ('v',j)."""
    nb, nf = fields["nb"], fields["nf"]
    e = fields["e"](z)
    A = fields["A"](z)
    phi = fields["phi"](z)
    einv = np.linalg.inv(e)
    v = np.zeros(nb + nf)
    kind, idx = which
    if kind == "h":
        v[:nb] = einv[:, idx]
        v[nb:] = A[idx, :]
    elif kind == "w":
        v[nb + idx] = 1.0
    elif kind == "v":
        v[nb:] = np.linalg.inv(phi)[:, idx]
    return v


def _commutator(fields, x, U, V):
    xd = fields["xdim"]
    Uf = lambda z: _vec_field(fields, z, U)
    Vf = lambda z: _vec_field(fields, z, V)
    dV = _partials(Vf, x, xd)
    dU = _partials(Uf, x, xd)
    Uv = Uf(x)
    Vv = Vf(x)
    return np.einsum("j,Mj->M", Uv, dV) - np.einsum("j,Mj->M", Vv, dU)


class Frame:
    """Fields, partials and adapted-frame data evaluated at one point."""

    def __init__(self, fields, x):
        self.f = fields
        self.x = np.asarray(x, float)
        nb, nf, xd = fields["nb"], fields["nf"], fields["xdim"]
        self.nb, self.nf, self.xd = nb, nf, xd
        e = fields["e"](self.x)
        A = fields["A"](self.x)
        phi = fields["phi"](self.x)
        self.e, self.A, self.phi = e, A, phi
        self.einv = np.linalg.inv(e)     # einv[mu][a] = e_a^mu
        self.phiinv = np.linalg.inv(phi)
        self.de = _partials(fields["e"], self.x, xd)     # [a,mu,M]
        self.dA = _partials(fields["A"], self.x, xd)     # [a,m,M]
        self.dphi = _partials(fields["phi"], self.x, xd)  # [i,m,M]
        self.dinv_e = _partials(
            lambda z: np.linalg.inv(fields["e"](z)), self.x, xd)  # [mu,a,M]
        # coord components of adapted 1-forms
        self.eco = np.zeros((nb, xd))
        self.eco[:, :nb] = e.T                    # eco[a][mu]=e[a][mu]
        self.theta = np.zeros((nf, xd))
        self.theta[:, nb:] = np.eye(nf)
        for m in range(nf):
            for a in range(nb):
                self.theta[m, :nb] -= A[a, m] * e[a, :]
        self.Ei = np.einsum("im,mM->iM", phi, self.theta)  # [i,M]
        # exterior derivatives dF[M,N] = d_M F_N - d_N F_M (numeric)
        self.dtheta = self._d_forms(lambda z: _theta_forms(fields, z))
        self.dEi = self._d_forms(lambda z: _Ei_forms(fields, z))
        self.dEa = self._d_forms(lambda z: _eco_forms(fields, z))

    def _d_forms(self, formfun):
        """formfun(z) -> [k,M]; return d[k,M,N]."""
        forms0 = np.asarray(formfun(self.x), float)
        kmax, xd = forms0.shape
        part = np.zeros((kmax, xd, xd))   # [k, component M, deriv j]
        for k in range(kmax):
            for M in range(xd):
                g = lambda z, k=k, M=M: formfun(z)[k, M]
                part[k, M] = _partials(g, self.x, xd).reshape(-1)
        d = np.zeros((kmax, xd, xd))
        for k in range(kmax):
            for M in range(xd):
                for N in range(xd):
                    d[k, M, N] = part[k, N, M] - part[k, M, N]
        return d

    # ---- frame vectors at the point ----
    def h_vec(self, a):
        v = np.zeros(self.xd)
        v[: self.nb] = self.einv[:, a]
        v[self.nb:] = self.A[a, :]
        return v

    def w_vec(self, n):
        v = np.zeros(self.xd)
        v[self.nb + n] = 1.0
        return v

    def v_vec(self, j):
        v = np.zeros(self.xd)
        v[self.nb:] = self.phiinv[:, j]
        return v

    def eval2(self, omega, u, v):
        return float(np.einsum("MN,M,N->", omega, u, v))


def _eco_forms(fields, z):
    nb, nf = fields["nb"], fields["nf"]
    e = fields["e"](z)
    out = np.zeros((nb, nb + nf))
    out[:, :nb] = e.T
    return out


def _theta_forms(fields, z):
    nb, nf = fields["nb"], fields["nf"]
    e = fields["e"](z)
    A = fields["A"](z)
    out = np.zeros((nf, nb + nf))
    out[:, nb:] = np.eye(nf)
    for m in range(nf):
        for a in range(nb):
            out[m, :nb] -= A[a, m] * e[a, :]
    return out


def _Ei_forms(fields, z):
    return np.einsum("im,mM->iM", fields["phi"](z), _theta_forms(fields, z))


def _wedge(u, v):
    return np.outer(u, v) - np.outer(v, u)


def _F_numeric(fr):
    """F_num[a,b,m] = -d theta^m(H_a,H_b)."""
    F = np.zeros((fr.nb, fr.nb, fr.nf))
    hs = [fr.h_vec(a) for a in range(fr.nb)]
    for a in range(fr.nb):
        for b in range(fr.nb):
            for m in range(fr.nf):
                F[a, b, m] = -fr.eval2(fr.dtheta[m], hs[a], hs[b])
    return F


def _C_anholonomy(fr):
    """C[c,a,b] = sum_nu e[c,nu] [H_a,H_b]^nu."""
    nb = fr.nb
    C = np.zeros((nb, nb, nb))
    for a in range(nb):
        for b in range(nb):
            comm = _commutator(fr.f, fr.x, ("h", a), ("h", b))
            for c in range(nb):
                C[c, a, b] = sum(fr.e[c, nu] * comm[nu] for nu in range(nb))
    return C


def _F_analytic(fr, C):
    """Closed form F_ab^m (issue #399 convention)."""
    nb, nf, xd = fr.nb, fr.nf, fr.xd
    F = np.zeros((nb, nb, nf))
    for a in range(nb):
        for b in range(nb):
            for m in range(nf):
                D = sum(fr.einv[mu, a] * fr.dA[b, m, mu]
                        - fr.einv[mu, b] * fr.dA[a, m, mu]
                        for mu in range(nb))
                V = sum(fr.A[a, n] * fr.dA[b, m, nb + n]
                        - fr.A[b, n] * fr.dA[a, m, nb + n]
                        for n in range(nf))
                Cterm = sum(C[c, a, b] * fr.A[c, m] for c in range(nb))
                F[a, b, m] = D + V - Cterm
    return F


def audit_point(fields, x):
    """All checks at one point; returns dict of scalar residuals."""
    fr = Frame(fields, x)
    nb, nf, xd = fr.nb, fr.nf, fr.xd
    res = {}
    hs = [fr.h_vec(a) for a in range(nb)]
    ws = [fr.w_vec(n) for n in range(nf)]
    vs = [fr.v_vec(j) for j in range(nf)]

    # ---- C2: commutator decomposition + F formula ----
    C = _C_anholonomy(fr)
    Fnum = _F_numeric(fr)
    Fana = _F_analytic(fr, C)
    res["F_formula_vs_numeric"] = float(np.max(np.abs(Fana - Fnum)))

    comm_res = 0.0
    for a in range(nb):
        for b in range(nb):
            comm = _commutator(fields, fr.x, ("h", a), ("h", b))
            recon = sum(C[c, a, b] * hs[c] for c in range(nb))
            recon = recon + sum(Fnum[a, b, m] * ws[m] for m in range(nf))
            comm_res = max(comm_res,
                           float(np.max(np.abs(comm - recon))))
    res["commutator_decomposition"] = comm_res

    # ---- [H_a, w_n] = P^c_{an} H_c + Q^m_{an} w_m ----
    # P^c_{an} = e_a^mu partial_n e^c_mu ;  Q^m_{an} = -delta_n A_a^m
    # with delta_n A_a^m = partial_n A_a^m + A_b^m e^b_lam partial_n e_a^lam.
    hw_res = 0.0
    q_res = 0.0
    for a in range(nb):
        for n in range(nf):
            comm = _commutator(fields, fr.x, ("h", a), ("w", n))
            P = np.array([sum(fr.einv[mu, a] * fr.de[c, mu, nb + n]
                              for mu in range(nb)) for c in range(nb)])
            # Q extracted from the y-components of the commutator
            Qext = np.array([comm[nb + m] - sum(
                P[c] * fr.A[c, m] for c in range(nb)) for m in range(nf)])
            recon = sum(P[c] * hs[c] for c in range(nb)) \
                + sum(Qext[m] * ws[m] for m in range(nf))
            hw_res = max(hw_res, float(np.max(np.abs(comm - recon))))
            for m in range(nf):
                delta_nA = fr.dA[a, m, nb + n] - sum(
                    fr.A[b, m] * fr.e[b, lam] * fr.dinv_e[lam, a, nb + n]
                    for b in range(nb) for lam in range(nb))
                q_res = max(q_res, abs(Qext[m] + delta_nA))
    res["commutator_hw_decomposition"] = hw_res
    res["commutator_hw_Q_vs_delta_nA"] = q_res

    # ---- wedge basis 2-forms (coord components) ----
    ea_th = np.zeros((nb, nf, xd, xd))
    th_th = np.zeros((nf, nf, xd, xd))
    ea_ea = np.zeros((nb, nb, xd, xd))
    for a in range(nb):
        for m in range(nf):
            ea_th[a, m] = _wedge(fr.eco[a], fr.theta[m])
        for b in range(nb):
            ea_ea[a, b] = _wedge(fr.eco[a], fr.eco[b])
    for n in range(nf):
        for m in range(nf):
            th_th[n, m] = _wedge(fr.theta[n], fr.theta[m])

    # ---- mixed-sector correction G[m,b,n] ----
    # G = d theta^m(H_b,w_n) - partial_n A_b^m ; predicted =
    # sum_a A[a,m] einv[mu,b] de[a,mu,nb+n]
    G = np.zeros((nf, nb, nf))
    Gpred = np.zeros_like(G)
    for m in range(nf):
        for b in range(nb):
            for n in range(nf):
                val = fr.eval2(fr.dtheta[m], hs[b], ws[n])
                val -= fr.dA[b, m, nb + n]
                G[m, b, n] = val
                Gpred[m, b, n] = sum(
                    fr.A[a, m] * fr.einv[mu, b] * fr.de[a, mu, nb + n]
                    for a in range(nb) for mu in range(nb))
    res["dtheta_mixed_G_vs_pred"] = float(np.max(np.abs(G - Gpred)))
    res["dtheta_mixed_G_norm"] = float(np.max(np.abs(G)))

    # ---- C1: d theta^m reconstruction ----
    r1 = 0.0
    for m in range(nf):
        rhs = np.zeros((xd, xd))
        for a in range(nb):
            for b in range(nb):
                rhs -= 0.5 * Fnum[a, b, m] * ea_ea[a, b]
            for n in range(nf):
                rhs += fr.dA[a, m, nb + n] * ea_th[a, n]
        for b in range(nb):
            for n in range(nf):
                rhs += G[m, b, n] * ea_th[b, n]
        r1 = max(r1, float(np.max(np.abs(fr.dtheta[m] - rhs))))
    res["dtheta_decomposition"] = r1

    # ---- C3: d E^i reconstruction ----
    r3 = 0.0
    for i in range(nf):
        rhs = np.zeros((xd, xd))
        for a in range(nb):
            for m in range(nf):
                H_a_phi = sum(fr.einv[mu, a] * fr.dphi[i, m, mu]
                              for mu in range(nb))
                H_a_phi += sum(fr.A[a, n] * fr.dphi[i, m, nb + n]
                               for n in range(nf))
                rhs += H_a_phi * ea_th[a, m]
        for n in range(nf):
            for m in range(nf):
                rhs += fr.dphi[i, m, nb + n] * th_th[n, m]
        for a in range(nb):
            for b in range(nb):
                for m in range(nf):
                    rhs -= 0.5 * fr.phi[i, m] * Fnum[a, b, m] * ea_ea[a, b]
            for n in range(nf):
                for m in range(nf):
                    rhs += (fr.phi[i, m] * fr.dA[a, m, nb + n]
                            * ea_th[a, n])
        for b in range(nb):
            for n in range(nf):
                for m in range(nf):
                    rhs += fr.phi[i, m] * G[m, b, n] * ea_th[b, n]
        r3 = max(r3, float(np.max(np.abs(fr.dEi[i] - rhs))))
    res["dEi_decomposition"] = r3

    # ---- C4: internal torsion components ----
    T_int = np.zeros((nf, nf, nf))
    for i in range(nf):
        for j in range(nf):
            for k in range(nf):
                T_int[i, j, k] = fr.eval2(fr.dEi[i], vs[j], vs[k])
    res["_T_int"] = T_int
    return res, fr


def internal_torsion(fields, x):
    fr = Frame(fields, x)
    nf = fr.nf
    vs = [fr.v_vec(j) for j in range(nf)]
    T = np.zeros((nf, nf, nf))
    for i in range(nf):
        for j in range(nf):
            for k in range(nf):
                T[i, j, k] = fr.eval2(fr.dEi[i], vs[j], vs[k])
    return T


def internal_torsion_gl_covariance(nb=2, nf=2, seed=0, det_target=1.7):
    """Check T^i transforms as an internal vector under constant GL(nf).

    For a constant matrix G, phi -> G @ phi gives E^i -> G^i_j E^j and the
    adapted frame v_j -> (G^{-1})^k_j v_k. Hence T^i(v_j,v_k) transforms as
    an internal (1,2)-tensor:
        T_new[i,j,k] = G[i,l] (G^{-1})[j,p] (G^{-1})[k,q] T_old[l,p,q].
    The internal volume form evaluated on the FIXED vertical frame w_n is
    det(phi), so vol_f -> det(G) vol_f; the contraction T^i ^ B_i with
    B_i an internal covector (B_i -> (G^{-1})^j_i B'_j) is then invariant.
    """
    fields = make_fields(nb, nf, seed=seed)
    rng = np.random.default_rng(seed + 55)
    x = rng.uniform(-1.0, 1.0, nb + nf)
    T_old = internal_torsion(fields, x)

    # constant GL(nf) matrix with prescribed determinant
    G = np.eye(nf)
    G[0, 0] = det_target
    G[1, 0] = 0.3 if nf > 1 else 0.0
    if nf > 1:
        G[0, 1] = -0.2
        G[1, 1] = 1.0 / det_target * (1.0 + 0.3 * 0.2)  # keep det ~ det_target
    # recompute det directly; exact value not required, just record it
    detG = float(np.linalg.det(G))

    fields_g = dict(fields)
    fields_g["phi"] = lambda z, G=G: G @ fields["phi"](z)
    T_new = internal_torsion(fields_g, x)

    T_pred = np.einsum("il,jp,kq,lpq->ijk", G, np.linalg.inv(G),
                       np.linalg.inv(G), T_old)
    vec_res = float(np.max(np.abs(T_new - T_pred)))

    # internal volume form on the FIXED vertical frame w_n:
    # vol_f(w_1..w_nf) = det(E^i(w_j)) = det(phi); scales by det(G).
    def int_volume_w(f):
        fr = Frame(f, x)
        ws = [fr.w_vec(n) for n in range(nf)]
        M = np.array([[float(np.dot(fr.Ei[i], w)) for w in ws]
                      for i in range(nf)])
        return float(np.linalg.det(M))
    vol_old = int_volume_w(fields)
    vol_new = int_volume_w(fields_g)
    vol_res = abs(vol_new / vol_old - detG) if abs(vol_old) > 1e-12 else float("nan")
    return {
        "gl_vector_residual": vec_res,
        "det_G": detG,
        "volume_ratio_minus_detG": vol_res,
        "volume_old": vol_old,
    }


def run_audit(nb=2, nf=2, n_points=2, seed=0, e_ydep=True):
    fields = make_fields(nb, nf, seed=seed, e_ydep=e_ydep)
    rng = np.random.default_rng(seed + 100)
    agg = {}
    for _ in range(n_points):
        x = rng.uniform(-1.0, 1.0, nb + nf)
        res, _ = audit_point(fields, x)
        for k, v in res.items():
            if k.startswith("_"):
                continue
            agg[k] = max(agg.get(k, 0.0), v)
    # C4: same phi, different e,A -> identical internal torsion.
    fields2 = make_fields(nb, nf, seed=seed + 7, e_ydep=e_ydep)
    fields2["phi"] = fields["phi"]
    x = rng.uniform(-1.0, 1.0, nb + nf)
    T1 = internal_torsion(fields, x)
    T2 = internal_torsion(fields2, x)
    agg["internal_torsion_eA_independence"] = float(np.max(np.abs(T1 - T2)))
    agg["internal_torsion_norm"] = float(np.max(np.abs(T1)))
    return {"nb": nb, "nf": nf, "e_ydep": e_ydep, "residuals": agg}


if __name__ == "__main__":
    import json
    out = {
        "nb2_nf2_eydep_False": run_audit(2, 2, e_ydep=False),
        "nb2_nf2_eydep_True": run_audit(2, 2, e_ydep=True),
        "nb3_nf2_eydep_True": run_audit(3, 2, e_ydep=True),
        "nb4_nf2_eydep_True": run_audit(4, 2, e_ydep=True, n_points=1),
    }
    print(json.dumps(out, indent=2))
