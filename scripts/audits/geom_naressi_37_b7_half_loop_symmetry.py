#!/usr/bin/env python3
"""GEOM-NARESSI-37: B7 apex-exchange half-loop symmetry on the Kato kernel."""
import json, math, sys
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"scripts"/"audits"))
from b7_intrinsic_sheaf_exact_verify import build_b7_geometry
from b7_bgtd_sheaf_torsion_bridge import get_bgtd_lc_angles
from geom_naressi_36_b7_kato_audit import operator_at, zero_projector, polar_transport_frame
OUT=ROOT/"audits"/"GEOM_NARESSI_37_B7_HALF_LOOP_SYMMETRY.json"
N_HALF=192

def build_geometric_involution(geom):
    """Proper half-turn (x,y,z)->(x,-y,-z), in local coframe coordinates."""
    S=np.zeros((88,88),dtype=float)
    vi=geom["v_idx"]
    ei=geom["e_idx"]
    fi={name:i for i,(name,_,_) in enumerate(geom["faces"])}
    vmap={"A":"B","B":"A"}
    for i in range(7): vmap[f"v{i}"]=f"v{6-i}"
    emap={}
    esign={}
    for i in range(7):
        emap[f"e{i}"]=f"e{(5-i)%7}"; esign[f"e{i}"]=-1
        emap[f"a{i}"]=f"b{6-i}"; esign[f"a{i}"]=1
        emap[f"b{i}"]=f"a{6-i}"; esign[f"b{i}"]=1
    fmap={}
    for i in range(7):
        fmap[f"U{i}"]=f"L{(5-i)%7}"
        fmap[f"L{i}"]=f"U{(5-i)%7}"
    def put(block, source, target, sign=1):
        for k in range(2):
            S[block+2*target+k,block+2*source+k]=sign
    for name,j in vi.items(): put(0,j,vi[vmap[name]])
    for name,j in ei.items(): put(18,j,ei[emap[name]],esign[name])
    for name,j in fi.items(): put(60,j,fi[fmap[name]])
    return S

def main():
    geom=build_b7_geometry()
    alpha_lc,_=get_bgtd_lc_angles()
    tau_eq=np.zeros(21); tau_eq[:7]=0.25
    tau_apex=np.zeros(21); tau_apex[7:14]=0.25; tau_apex[14:21]=-0.25
    S=build_geometric_involution(geom)
    involution_error=float(np.linalg.norm(S@S-np.eye(88)))
    orth_error=float(np.linalg.norm(S.T@S-np.eye(88)))
    defects=[]
    for j in range(N_HALF+1):
        th=math.pi*j/N_HALF
        H0,_,_=operator_at(geom,alpha_lc,tau_eq,tau_apex,th)
        H1,_,_=operator_at(geom,alpha_lc,tau_eq,tau_apex,th+math.pi)
        defects.append(float(np.linalg.norm(S@H0@S.T-H1,ord="fro")))
    # Transport the rank-four kernel from theta=0 to theta=pi.
    H0,_,_=operator_at(geom,alpha_lc,tau_eq,tau_apex,0.0)
    V0,gap0=zero_projector(H0)
    W=V0.copy()
    min_overlap=1.0
    for j in range(1,N_HALF+1):
        th=math.pi*j/N_HALF
        H,_,_=operator_at(geom,alpha_lc,tau_eq,tau_apex,th)
        V,_=zero_projector(H)
        W,sv=polar_transport_frame(W,V)
        min_overlap=min(min_overlap,float(np.min(sv)))
    Hpi,_,_=operator_at(geom,alpha_lc,tau_eq,tau_apex,math.pi)
    Vpi,gappi=zero_projector(Hpi)
    seam_residual=float(np.linalg.norm((np.eye(88)-Vpi@Vpi.T)@(S@V0),ord="fro"))
    A=W.T@S@V0
    A_orth=float(np.linalg.norm(A.T@A-np.eye(4)))
    A_invol=float(np.linalg.norm(A@A-np.eye(4)))
    evals=np.linalg.eigvals(A)
    evals_sorted=sorted([[float(z.real),float(z.imag)] for z in evals],key=lambda z:(round(z[0],10),round(z[1],10)))
    plus_rank=int(round(np.trace((np.eye(4)+A)/2))) if A_invol<1e-6 else None
    minus_rank=int(round(np.trace((np.eye(4)-A)/2))) if A_invol<1e-6 else None
    result={
      "audit":"GEOM_NARESSI_37_B7_HALF_LOOP_SYMMETRY",
      "status":"NUMERIC NO-GO for the cell-only lift with identity local-fibre action; not a Majorana identification",
      "geometric_map":"(x,y,z)->(x,-y,-z), A<->B, v_i->v_(6-i)",
      "cochain_action":"vertices and faces preserve orientation; e_i reverses sign; a_i<->b_(6-i)",
      "S_square_error":involution_error,
      "S_orthogonality_error":orth_error,
      "H(theta+pi)=S H(theta) S^T maximum_frobenius_defect":float(max(defects)),
      "half_loop_steps":N_HALF,
      "kernel_rank":4,
      "minimum_endpoint_gap":float(min(gap0,gappi)),
      "minimum_adjacent_overlap_singular_value":min_overlap,
      "S_kernel_to_endpoint_projector_residual":seam_residual,
      "induced_half_loop_symmetry_matrix":A.tolist(),
      "induced_matrix_orthogonality_error":A_orth,
      "induced_matrix_involution_error":A_invol,
      "induced_matrix_eigenvalues_real_imag":evals_sorted,
      "plus_eigenspace_rank_if_involution":plus_rank,
      "minus_eigenspace_rank_if_involution":minus_rank,
      "interpretation":[
       "This tests the geometrically defined proper half-turn, not a freely selected logical Pauli.",
       "The tested cell-only lift fails family covariance and does not preserve the rank-four kernel.",
       "A nontrivial local coframe/fibre action has not been derived or tested; this result does not rule out such a corrected lift.",
       "Even a rank-two eigenspace is not identified with the Majorana logical doublet without an independent intertwiner."
      ]
    }
    OUT.write_text(json.dumps(result,indent=2),encoding="utf-8")
    print("S^2 error:",involution_error,"orthogonality:",orth_error)
    print("max half-loop covariance defect:",max(defects))
    print("kernel transport overlap:",min_overlap,"symmetry-to-kernel residual:",seam_residual)
    print("A orthogonality:",A_orth,"A involution:",A_invol)
    print("A eigenvalues:",evals_sorted,"ranks:",plus_rank,minus_rank)

if __name__=="__main__": main()
