#!/usr/bin/env python3
"""Audit A: lift-independence of midpoint gauge interpolation.
Audit B: barycentric local system - fiber transports as
independent variables, composition consistency vs face
holonomy W_f.

A: chi_v -> chi_v + 2 pi n_v independently.  For fractional
alpha the rule chi_m=(1-a)chi_t+a chi_h gives
g_m -> exp(2 pi i alpha n) g_m != g_m  => expected FAIL,
meaning a lift/section datum is REQUIRED (not a bug).

B: fibers at vertices v, edge midpoints m_e, face centers c_f.
Variables: a_{e,v} = transport v -> m_e (v endpoint of e),
           b_{f,e} = transport m_e -> c_f (e subset f).
Link reproduction: for edge e=(t->h, phase theta):
    U_th = b? no - vertex->vertex via midpoint:
    U_th = T_{m_e,h} T_{t,m_e} where T_{v,m_e}=a_{e,v}
    and T_{m_e,v}=a_{e,v}^{-1} (unitary).
    => a_{e,t}^{-1}? define a_{e,v}: E_v -> E_{m_e};
    transport v->m is a_{e,v}; m->v is conj.
    U_th = conj(a_{e,h}) * a_{e,t}? orientation:
    path t->m->h: a_{e,t} then conj(a_{e,h})?? transport
    m->h = (h->m)^{-1} = conj(a_{e,h}).  So
    U_th = conj(a_{e,h}) * a_{e,t}.
Gauge: each fiber has independent g => telescoping structural.
Composition test: for face f, vertex v in f with incident
edges e1,e2 in f: two paths v->m_ei->c_f give transports
P_i = b_{f,e_i} a_{e_i,v}.  Flatness would require P_1=P_2;
curved case: P_1 P_2^{-1} = face holonomy W_f (up to convention).
Measure residual |P_1 - P_2| vs |W_f - 1| correlation.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_hodge_dirac import Setup
from scripts.audit_q6_dirac_index import rand_config
from scripts.audit_q6_cmr_barycentric import face_cycle_data

PI = np.pi


def audit_A():
    rng = np.random.default_rng(11)
    res = {}
    for alpha in (0.25, 0.5, 0.75):
        worst = 0.0
        for _ in range(4000):
            theta = rng.uniform(-PI, PI)
            ct = rng.uniform(-PI, PI)
            ch = rng.uniform(-PI, PI)
            # random independent lifts
            nt = rng.integers(-2, 3)
            nh = rng.integers(-2, 3)
            ct += 2 * PI * nt
            ch += 2 * PI * nh
            cm = (1 - alpha) * ct + alpha * ch
            th_p = theta + (ct % (2 * PI)) - (ch % (2 * PI))
            # use principal reps for transformed link
            th_p = (theta + ct - ch + PI) % (2 * PI) - PI
            g_t, g_h, g_m = np.exp(1j * np.array([ct, ch, cm]))
            U_tm = np.exp(1j * alpha * theta)
            U_tm_g = g_t * U_tm * np.conj(g_m)
            E = np.exp(1j * alpha * th_p)
            worst = max(worst, abs(U_tm_g - E))
        res[f"alpha={alpha}"] = {"max_residual": float(worst)}
    return res


def audit_B():
    S = Setup()
    rng = np.random.default_rng(3)
    ph = rand_config(rng, S)
    mask = S.edge_mask()
    ph = ph * mask

    # fiber variables (random phases) - any choice reproduces
    # links by construction via solving a_{e,h}:
    #   U_th = conj(a_h) a_t  => pick a_t random, set
    #   a_h = conj(U_th) * a_t ... check: conj(a_h)a_t =
    #   conj(conj(U) a_t) a_t? conj(a_h)= U_th * conj(a_t)
    #   => conj(a_h) a_t = U_th |a_t|^2 = U_th.  OK.
    ne = S.ne
    a_t = np.exp(1j * rng.uniform(-PI, PI, ne))
    # need tail/head per edge: einfo gives (ax, tl, hd)
    a_h = np.zeros(ne, dtype=complex)
    for ei, (ax, tl, hd) in enumerate(S.einfo):
        U = np.exp(1j * ph[ax, tl])
        # U = conj(a_h) a_t => a_h = conj(U) * a_t  (|a_t|=1)
        a_h[ei] = np.conj(U) * a_t[ei]
    # transport t->m = a_t ; m->h = conj(a_h) ; check product
    # conj(a_h)*a_t = U  =>  a_t * conj(a_h)?? order: path
    # t --a_t--> m --conj(a_h)--> h : total = conj(a_h)*a_t? For
    # U(1) abelian order irrelevant: a_t * conj(a_h) =
    # a_t * U * conj(a_t) = U.  Wait conj(a_h)=U*conj(a_t):
    # a_t * U conj(a_t) = U.  good.

    # face centers: b_{f,e} random
    nf = S.nf
    b = np.exp(1j * rng.uniform(-PI, PI, (nf, 4)))  # per face-slot

    # incidence lists: for each face, its 4 edges (canonical cyc)
    # and for each face-vertex incidence the two edges.
    # Simpler composition test: for each face f and each of its
    # 4 edges e_j with endpoints V_j,V_{j+1}: vertex V_j has
    # incident edges e_{j-1}, e_j in f.  Path1: V_j ->m_{e_{j-1}}
    # ->c_f ; Path2: V_j ->m_{e_j} ->c_f.
    # P1 = b[f,j-1]*a_{e_{j-1},V_j} ; P2 = b[f,j]*a_{e_j,V_j}
    # (a_{e,v}: transport v->m_e).  For vertex V_j:
    #   via e_{j-1}: V_j is HEAD of e_{j-1} => a = conj? a_{e,v}
    #   defined for endpoint v: transport v->m.  For head vertex,
    #   transport h->m = conj(a_h)?? we defined a_{e,t}:t->m and
    #   a_{e,h}:h->m separately?  Redefine: a_v = transport v->m_e
    #   for EACH endpoint: a_t (t->m), and h->m = conj(a_h)??
    #   Since m->h = conj(a_h), h->m = a_h.  So transport v->m:
    #   t->m = a_t ; h->m = a_h.  Both stored.
    # P via e: b_{f,e} * a_{e,V_j}.
    # Consistency defect Delta = P1 * conj(P2) should equal
    # holonomy around the corner = related to W_f.
    defects = []
    hols = []
    for fi, face in enumerate(S.c.faces):
        V, cyc = face_cycle_data(S, face)
        # map vertex -> slot in V, and edge index per slot
        for j in range(4):
            vtx = V[j]
            # edges at vtx within f: e_{j-1} (head side) and e_j
            # e_j connects V_j->V_{j+1}; e_{j-1}: V_{j-1}->V_j
            for (jj, side) in ((j - 1, "head"), (j, "tail")):
                pass
            # P via e_j (vtx=tail): b[f,j]*a_t[e_j]
            # P via e_{j-1} (vtx=head): b[f,j-1]*a_h[e_{j-1}]
            ax1, tl1, td1 = cyc[(j - 1) % 4]
            ax2, tl2, td2 = cyc[j]
            ei1 = S.eidx[(ax1, tl1)]
            ei2 = S.eidx[(ax2, tl2)]
            # a_{e,vtx}: transport vtx->m_e
            # e1: vtx is head => a_h[ei1]
            # e2: vtx is tail => a_t[ei2]
            P1 = b[fi, (j - 1) % 4] * a_h[ei1]
            P2 = b[fi, j] * a_t[ei2]
            defects.append(P1 * np.conj(P2))
        # face holonomy W_f = prod exp(i u_j)
        u = [td * ph[ax, tl] for ax, tl, td in cyc]
        hols.append(np.exp(1j * sum(u)))
    defects = np.array(defects)
    hols = np.array(hols)
    # defect per (f,j) corner vs W_f: check if defect^? = W_f
    # each face gives 4 corner defects; W_f once.
    out = {
        "link_reproduction_max": float(max(
            abs(np.conj(a_h[ei]) * a_t[ei]
                - np.exp(1j * ph[ax, tl]))
            for ei, (ax, tl, hd) in enumerate(S.einfo))),
        "corner_defect_mean_abs": float(np.mean(np.abs(defects - 1))),
        "corner_defect_arg_std": float(np.std(np.angle(defects))),
        "W_f_mean_abs_minus1": float(np.mean(np.abs(hols - 1))),
    }
    # correlation: is angle(defect) ~ angle(W_f)/2 or /4?
    ang_d = np.angle(defects)
    # repeat each hol per 4 corners
    hol_rep = np.repeat(hols, 4)
    ang_h = np.angle(hol_rep)
    for k in (1, 2, 4):
        d = np.angle(np.exp(1j * (ang_d - ang_h / k) + 0j))
        out[f"resid_angle_minus_Wover{k}"] = float(
            np.sqrt(np.mean(d ** 2)))

    # Per-face solvability: corner j defect D_j = P1_j conj(P2_j)
    # = b_{j-1} a_h[e_{j-1}] conj(b_j a_t[e_j])  (angles).
    # Choose beta_j=arg b_{f,e_j}:  arg D_j = beta_{j-1}-beta_j + c_j.
    # Flat-consistent local system wants the four corner defects to
    # compose to W_f; the linear system beta_{j-1}-beta_j = d_j - c_j
    # is solvable iff sum_j (-1)^? ... around the 4-cycle the
    # telescoping sum of (beta_{j-1}-beta_j) = 0, so consistency
    # requires sum_j (d_j - c_j) = 0 mod 2pi where d_j = arg D_j
    # target.  We test target d_j = arg(W_f)/4 (equal split) and
    # d_j = arg(W_f) (all on one corner) -- measure residual.
    solv = {"equal_split_resid": [], "concentrated_resid": []}
    for fi, face in enumerate(S.c.faces):
        V, cyc = face_cycle_data(S, face)
        u = [td * ph[ax, tl] for ax, tl, td in cyc]
        argW = float(np.sum(u))  # = arg W_f (may exceed pi)
        cs = []
        for j in range(4):
            ax1, tl1, td1 = cyc[(j - 1) % 4]
            ax2, tl2, td2 = cyc[j]
            ei1 = S.eidx[(ax1, tl1)]
            ei2 = S.eidx[(ax2, tl2)]
            # c_j = arg(a_h[ei1]) - arg(a_t[ei2])   [beta terms out]
            cs.append(float(np.angle(a_h[ei1] * np.conj(a_t[ei2]))))
        cs = np.array(cs)
        # defect angles with beta=0 reference:
        # D_j(beta) = exp(i(beta_{j-1}-beta_j + cs_j))
        # want product_j D_j = W_f  => sum_j (beta diff + cs_j)
        # telescopes: sum cs_j must equal argW mod 2pi -- CHECK.
        sumcs = float(np.sum(cs))
        wrap = (sumcs - argW + PI) % (2 * PI) - PI
        solv["telescoping_residual"] = solv.get(
            "telescoping_residual", []) + [abs(wrap)]
        # if telescoping holds, beta solve exists for ANY split of
        # argW into d_j with sum d_j = argW.  Report max |wrap|.
    out["per_face_telescoping_max"] = float(
        max(solv["telescoping_residual"]))
    out["per_face_telescoping_mean"] = float(
        np.mean(solv["telescoping_residual"]))
    return out


def main():
    out = {"AuditA_lift_independence": audit_A(),
           "AuditB_barycentric_local_system": audit_B()}
    Path("audits/Q6_LOCAL_SYSTEM_AUDIT.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
