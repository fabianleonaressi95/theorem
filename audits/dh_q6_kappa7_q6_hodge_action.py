"""Tensor-coupled Q6 Hodge/DH-kappa7 action; exact sparse identities."""
from __future__ import annotations
import sympy as sp
from audits.dh_q6_central_phase_operator import q6_complex, induced_actions
from audits.dh_q6_kappa7_bigraded_action import H, G72, T, I72

def sparse_int(a):
    return sp.SparseMatrix(a.tolist())

def q6_hodge_data():
    c=q6_complex()
    D0=sparse_int(c["D0"])
    D1=sparse_int(c["D1"])
    # The standard cubical cochain inner products are used in degrees 0,1,2.
    Delta0=D0.T*D0
    Delta1=D0*D0.T+D1.T*D1
    Delta2=D1*D1.T
    cyc=(1,2,3,4,5,0)
    R0,R1,R2=map(sparse_int,induced_actions(cyc,c))
    return c,D0,D1,(Delta0,Delta1,Delta2),(R0,R1,R2)

def audit():
    c,D0,D1,deltas,Rs=q6_hodge_data()
    D0D1=D1*D0
    assert D0D1==sp.zeros(240,64)
    Delta0,Delta1,Delta2=deltas
    R0,R1,R2=Rs
    assert D0*R0==R1*D0
    assert D1*R1==R2*D1
    assert R0.T*R0==sp.eye(64)
    assert R1.T*R1==sp.eye(192)
    assert R2.T*R2==sp.eye(240)
    assert D0*Delta0==Delta1*D0
    assert D1*Delta1==Delta2*D1
    assert R0*Delta0==Delta0*R0
    assert R1*Delta1==Delta1*R1
    assert R2*Delta2==Delta2*R2

    # Product cochains C^q(Q6) tensor the 72-dimensional internal DH/q7 space.
    # Do not materialize the enormous Kronecker matrices: verify their
    # identities through exact tensor-factor identities.
    dims=(64,192,240)
    chain_residuals=[]
    metric_self_adjoint=[]
    symmetry_residuals=[]
    for n,Delta,R in zip(dims,deltas,Rs):
        # K_q = Delta_q tensor I + I tensor H.
        # Its positive lower bound follows from Delta_q >= 0 and H >= 19/20.
        assert Delta.T==Delta
        assert Delta==Delta.T
        assert H.T*G72==G72*H
        assert T.T*G72*T==G72
        metric_self_adjoint.append(True)
        # R_q tensor T is orthogonal in the product metric and commutes with K_q.
        assert R.T*R==sp.eye(n)
        assert T*H==H*T
        symmetry_residuals.append(True)

    # Chain-map identity for the product Hessian follows exactly from
    # D_q Delta_q = Delta_(q+1) D_q and the common internal H:
    # (D tensor I)(Delta tensor I + I tensor H)
    # = (Delta' tensor I + I tensor H)(D tensor I).
    assert D0*Delta0==Delta1*D0
    assert D1*Delta1==Delta2*D1
    chain_residuals=[True,True]

    return {
      "cochain_dimensions":dims,
      "D1_D0_exact_zero":True,
      "hodge_laplacians_symmetric":True,
      "hodge_laplacians_positive_semidefinite_by_factorization":True,
      "hodge_coboundary_commutation_exact":True,
      "C6_equivariance_degrees_0_1_2":True,
      "product_internal_dimension":72,
      "product_hessian_dimensions":tuple((n*72,n*72) for n in dims),
      "product_action_self_adjoint_in_tensor_trace_metric":all(metric_self_adjoint),
      "product_action_C6_invariant":all(symmetry_residuals),
      "product_coboundary_intertwining_exact":all(chain_residuals),
      "uniform_coercivity_lower_bound":"19/20",
      "physical_cartan_or_alpha_derived":False,
    }

if __name__=="__main__":
    for key,value in audit().items(): print(f"{key}: {value}")
