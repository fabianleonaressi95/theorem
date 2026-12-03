"""Exact positive C6-invariant action combining q=5 and q=7 sectors."""
from __future__ import annotations
import sympy as sp
from audits.vesica_eisenstein_c6_kappa7_bridge import I6, M, G, sigma, S

I2=sp.eye(2); I36=sp.eye(36)
P=sp.zeros(6)
for j in range(6): P[(j+1)%6,j]=1
A=sp.eye(6)/5+sp.ones(6,6)*sp.Rational(2,15)
B=sp.diag(*[sigma**j*M*sigma**(-j) for j in range(6)])
T0=sp.kronecker_product(P,sigma)
T=sp.kronecker_product(I2,T0)
G36=sp.kronecker_product(sp.eye(6),G)
G72=sp.kronecker_product(I2,G36)
Gamma=sp.kronecker_product(I2,sp.kronecker_product(sp.eye(6),S))
TAUX=sp.Matrix([[0,1],[1,0]])
A36=sp.kronecker_product(A,I6)
H=sp.kronecker_product(I2,A36+I36+B**2)+sp.kronecker_product(TAUX,B)
def audit():
    assert T0*B==B*T0
    assert T*H==H*T
    assert P*A==A*P
    coupling=sp.kronecker_product(TAUX,B)
    diagonal=sp.kronecker_product(I2,A36+I36+B**2)
    assert Gamma*coupling*Gamma==-coupling
    assert Gamma*diagonal*Gamma==diagonal
    assert H.T*G72==G72*H
    assert T.T*G72*T==G72
    x=sp.Symbol("x")
    assert sp.expand(A.charpoly(x).as_expr()-(x-1)*(x-sp.Rational(1,5))**5)==0
    hp=A36+(B+sp.Rational(1,2)*I36)**2+sp.Rational(3,4)*I36
    hm=A36+(B-sp.Rational(1,2)*I36)**2+sp.Rational(3,4)*I36
    assert hp==A36+I36+B**2+B
    assert hm==A36+I36+B**2-B
    return {"orbit_lift_dimension":B.shape,"full_hessian_dimension":H.shape,
      "C6_covariance_exact":True,"trace_metric_self_adjoint_exact":True,
      "q7_coupling_antipodal_odd_exact":True,"q5_diagonal_sector_antipodal_even_exact":True,
      "positive_action_certificate":"A36 + (B +/- I/2)^2 + 3I/4; A >= I/5",
      "strict_lower_bound":"19/20","alpha_or_physical_coupling_derived":False}
if __name__=="__main__":
    for k,v in audit().items(): print(f"{k}: {v}")
