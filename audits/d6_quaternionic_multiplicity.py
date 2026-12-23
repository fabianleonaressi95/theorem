"""D6-equivariant quaternionic structure after minimal multiplicity doubling."""
from __future__ import annotations
import json
import numpy as np
from scripts.audit_jones_stokes_q6_intertwiner import d6_generators, theta, EPS, su2
I6=np.eye(6,dtype=complex)

def multiplicity_complex_structure(m:int)->np.ndarray:
    if not isinstance(m,int) or m<1: raise ValueError("multiplicity m must be positive")
    if m%2: raise ValueError("real orthogonal complex structure requires even multiplicity")
    eps=np.array([[0.,1.],[-1.,0.]])
    return np.kron(np.eye(m//2),eps)

def d6_lifted_generators(m:int):
    r,s=d6_generators(); ident=np.eye(m)
    return np.kron(r,ident),np.kron(s,ident)

def sigma_matrix(m:int)->np.ndarray:
    return np.kron(I6,multiplicity_complex_structure(m))

def common_d6_fixed_vector()->np.ndarray:
    v=np.ones(6)/np.sqrt(6); r,s=d6_generators()
    if not(np.allclose(r@v,v) and np.allclose(s@v,v)): raise ArithmeticError("no D6 singlet vector")
    return v

def commutant_dimension(m:int,tol:float=1e-9)->int:
    n=6*m; r,s=d6_lifted_generators(m); ident=np.eye(n,dtype=complex)
    mat=np.vstack([np.kron(g.T,ident)-np.kron(ident,g) for g in (r,s)])
    sv=np.linalg.svd(mat,compute_uv=False)
    return n*n-int(np.sum(sv>tol))

def run_audit(samples:int=64,seed:int=20261218)->dict:
    m=2; r,s=d6_lifted_generators(m); a=sigma_matrix(m); n=12
    ident=np.eye(n,dtype=complex); rng=np.random.default_rng(seed)
    square=float(np.linalg.norm(a@np.conjugate(a)+ident))
    d6=max(float(np.linalg.norm(a@np.conjugate(g)-g@a)) for g in (r,s))
    v=common_d6_fixed_vector()
    singlet=max(float(np.linalg.norm(d6_generators()[0]@v-v)),float(np.linalg.norm(d6_generators()[1]@v-v)))
    su2res=thetares=0.
    for _ in range(samples):
        z=rng.normal(size=2)+1j*rng.normal(size=2); z/=np.linalg.norm(z)
        U=su2(z[0],z[1]); j=rng.normal(size=2)+1j*rng.normal(size=2)
        emb=np.kron(v,j); lift=np.kron(I6,U)
        sig=lambda x:a@np.conjugate(x)
        su2res=max(su2res,float(np.linalg.norm(sig(lift@emb)-lift@sig(emb))))
        thetares=max(thetares,float(np.linalg.norm(sig(emb)-np.kron(v,theta(j)))))
    cdim=commutant_dimension(2); expected=4*2**2
    passed=max(square,d6,singlet,su2res,thetares)<1e-10 and cdim==expected
    return {"audit":"d6-quaternionic-multiplicity-v0.1","status":"PASS" if passed else "FAIL",
      "epistemic_status":{"D6_equivariant_antiunitary_square_minus_I_after_multiplicity_2":"NUMERICALLY_VERIFIED_CONSTRUCTION","minimality_of_even_multiplicity":"PROVED_BY_DETERMINANT_ON_EACH_REAL_ISOTYPIC_BLOCK","SU2_compatibility_on_multiplicity_factor":"NUMERICALLY_VERIFIED","Jones_embedding_on_D6_trivial_isotypic_line":"NUMERICALLY_VERIFIED","old_tau_sheet_exchange_intertwiner":"STILL_PROVED_IMPOSSIBLE","experimental_photon_ion_encoding":"OPEN"},
      "representation":{"original_dimension":6,"multiplicity":2,"enlarged_dimension":12,"D6_irrep_dimensions":[1,1,2,2],"multiplicities_after_enlargement":[2,2,2,2],"commutant_dimension_numeric":cdim,"commutant_dimension_rep_theory":expected},
      "residuals":{"Sigma_square_plus_identity":square,"Sigma_D6_commutator":d6,"Sigma_SU2_commutator_on_embedded_fibre":su2res,"Jones_Theta_to_Sigma_intertwiner":thetares,"D6_trivial_line_invariance":singlet},
      "interpretation":["Sigma=(I6 tensor epsilon)K commutes with full lifted D6.","The D6-trivial line tensored with C2 embeds the Jones spinor and intertwines Theta with Sigma.","Sigma is not tau=r^3; the old unitary-versus-antiunitary obstruction is unchanged."],
      "not_established":["physical realization of the multiplicity qubit","encoding of all 64 Q6 vertices","experimental predictive advantage"]}
if __name__=="__main__":
    result=run_audit(); print(json.dumps(result,indent=2,sort_keys=True))
    if result["status"]!="PASS": raise SystemExit("D6 quaternionic multiplicity audit failed")
