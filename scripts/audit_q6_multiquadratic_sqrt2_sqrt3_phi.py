#!/usr/bin/env python3
"""Exact rational audit of Q(sqrt(2),sqrt(3),sqrt(5)) vs uniform Q6 projectors."""
import json
from pathlib import Path
import sympy as sp

n=8
I=sp.eye(n)
one=sp.ones(n,1)
J=one*one.T/sp.Integer(n)
Q=I-J

def mult_sqrt(bit):
    M=sp.zeros(n)
    for mask in range(n):
        out=mask^(1<<bit)
        coeff=2 if mask&(1<<bit) else 1
        M[out,mask]=coeff
    return M

L2=mult_sqrt(0)
L3=mult_sqrt(1)
L5=mult_sqrt(2)
Lphi=(I+L5)/2
ops={'sqrt2':L2,'sqrt3':L3,'sqrt5':L5,'phi':Lphi}
P0=sp.kronecker_product(J,J)
PL=sp.kronecker_product(Q,J)
PR=sp.kronecker_product(J,Q)
PM=sp.kronecker_product(Q,Q)
Ps=[P0,PL,PR,PM]
ranks=[p.rank() for p in Ps]
checks={
 'projector_ranks_1_7_7_49':ranks==[1,7,7,49],
 'projectors_sum_identity':sum(Ps)==sp.eye(64),
 'projectors_pairwise_orthogonal':all(Ps[i]*Ps[j]==sp.zeros(64) for i in range(4) for j in range(4) if i!=j),
}
mixing={}
for name,L in ops.items():
    a=Q*L*J
    b=J*L*Q
    mixing[name]={'rank_Q_L_J':a.rank(),'rank_J_L_Q':b.rank(),'Q_L_J_nonzero':a!=sp.zeros(8),'J_L_Q_nonzero':b!=sp.zeros(8)}
    checks[name+'_mixes_mean_and_zero_sum']=a!=sp.zeros(8) and b!=sp.zeros(8)

# Verify tensor-sector couplings for the two factor actions.
tensor={}
for name,L in ops.items():
    A=sp.kronecker_product(L,I)
    B=sp.kronecker_product(I,L)
    tensor[name]={
      'L_tensor_I_P0_to_PL':(PL*A*P0)!=sp.zeros(64),
      'L_tensor_I_PR_to_PM':(PM*A*PR)!=sp.zeros(64),
      'I_tensor_L_P0_to_PR':(PR*B*P0)!=sp.zeros(64),
      'I_tensor_L_PL_to_PM':(PM*B*PL)!=sp.zeros(64),
    }
all_ok=all(checks.values())
result={
 'title':'Q6 multiquadratic sqrt2 sqrt3 phi compatibility audit',
 'field':'Q(sqrt(2),sqrt(3),sqrt(5))','field_degree':8,'tensor_dimension':64,
 'basis':['1','sqrt2','sqrt3','sqrt5','sqrt6','sqrt10','sqrt15','sqrt30'],
 'geometric_constants':{'square_diagonal_ratio':'sqrt(2)','vesica_ratio':'sqrt(3)','regular_pentagon_diagonal_side':'phi=(1+sqrt(5))/2'},
 'uniform_projector_ranks':dict(zip(['P0','PL','PR','PM'],ranks)),
 'mixing_blocks':mixing,'tensor_sector_couplings':tensor,
 'checks':checks,'all_checks_pass':all_ok,
 'conclusion':'The 1+7+7+49 orthogonal decomposition is valid as a vector-space projector decomposition, but is not invariant under the tested field multiplication operators.',
 'status':'EXACT_CERTIFICATE' if all_ok else 'OPEN',
 'interpretation_status':{'K_tensor_K_is_canonically_Q6':'OPEN','49_sector_is_multiplication_invariant':'FALSE_FOR_TESTED_UNIFORM_PROJECTORS','49_modes_are_Moire_modes':'OPEN'}
}
out=Path('audits/Q6_MULTQUADRATIC_SQRT2_SQRT3_PHI.json')
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2,sort_keys=True))
raise SystemExit(0 if all_ok else 1)
