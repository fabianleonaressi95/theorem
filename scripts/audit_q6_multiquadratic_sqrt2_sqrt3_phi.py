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
        M[mask^(1<<bit),mask]=2 if mask&(1<<bit) else 1
    return M

ops={'sqrt2':mult_sqrt(0),'sqrt3':mult_sqrt(1),'sqrt5':mult_sqrt(2)}
ops['phi']=(I+ops['sqrt5'])/2
# Exact factor-level certificates imply the 64-dimensional tensor identities.
checks={
 'J_idempotent':J*J==J,
 'Q_idempotent':Q*Q==Q,
 'JQ_zero':J*Q==sp.zeros(n),
 'QJ_zero':Q*J==sp.zeros(n),
 'ranks_1_7_7_49':J.rank()==1 and Q.rank()==7,
 'tensor_resolution_identity':(J+Q)==I,
}
mixing={}
tensor={}
for name,L in ops.items():
    a=Q*L*J
    b=J*L*Q
    ra,rb=a.rank(),b.rank()
    mixing[name]={'rank_Q_L_J':ra,'rank_J_L_Q':rb,'Q_L_J_nonzero':a!=sp.zeros(n),'J_L_Q_nonzero':b!=sp.zeros(n)}
    checks[name+'_mixes_mean_and_zero_sum']=ra>0 and rb>0
    # (Q L J) tensor J and J tensor (Q L J) are the exact off-diagonal blocks.
    tensor[name]={
      'L_tensor_I_P0_to_PL_rank':ra*J.rank(),
      'L_tensor_I_PR_to_PM_rank':ra*Q.rank(),
      'I_tensor_L_P0_to_PR_rank':J.rank()*ra,
      'I_tensor_L_PL_to_PM_rank':Q.rank()*ra,
    }
all_ok=all(checks.values())
result={
 'title':'Q6 multiquadratic sqrt2 sqrt3 phi compatibility audit',
 'field':'Q(sqrt(2),sqrt(3),sqrt(5))','field_degree':8,'tensor_dimension':64,
 'basis':['1','sqrt2','sqrt3','sqrt5','sqrt6','sqrt10','sqrt15','sqrt30'],
 'geometric_constants':{'square_diagonal_ratio':'sqrt(2)','vesica_ratio':'sqrt(3)','regular_pentagon_diagonal_side':'phi=(1+sqrt(5))/2'},
 'uniform_projector_ranks':{'P0':1,'PL':7,'PR':7,'PM':49},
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
