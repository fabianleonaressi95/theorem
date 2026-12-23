#!/usr/bin/env python3
"""Exact audit of sqrt(2), log-spiral scaling, and Q6 projectors."""
import json, math
from pathlib import Path
import numpy as np

tol=1e-12
I8=np.eye(8); one=np.ones((8,1)); J=(one@one.T)/8.0; Q=I8-J; I64=np.eye(64)
Ps=[np.kron(J,J),np.kron(Q,J),np.kron(J,Q),np.kron(Q,Q)]
names=['P0','PL','PR','PM']
ranks=[int(round(np.linalg.matrix_rank(p,tol=tol))) for p in Ps]
b=2*math.log(2)/math.pi
checks={
 'J_idempotent':bool(np.allclose(J@J,J,atol=tol)),
 'Q_idempotent':bool(np.allclose(Q@Q,Q,atol=tol)),
 'symmetric_projectors':all(np.allclose(p.T,p,atol=tol) for p in Ps),
 'idempotent_projectors':all(np.allclose(p@p,p,atol=tol) for p in Ps),
 'pairwise_orthogonal':all(np.allclose(Ps[i]@Ps[j],0,atol=tol) for i in range(4) for j in range(4) if i!=j),
 'sum_identity':bool(np.allclose(sum(Ps),I64,atol=tol)),
 'ranks_1_7_7_49':ranks==[1,7,7,49],
 'sqrt2_per_45deg':math.isclose(math.exp(b*math.pi/4),math.sqrt(2),abs_tol=tol),
 '2_per_90deg':math.isclose(math.exp(b*math.pi/2),2.0,abs_tol=tol),
 '16_per_full_turn':math.isclose(math.exp(b*2*math.pi),16.0,abs_tol=tol),
}
ok=all(checks.values())
result={'title':'Q6 sqrt2 / Krystal spiral audit','status':'EXACT_CERTIFICATE' if ok else 'OPEN','scope':'Geometric and algebraic identities only; no physical identification asserted.','projector_ranks':dict(zip(names,ranks)),'decomposition':'1+7+7+49','log_spiral_b':'2 ln(2) / pi','scale_per_45deg':'sqrt(2)','scale_per_90deg':'2','scale_per_360deg':'16','checks':checks,'all_checks_pass':ok,'interpretation_status':{'Kathara_Krystal_to_Q6':'CONDITIONAL','angular_labels_equal_spatial_octants':'OPEN','49_modes_are_Moire_modes':'OPEN','fractal_without_explicit_IFS':'NOT_ESTABLISHED'}}
out=Path('audits/Q6_SQRT2_KRYSTAL_SPIRAL.json'); out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2,sort_keys=True))
raise SystemExit(0 if ok else 1)
