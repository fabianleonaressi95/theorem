#!/usr/bin/env python3
"""GEOM-NARESSI-36: numerical Kato test for the existing B7 Cartan family."""
import json, math, sys
from pathlib import Path
import numpy as np
REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))
from b7_intrinsic_sheaf_exact_verify import build_b7_geometry
from b7_bgtd_sheaf_torsion_bridge import build_twisted_operators, get_bgtd_lc_angles
from b7_covariant_cartan_sheaf_connection import build_cartan_coupled_D1, build_dirac_88, compute_face_cartan_vectors
OUT = REPO / "audits" / "GEOM_NARESSI_36_B7_KATO_AUDIT.json"
N_STEPS, AMPLITUDE, KAPPA, ZERO_TOL = 384, 0.25, 1.0, 1e-8

def operator_at(geom, alpha_lc, tau_eq, tau_apex, angle):
    alpha = alpha_lc + AMPLITUDE * (math.cos(angle)*tau_eq + math.sin(angle)*tau_apex)
    D0, D1 = build_twisted_operators(geom, alpha)
    torsion = compute_face_cartan_vectors(geom, alpha)
    D1k = build_cartan_coupled_D1(geom, D1, torsion, KAPPA)
    H = build_dirac_88(D0, D1k)
    return 0.5*(H+H.T), float(np.linalg.norm(torsion)), float(np.linalg.norm(D1k@D0))

def zero_projector(H):
    vals, vecs = np.linalg.eigh(H)
    zero = np.abs(vals) < ZERO_TOL
    rank = int(np.count_nonzero(zero))
    if rank != 4:
        raise AssertionError(f"expected nullity 4, got {rank}; spectrum={vals}")
    gap = float(np.min(np.abs(vals[~zero])))
    return vecs[:,zero], gap

def polar_transport_frame(W,V):
    overlap = W.T @ V
    U, singular, Vh = np.linalg.svd(overlap)
    if float(np.min(singular)) < 1e-8:
        raise AssertionError("adjacent zero-mode subspaces lost overlap rank")
    return V @ (Vh.T @ U.T), singular

def main():
    geom = build_b7_geometry()
    alpha_lc, _ = get_bgtd_lc_angles()
    tau_eq, tau_apex = np.zeros(21), np.zeros(21)
    tau_eq[:7] = 0.25
    tau_apex[7:14], tau_apex[14:21] = 0.25, -0.25
    frames, gaps, torsions, defects, step_norms = [], [], [], [], []
    for j in range(N_STEPS+1):
        angle = 2*math.pi*j/N_STEPS
        H, tn, defect = operator_at(geom,alpha_lc,tau_eq,tau_apex,angle)
        V,gap = zero_projector(H)
        if frames:
            P0, P1 = frames[-1]@frames[-1].T, V@V.T
            step_norms.append(float(np.linalg.norm(P1-P0,ord="fro")))
        frames.append(V); gaps.append(gap); torsions.append(tn); defects.append(defect)
    W = frames[0].copy()
    overlap_minima=[]
    for V in frames[1:]:
        W,sing=polar_transport_frame(W,V)
        overlap_minima.append(float(np.min(sing)))
    holonomy=frames[0].T@W
    orth_error=float(np.linalg.norm(holonomy.T@holonomy-np.eye(4)))
    eigvals=np.linalg.eigvals(holonomy)
    eigvals=sorted([[float(z.real),float(z.imag)] for z in eigvals],key=lambda z:(round(z[0],10),round(z[1],10)))
    endpoint_error=float(np.linalg.norm(frames[0]@frames[0].T-frames[-1]@frames[-1].T,ord="fro"))
    result={
      "audit":"GEOM_NARESSI_36_B7_KATO_AUDIT",
      "status":"NUMERIC finite-dimensional spectral transport; no physical braid claim",
      "operator":"self-adjoint 88x88 Dirac-Hodge-Cartan from B7 BGTD and Cartan torsion coupling",
      "family":{"alpha(theta)":"alpha_LC + 0.25*cos(theta)*tau_eq + 0.25*sin(theta)*tau_apex_anti","kappa":KAPPA,"steps":N_STEPS},
      "zero_cluster_rank_each_sample":4,
      "minimum_nonzero_spectral_gap":float(min(gaps)),
      "maximum_nonzero_spectral_gap":float(max(gaps)),
      "minimum_adjacent_subspace_overlap_singular_value":float(min(overlap_minima)),
      "maximum_projector_step_frobenius":float(max(step_norms)),
      "endpoint_projector_frobenius_error":endpoint_error,
      "kato_holonomy_4x4":holonomy.tolist(),
      "kato_holonomy_eigenvalues_real_imag":eigvals,
      "kato_holonomy_orthogonality_error":orth_error,
      "cartan_torsion_norm_range":[float(min(torsions)),float(max(torsions))],
      "covariant_D1D0_defect_range":[float(min(defects)),float(max(defects))],
      "interpretation":[
       "The rank-four kernel projector is obtained from the supplied B7 operator, not prescribed by a target gate.",
       "The reported holonomy is numerical and depends on this loop and discretization.",
       "The rank-four index sector is not the two-dimensional Majorana logical doublet.",
       "A physical Berry/Majorana identification remains OPEN; no gate is inferred."
      ]
    }
    OUT.write_text(json.dumps(result,indent=2),encoding="utf-8")
    print("WROTE:",OUT)
    print("rank(P0)=4 at all",N_STEPS+1,"samples")
    print("minimum spectral gap:",result["minimum_nonzero_spectral_gap"])
    print("minimum adjacent overlap:",result["minimum_adjacent_subspace_overlap_singular_value"])
    print("Kato holonomy eigenvalues:",eigvals)
    print("holonomy orthogonality error:",orth_error)
    print("endpoint projector error:",endpoint_error)
if __name__=="__main__": main()
