#!/usr/bin/env python3
"""T277: period-7 DH skew generator, Singer/Fano incidence and Q6 extension."""
import json, math
import numpy as np

SINGER_POINTS=(1,2,4,3,6,7,5)
D=(0,1,3)

def audit():
    P=np.zeros((7,7))
    for j in range(7): P[(j+1)%7,j]=1
    I=np.eye(7); powers=[np.linalg.matrix_power(P,j) for j in range(7)]
    a=1/(2*math.cos(2*math.pi/7))
    c=(0.,1.,-(1+a),-a,a,1+a,-1.)
    C=sum((c[j]*powers[j] for j in range(7)),np.zeros((7,7)))
    B=I+P+powers[3]
    lines=sorted({tuple(sorted(SINGER_POINTS[(k+d)%7] for d in D)) for k in range(7)})
    fano= len(lines)==7 and all((x^y^z)==0 for x,y,z in lines) and all(
        sum({x,y}<=set(L) for L in lines)==1
        for x in range(1,8) for y in range(x+1,8))
    theta=1.
    U=np.linalg.solve(I-theta*C/2,I+theta*C/2)
    boundary=[m for m in range(64) if (m&7)==0 or (m>>3)==0]
    mixed=[m for m in range(64) if (m&7)!=0 and (m>>3)!=0]
    inv={p:r for r,p in enumerate(SINGER_POINTS)}
    U49=np.kron(U,U); A=np.zeros((64,64))
    for m in boundary: A[m,m]=1
    for m in mixed:
        i=7*inv[m&7]+inv[m>>3]
        for n in mixed:
            j=7*inv[n&7]+inv[n>>3]
            A[m,n]=U49[i,j]
    L=6*np.eye(64)
    for m in range(64):
        for b in range(6): L[m,m^(1<<b)]-=1
    K=np.zeros((64,64))
    for m in range(64): K[63-m,m]=1
    commCB=C@B-B@C
    commUB=U@B-B@U
    commL=A@L-L@A
    commK=A@K-K@A
    checks={
      "singer_order_7":np.allclose(np.linalg.matrix_power(P,7),I) and not np.allclose(P,I),
      "fano_steiner_plane":bool(fano),
      "fano_incidence_BBt_2I_plus_J":np.allclose(B@B.T,2*I+np.ones((7,7))),
      "C_skew_symmetric":np.linalg.norm(C.T+C)<1e-10,
      "C_commutes_with_Fano_incidence":np.linalg.norm(commCB)<1e-10,
      "Cayley_phase_orthogonal":np.linalg.norm(U.T@U-I)<1e-10,
      "Cayley_phase_commutes_with_Fano":np.linalg.norm(commUB)<1e-10,
      "Q6_extension_orthogonal":np.linalg.norm(A.T@A-np.eye(64))<1e-9,
      "Q6_mixed_phase_commutes_with_both_Fano_factors":
        np.linalg.norm(U49@np.kron(B,I)-np.kron(B,I)@U49)<1e-9 and
        np.linalg.norm(U49@np.kron(I,B)-np.kron(I,B)@U49)<1e-9
    }
    return {
      "task":"T277_SINGER_DH_Q6_PHASE",
      "period7":{"a7":a,"polynomial":"x^3 + 2*x^2 - x - 1",
        "coefficients":list(c),"period_sum":sum(c),"not_alpha_em":True},
      "singer_fano":{"residue_to_F2_3_label":{str(i):p for i,p in enumerate(SINGER_POINTS)},
        "cycle":list(SINGER_POINTS)+[SINGER_POINTS[0]],"difference_set":list(D),
        "lines": [list(x) for x in lines],"steiner_verified":bool(fano)},
      "seven_point_operator":{"rank_numeric":int(np.linalg.matrix_rank(C)),
        "skew_error":float(np.linalg.norm(C.T+C)),
        "commutator_with_incidence":float(np.linalg.norm(commCB)),
        "cayley_orthogonality_error":float(np.linalg.norm(U.T@U-I)),
        "cayley_commutator_with_incidence":float(np.linalg.norm(commUB))},
      "q6_extension":{"boundary":len(boundary),"mixed":len(mixed),
        "definition":"I_15 direct-sum (U_7 tensor U_7)_49",
        "orthogonality_error":float(np.linalg.norm(A.T@A-np.eye(64))),
        "commutator_hamming_laplacian":float(np.linalg.norm(commL)),
        "commutator_global_complement":float(np.linalg.norm(commK))},
      "checks":checks,
      "epistemic_status":{
        "Singer_Fano_and_incidence":"EXACT_CERTIFICATE",
        "skew_generator_and_Fano_commutation":"PROVED (circulant algebra)",
        "Cayley_orthogonality":"PROVED from skew-symmetry; residual checked numerically",
        "Q6_extension":"NUMERIC_CERTIFICATE",
        "Hamming_and_complement_compatibility":"OPEN; nonzero residuals obstruct this block ansatz",
        "alpha_em_derivation":"OPEN; a7 is not alpha_em"},
      "status":"PASS_T277_SINGER_DH_Q6_PHASE" if all(checks.values()) else "FAIL"
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
