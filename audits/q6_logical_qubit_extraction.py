"""Exact qubit-factor extraction from the regular Q6=(Z2)^6 vertex space."""
from __future__ import annotations
import json
import numpy as np

N=6
DIM=1<<N
X2=np.array([[0,1],[1,0]],complex)
Y2=np.array([[0,-1j],[1j,0]],complex)
Z2=np.array([[1,0],[0,-1]],complex)

def parity_dot(x:int,y:int)->int:
    return (x & y).bit_count() & 1

def validate_pair(v:int,chi:int)->None:
    if not (1 <= v < DIM and 0 <= chi < DIM):
        raise ValueError("v must be nonzero and chi a 6-bit mask")
    if parity_dot(v,chi)!=1:
        raise ValueError("dual condition chi(v)=1 is required")

def kernel_representatives(chi:int)->list[int]:
    if not (1 <= chi < DIM): raise ValueError("chi must be nonzero")
    return [x for x in range(DIM) if parity_dot(x,chi)==0]

def translation_matrix(v:int)->np.ndarray:
    if not (1 <= v < DIM): raise ValueError("v must be nonzero")
    out=np.zeros((DIM,DIM),complex)
    for x in range(DIM): out[x^v,x]=1
    return out

def character_matrix(chi:int)->np.ndarray:
    if not (1 <= chi < DIM): raise ValueError("chi must be nonzero")
    return np.diag([1 if parity_dot(x,chi)==0 else -1 for x in range(DIM)]).astype(complex)

def encoded_basis(v:int,chi:int)->np.ndarray:
    validate_pair(v,chi)
    reps=kernel_representatives(chi)
    if len(reps)!=32: raise ArithmeticError("ker(chi) must have 32 elements")
    p=np.zeros((DIM,DIM),complex)
    for k,w in enumerate(reps):
        p[w,2*k]=1
        p[w^v,2*k+1]=1
    return p

def extract_qubit(v:int,chi:int)->dict:
    validate_pair(v,chi)
    xv,z=translation_matrix(v),character_matrix(chi)
    p=encoded_basis(v,chi)
    xe,ze=p.conj().T@xv@p,p.conj().T@z@p
    xt,zt=np.kron(np.eye(32),X2),np.kron(np.eye(32),Z2)
    ye=1j*xe@ze
    yt=np.kron(np.eye(32),Y2)
    comm=0.0
    for w in kernel_representatives(chi):
        tw=translation_matrix(w)
        comm=max(comm,float(np.linalg.norm(tw@xv-xv@tw)),
                 float(np.linalg.norm(tw@z-z@tw)))
    return {
      "v":v,"chi":chi,"fiber_count":32,
      "X_square_residual":float(np.linalg.norm(xe@xe-np.eye(DIM))),
      "Z_square_residual":float(np.linalg.norm(ze@ze-np.eye(DIM))),
      "XZ_plus_ZX_residual":float(np.linalg.norm(xe@ze+ze@xe)),
      "X_factorization_residual":float(np.linalg.norm(xe-xt)),
      "Y_factorization_residual":float(np.linalg.norm(ye-yt)),
      "Z_factorization_residual":float(np.linalg.norm(ze-zt)),
      "multiplicity_translation_commutator_residual":comm,
      "exact_pauli_factorization_verified":bool(np.allclose(xe,xt) and np.allclose(ye,yt) and np.allclose(ze,zt))
    }

def run_audit()->dict:
    pairs=[(v,c) for v in range(1,DIM) for c in range(1,DIM) if parity_dot(v,c)==1]
    results=[extract_qubit(v,c) for v,c in pairs]
    keys=["X_square_residual","Z_square_residual","XZ_plus_ZX_residual",
          "X_factorization_residual","Y_factorization_residual","Z_factorization_residual",
          "multiplicity_translation_commutator_residual"]
    maxima={k:max(r[k] for r in results) for k in keys}
    passed=all(r["exact_pauli_factorization_verified"] for r in results)
    return {
      "audit":"q6-logical-qubit-extraction-v0.1","status":"PASS" if passed else "FAIL",
      "epistemic_status":{"Q6_regular_representation_as_six_qubits":"EXACT",
        "one_qubit_factor_given_dual_pair_v_chi":"PROVED_AND_EXACTLY_CERTIFIED",
        "32_equivalent_qubit_fibres":"PROVED_AND_EXACTLY_CERTIFIED",
        "unique_symmetry_selected_qubit":"OPEN_NOT_CANONICAL","physical_qubit_hardware_encoding":"OPEN"},
      "counts":{"Q6_vertices":64,"nonzero_translation_vectors":63,
        "admissible_dual_pairs_v_chi":len(pairs),"qubit_fibres_per_pair":32},
      "max_residuals_over_all_pairs":maxima,
      "interpretation":[
        "For every v!=0 and linear character chi with chi(v)=1, Q6=ker(chi) direct-sum <v>.",
        "The 64-dimensional vertex space factors as C^32 tensor C^2 in the adapted basis.",
        "Translation by v and character chi act as I_32 tensor X and I_32 tensor Z.",
        "Y=iXZ supplies the third Pauli operator; all 32 fibres carry the same qubit.",
        "The construction is exact but depends on choosing (v,chi); Q6 alone does not select a unique pair."],
      "not_established":["a unique qubit selected by the 1+7_L+7_R+49 partition",
        "a preferred physical degree of freedom","a photon-ion implementation or experimental advantage"]
    }

if __name__=="__main__":
    result=run_audit()
    print(json.dumps(result,indent=2,sort_keys=True))
    if result["status"]!="PASS": raise SystemExit("Q6 qubit extraction audit failed")
