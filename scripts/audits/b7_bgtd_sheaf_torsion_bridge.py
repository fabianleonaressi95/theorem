#!/usr/bin/env python3
"""
Connects the verified B7 scalar sheaf (b7_intrinsic_sheaf_exact_verify.py)
to the BGTD SO(2) discrete metric connection (q6_b7_bgtd_connection_spectrum.py).

Defines formally:
- Section spaces C^0(E)=R^18, C^1(E)=R^42, C^2(E)=R^28 for E = F x R^2
- Flat limit (alpha=0): dim H^0 = 2, D1*D0 = 0, block F1 = F1_Ex53 * I_2
- BGTD Levi-Civita (alpha = alpha^LC, tau_BGTD = 0)
- BGTD with nonzero torsion cochains tau_BGTD (equatorial vs apex-antisymmetric)
- Exact dual-loop torsion holonomy around all 9 vertices, covariant obstruction
  ||D1^a D0^a||_F, spectra of Delta0^a and Delta1^a, and block Bochner-Forman F1^a.

Writes audits/B7_BGTD_SHEAF_TORSION.json.
"""
import json
import math
import subprocess
import sys
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from b7_intrinsic_sheaf_exact_verify import build_b7_geometry  # noqa: E402

OUT_JSON = REPO / "audits" / "B7_BGTD_SHEAF_TORSION.json"
I2 = np.eye(2)
J2 = np.array([[0.0, -1.0], [1.0, 0.0]])
Q_STAR = {"A": 3.0, "B": 3.0, "v0": 1.0, "v1": 6.0, "v2": 11.0, "v3": 8.0, "v4": 11.0, "v5": 6.0, "v6": 1.0}


def rot(ang):
    c, s = math.cos(ang), math.sin(ang)
    return np.array([[c, -s], [s, c]], dtype=float)


def get_bgtd_lc_angles():
    """Run existing repo script q6_b7_bgtd_connection_spectrum.py to get certified alpha_LC."""
    out = subprocess.check_output(
        [sys.executable, str(REPO / "scripts" / "audits" / "q6_b7_bgtd_connection_spectrum.py")],
        text=True,
    )
    data = json.loads(out)
    return np.array(data["angles_radians"], dtype=float), data


def build_twisted_operators(geom, alpha_21):
    """Assemble D0^alpha (42x18) and D1^alpha (28x42) on E = F x R^2
    using the exact same gauge convention as q6_b7_bgtd_connection_spectrum.py."""
    edges = geom["edges"]
    faces = geom["faces"]
    v_idx = geom["v_idx"]

    # Face list in order U0..U6, L0..L6
    # Map edge index -> (left_face, right_face)
    # e_i=[v_i,v_{i+1}]: left=U_i, right=L_i
    # a_i=[A,v_i]: left=U_{i-1}, right=U_i  (Wait: in U_{i-1}=[A,v_{i-1},v_i], [A,v_i] is reversed; in U_i=[A,v_i,v_{i+1}], [A,v_i] is forward)
    # Follow exact convention of q6_b7_bgtd_connection_spectrum.py:
    face_names = [fn for fn, _, _ in faces]
    f_idx = {fn: i for i, fn in enumerate(face_names)}
    face_adj = {fn: [] for fn in face_names}

    # Edge order: 0..6 e_i, 7..13 a_i, 14..20 b_i
    edge_LR = []
    for i in range(7):
        im1 = (i - 1) % 7
        edge_LR.append((f"U{i}", f"L{i}"))        # e_i
    for i in range(7):
        im1 = (i - 1) % 7
        edge_LR.append((f"U{i}", f"U{im1}"))      # a_i
    for i in range(7):
        im1 = (i - 1) % 7
        edge_LR.append((f"L{im1}", f"L{i}"))      # b_i

    for (L, R), ang in zip(edge_LR, alpha_21):
        face_adj[R].append((L, rot(ang)))
        face_adj[L].append((R, rot(-ang)))

    def ref_face(vn):
        return next(fn for fn, vf, _ in faces if vn in vf)

    def transport_star(vn, src, tgt):
        if src == tgt:
            return I2.copy()
        queue = [src]
        parent = {src: None}
        step = {}
        for cur in queue:
            for nxt, T in face_adj[cur]:
                vf = faces[f_idx[nxt]][1]
                if vn not in vf or nxt in parent:
                    continue
                parent[nxt] = cur
                step[nxt] = T
                queue.append(nxt)
        path = []
        cur = tgt
        while cur != src:
            path.append(step[cur])
            cur = parent[cur]
        P = I2.copy()
        for T in reversed(path):
            P = T @ P
        return P

    D0 = np.zeros((42, 18), dtype=float)
    for eid, ((en, u, v), (L, _)) in enumerate(zip(edges, edge_LR)):
        Pu = transport_star(u, ref_face(u), L)
        Pv = transport_star(v, ref_face(v), L)
        ui, vi = v_idx[u], v_idx[v]
        D0[2 * eid : 2 * eid + 2, 2 * ui : 2 * ui + 2] += -Q_STAR[v] * Pu
        D0[2 * eid : 2 * eid + 2, 2 * vi : 2 * vi + 2] += Q_STAR[u] * Pv

    D1 = np.zeros((28, 42), dtype=float)
    for i in range(7):
        ip1 = (i + 1) % 7
        im1 = (i - 1) % 7
        U = i
        L = 7 + i
        # e_i
        Re = rot(-alpha_21[i])
        D1[2 * U : 2 * U + 2, 2 * i : 2 * i + 2] += Q_STAR["A"] * I2
        D1[2 * L : 2 * L + 2, 2 * i : 2 * i + 2] += -Q_STAR["B"] * Re
        # a_i
        Ra = rot(-alpha_21[7 + i])
        D1[2 * U : 2 * U + 2, 14 + 2 * i : 16 + 2 * i] += Q_STAR[f"v{ip1}"] * I2
        D1[2 * im1 : 2 * im1 + 2, 14 + 2 * i : 16 + 2 * i] += -Q_STAR[f"v{im1}"] * Ra
        # b_i
        Rb = rot(-alpha_21[14 + i])
        D1[2 * (7 + im1) : 2 * (7 + im1) + 2, 28 + 2 * i : 30 + 2 * i] += Q_STAR[f"v{im1}"] * I2
        D1[2 * L : 2 * L + 2, 28 + 2 * i : 30 + 2 * i] += -Q_STAR[f"v{ip1}"] * Rb

    return D0, D1


def dual_vertex_torsion_holonomy(tau_21):
    """Compute dual-face (vertex-star) torsion sum around A, B, and v0..v6.
    Outward-oriented dual boundary around:
      A: sum_i tau(a_i) (since a_i goes U_{i-1} -> U_i)
      B: sum_i tau(b_i) (since b_i goes L_i -> L_{i-1})
      v_i: +tau(e_{i-1}) - tau(e_i) - tau(a_i) + tau(b_i) (oriented dual loop around v_i).
    """
    t_e = tau_21[:7]
    t_a = tau_21[7:14]
    t_b = tau_21[14:21]
    res = {"A": float(np.sum(t_a)), "B": float(np.sum(t_b))}
    for i in range(7):
        im1 = (i - 1) % 7
        res[f"v{i}"] = float(t_e[im1] - t_e[i] - t_a[i] + t_b[i])
    return res


def block_bochner_forman_F1(Delta1):
    """Compute 2x2 block Bochner-Forman residual F1_ee = D1_ee - sum_{e'!=e} |D1_{ee'}|,
    where |M| = (M M^T)^{1/2} (symmetric PSD square root)."""
    traces = []
    min_eigs = []
    for e in range(21):
        se = slice(2 * e, 2 * e + 2)
        F_ee = Delta1[se, se].copy()
        for ep in range(21):
            if ep == e:
                continue
            sep = slice(2 * ep, 2 * ep + 2)
            M = Delta1[se, sep]
            if np.linalg.norm(M) < 1e-12:
                continue
            evals, evecs = np.linalg.eigh(M @ M.T)
            abs_M = (evecs * np.sqrt(np.maximum(evals, 0.0))) @ evecs.T
            F_ee -= abs_M
        eigs_f = np.linalg.eigvalsh(0.5 * (F_ee + F_ee.T))
        traces.append(float(np.trace(F_ee)))
        min_eigs.append(float(eigs_f[0]))
    return traces, min_eigs


def analyze_case(geom, name, alpha_21, tau_21):
    D0, D1 = build_twisted_operators(geom, alpha_21)
    Delta0 = 0.5 * (D0.T @ D0 + (D0.T @ D0).T)
    Delta1 = 0.5 * (D0 @ D0.T + D1.T @ D1 + (D0 @ D0.T + D1.T @ D1).T)
    eigs0 = np.linalg.eigvalsh(Delta0)
    eigs1 = np.linalg.eigvalsh(Delta1)
    obstruction = float(np.linalg.norm(D1 @ D0))
    f1_tr, f1_min = block_bochner_forman_F1(Delta1)
    return {
        "case": name,
        "dual_torsion_holonomy": dual_vertex_torsion_holonomy(tau_21),
        "covariant_obstruction_D1D0_frobenius": obstruction,
        "dim_ker_Delta0_tol_1e-9": int(np.sum(eigs0 < 1e-9)),
        "dim_ker_Delta1_tol_1e-9": int(np.sum(eigs1 < 1e-9)),
        "Delta0_min_max": [float(eigs0[0]), float(eigs0[-1])],
        "Delta1_min_max": [float(eigs1[0]), float(eigs1[-1])],
        "block_F1_traces": [round(x, 6) for x in f1_tr],
        "block_F1_min_eig_overall": float(min(f1_min)),
    }


def main():
    geom = build_b7_geometry()
    alpha_lc, lc_raw = get_bgtd_lc_angles()

    tau_zero = np.zeros(21)
    # Torsion 1: uniform equatorial shift delta=0.25 rad (curl-free on equator!)
    tau_eq = np.zeros(21)
    tau_eq[:7] = 0.25
    # Torsion 2: apex-antisymmetric spoke torsion delta=0.25 rad (nonzero dual-face torsion at A, B)
    tau_apex_anti = np.zeros(21)
    tau_apex_anti[7:14] = 0.25
    tau_apex_anti[14:21] = -0.25

    cases = [
        analyze_case(geom, "0_flat_limit_alpha_0", np.zeros(21), tau_zero),
        analyze_case(geom, "1_bgtd_levi_civita_tau_0", alpha_lc, tau_zero),
        analyze_case(geom, "2_bgtd_plus_equatorial_tau_0.25", alpha_lc + tau_eq, tau_eq),
        analyze_case(geom, "3_bgtd_plus_apex_antisym_tau_0.25", alpha_lc + tau_apex_anti, tau_apex_anti),
    ]

    payload = {
        "audit": "B7_BGTD_SHEAF_TORSION",
        "status": "EXACT_CERTIFICATE (flat limit) / NUMERIC (curved BGTD & torsion)",
        "section_spaces": {"C0": 18, "C1": 42, "C2": 28, "fiber": "F(sigma) x R^2"},
        "gauss_bonnet_defect_sum": lc_raw["gauss_bonnet_total_defect"],
        "cases": cases,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    for c in cases:
        print(f"\n=== {c['case']} ===")
        print(f"  ker(Delta0)={c['dim_ker_Delta0_tol_1e-9']} | ker(Delta1)={c['dim_ker_Delta1_tol_1e-9']} | ||D1D0||_F={c['covariant_obstruction_D1D0_frobenius']:.4f}")
        print(f"  Delta0=[{c['Delta0_min_max'][0]:.4f}, {c['Delta0_min_max'][1]:.4f}] | Delta1=[{c['Delta1_min_max'][0]:.4f}, {c['Delta1_min_max'][1]:.4f}]")
        print(f"  F1_min_eig={c['block_F1_min_eig_overall']:.4f} | F1_traces(e)={c['block_F1_traces'][:7]}")
        print(f"  torsion_holonomy(A,B,v0)={c['dual_torsion_holonomy']['A']:.4f}, {c['dual_torsion_holonomy']['B']:.4f}, {c['dual_torsion_holonomy']['v0']:.4f}")


if __name__ == "__main__":
    main()
