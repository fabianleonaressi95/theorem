#!/usr/bin/env python3
"""T386.22: finite exterior transport curvature vs infinitesimal Cartan curvature."""
from itertools import combinations
import importlib.util, json
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
base = load("t38614", ROOT / "scripts/audits/q6_bgn_global_covariant_dirac.py")
basis = base.subsets()
idx = {s:n for n,s in enumerate(basis)}

def wedge_rep(M):
    W = sp.zeros(64)
    for col,s in enumerate(basis):
        for row,t in enumerate(basis):
            if len(s)==len(t):
                W[row,col] = sp.Integer(1) if not s else M.extract(t,s).det()
    return W

def derivation_rep(F):
    """Lie algebra action induced on the full exterior algebra."""
    R = sp.zeros(64)
    for col,s in enumerate(basis):
        for p,k in enumerate(s):
            rest = list(s)
            rest.pop(p)
            for a in range(6):
                if a in rest or F[a,k] == 0:
                    continue
                seq = rest + [a]
                inv = sum(seq[u] > seq[v] for u in range(len(seq)) for v in range(u+1,len(seq)))
                t = tuple(sorted(seq))
                R[idx[t],col] += F[a,k] * (-1 if inv % 2 else 1)
    return R

def fro_sq(A):
    return sp.trace(A.T*A)
def exact_rank(A):
    return int(A.rank())

def build_local(tau):
    original = base.edge_coframe
    def changed(x,k):
        b = original(x,k)
        return b if tau == 1 else [2*int(a==k)-b[a] for a in range(6)]
    base.edge_coframe = changed
    try:
        H = [[[sp.Integer(0) for _ in range(6)] for _ in range(6)] for _ in range(6)]
        for i,j in combinations(range(6),2):
            v = base.plaquette_torsion(0,i,j)
            for a in range(6):
                H[a][i][j] = v[a]
                H[a][j][i] = -v[a]
        Omega=[]
        for k in range(6):
            M=sp.zeros(6)
            for a in range(6):
                for b in range(6):
                    M[a,b]=sp.Rational(1,2)*H[a][k][b]
            Omega.append(M)
        U=[(sp.eye(6)+M/2)*(sp.eye(6)-M/2).inv() for M in Omega]
        W=[wedge_rep(V) for V in U]
        return Omega,U,W
    finally:
        base.edge_coframe=original

def mul_series2(a,b):
    """Multiply matrix power series modulo t^3."""
    return [
        a[0]*b[0],
        a[0]*b[1]+a[1]*b[0],
        a[0]*b[2]+a[1]*b[1]+a[2]*b[0],
    ]

def cayley_series2(O):
    I=sp.eye(6)
    return [I,O,O*O/2]

def inverse_cayley_series2(O):
    I=sp.eye(6)
    return [I,-O,O*O/2]

def holonomy_quadratic_coefficient(Oi,Oj):
    """Coefficient of t^2 in Cayley(tOi/2) Cayley(tOj/2) ... inverse loop."""
    p=mul_series2(cayley_series2(Oi),cayley_series2(Oj))
    p=mul_series2(p,inverse_cayley_series2(Oi))
    p=mul_series2(p,inverse_cayley_series2(Oj))
    return p[2]

def audit():
    results=[]
    for tau in (+1,-1):
        Omega,U,W=build_local(tau)
        for i,j in combinations(range(6),2):
            F=Omega[i]*Omega[j]-Omega[j]*Omega[i]
            C=W[i]*W[j]-W[j]*W[i]
            R=derivation_rep(F)
            hol2=holonomy_quadratic_coefficient(Omega[i],Omega[j])
            assert hol2 == F
            # Exact functoriality of the exterior representation:
            assert W[i]*W[j] == wedge_rep(U[i]*U[j])
            assert W[j]*W[i] == wedge_rep(U[j]*U[i])
            # Degree-one block is precisely the vector transport commutator.
            degree_one=[n for n,s in enumerate(basis) if len(s)==1]
            assert C.extract(degree_one,degree_one) == U[i]*U[j]-U[j]*U[i]
            den=fro_sq(R)
            alpha=sp.cancel(sp.trace(C.T*R)/den) if den else sp.Integer(0)
            residual=C-alpha*R
            c2=fro_sq(C); r2=fro_sq(residual)
            results.append({
                "tau":tau,"pair":[i,j],"within_block":i//3==j//3,
                "vector_curvature_nonzero":F != sp.zeros(6),
                "finite_exterior_commutator_nonzero":C != sp.zeros(64),
                "lie_lift_rank":exact_rank(R),
                "finite_commutator_rank":exact_rank(C),
                "frobenius_projection_coefficient":str(alpha),
                "relative_residual":float(sp.sqrt(r2/c2)) if c2 else 0.0,
                "exact_holonomy_taylor_t2_equals_vector_curvature":hol2==F,
                "exact_holonomy_taylor_t2_equals_vector_curvature_lift":derivation_rep(hol2)==R,
                "exactly_equal_to_lie_curvature_lift":C==R,
                "exactly_proportional_to_lie_curvature_lift":residual==sp.zeros(64),
                "vector_curvature_matrix":str(F.tolist()),
            })
    plus=[r for r in results if r["tau"]==1]
    active=[r for r in plus if r["finite_exterior_commutator_nonzero"]]
    return {
        "stage":"T386.22",
        "exterior_representation":"W_i = Lambda^*(U_i), U_i = Cayley(Omega_i/2)",
        "curvature_definitions":{
            "finite":"C_ij = Lambda^*(U_i) Lambda^*(U_j) - Lambda^*(U_j) Lambda^*(U_i)",
            "infinitesimal":"rho_*([Omega_i,Omega_j])",
        },
        "all_30_pair_background_cases":len(results),
        "plus_background_active_pairs":len(active),
        "plus_background_mixed_zero_pairs":sum(not r["within_block"] and not r["finite_exterior_commutator_nonzero"] for r in plus),
        "all_holonomy_taylor_t2_coefficients_equal_vector_curvature":all(r["exact_holonomy_taylor_t2_equals_vector_curvature"] for r in results),
        "all_holonomy_taylor_t2_coefficients_equal_exterior_lie_lifts":all(r["exact_holonomy_taylor_t2_equals_vector_curvature_lift"] for r in results),
        "all_finite_incidence_commutators_equal_infinitesimal_lifts":all(r["exactly_equal_to_lie_curvature_lift"] for r in results),
        "all_active_finite_commutators_proportional_to_lie_lifts":all(r["exactly_proportional_to_lie_curvature_lift"] for r in results if r["finite_exterior_commutator_nonzero"]),
        "records":results,
        "status":"EXACT_RATIONAL_LOCAL_COMPARISON",
    }

if __name__=="__main__":
    out=audit()
    print(json.dumps(out,indent=2,sort_keys=True))
    assert out["plus_background_active_pairs"]==6
    assert out["plus_background_mixed_zero_pairs"]==9
    assert out["all_holonomy_taylor_t2_coefficients_equal_vector_curvature"]
    assert out["all_holonomy_taylor_t2_coefficients_equal_exterior_lie_lifts"]
