#!/usr/bin/env python3
"""High-precision exploratory Riesz solve from the Gaussian-face recurrence.

The five 4D face bases are evaluated by Plackett's 1D representation using
mpmath quadrature. All other zero-degree face bases use closed arcsine forms.
Moments are propagated by exact-form integration-by-parts recurrence, then
the 126x126 system is solved at configurable precision.

IMPORTANT: mpmath.quad is not interval arithmetic. The output is NUMERIC,
not a rigorous enclosure or EXACT_CERTIFICATE.
"""
from __future__ import annotations
import argparse, csv, json
from functools import lru_cache
from pathlib import Path
import mpmath as mp
try:
    # Package import for unittest/module execution; sibling import for direct script execution.
    from .q6_ahk_degree5_chow_vector import orbit_records
except ImportError:
    from q6_ahk_degree5_chow_vector import orbit_records

def compositions(total, parts, prefix=()):
    if parts == 1:
        yield prefix + (total,)
    else:
        for first in range(1, total-parts+2):
            yield from compositions(total-first, parts-1, prefix+(first,))

def gap_basis():
    basis=[]
    for k in range(1,6):
        for a in compositions(5,k):
            for b in compositions(6,k+1):
                alpha=[0]*5; s=0
                for power, block in zip(a,b[:-1]):
                    s += block; alpha[s-1]=power
                basis.append(tuple(alpha))
    if len(basis)!=126 or len(set(basis))!=126:
        raise AssertionError("gap basis must be the 126 degree-five monomials")
    return basis

def make_engine(dps):
    mp.mp.dps=dps
    def Cmat(J):
        return mp.matrix([[mp.mpf(min(i+1,j+1))-mp.mpf((i+1)*(j+1))/6
                           for j in J] for i in J])
    def p4(R):
        pairs=[(i,j) for i in range(4) for j in range(i+1,4)]
        def integrand(x):
            Rt=mp.eye(4)+x*(R-mp.eye(4)); total=mp.mpf(0)
            for i,j in pairs:
                delta=R[i,j]
                if delta==0: continue
                rest=[k for k in range(4) if k not in (i,j)]
                A=mp.matrix([[Rt[a,b] for b in (i,j)] for a in (i,j)])
                B=mp.matrix([[Rt[a,b] for b in (i,j)] for a in rest])
                S=mp.matrix([[Rt[a,b] for b in rest] for a in rest])-B*A**-1*B.T
                rho=S[0,1]/mp.sqrt(S[0,0]*S[1,1])
                total += delta/(2*mp.pi*mp.sqrt(1-(x*delta)**2))*(
                    mp.mpf(1)/4+mp.asin(rho)/(2*mp.pi))
            return total
        return mp.mpf(1)/16+mp.quad(integrand,[0,mp.mpf(1)/2,1])
    @lru_cache(None)
    def base(J):
        k=len(J)
        if k==0: return mp.mpf(1)
        C=Cmat(J); det=mp.det(C)
        if k==1: return mp.sqrt(mp.pi/(2*C[0,0]))
        cov=C**-1
        sd=[mp.sqrt(cov[i,i]) for i in range(k)]
        R=mp.matrix([[cov[i,j]/(sd[i]*sd[j]) for j in range(k)] for i in range(k)])
        if k==2:
            P=mp.mpf(1)/4+mp.asin(R[0,1])/(2*mp.pi)
        elif k==3:
            P=mp.mpf(1)/8+sum(mp.asin(R[i,j]) for i,j in ((0,1),(0,2),(1,2)))/(4*mp.pi)
        elif k==4:
            P=p4(R)
        elif k==5:
            return mp.pi**(mp.mpf(5)/2)/ (30*mp.sqrt(3))
        else:
            raise AssertionError("unsupported face dimension")
        return (2*mp.pi)**(mp.mpf(k)/2)/mp.sqrt(det)*P
    @lru_cache(None)
    def moment(J, alpha):
        if not J: return mp.mpf(1)
        if sum(alpha)==0: return base(J)
        j=next(i for i,a in enumerate(alpha) if a>0)
        beta=list(alpha); beta[j]-=1
        inv=Cmat(J)**-1
        rhs=[]
        for i in range(len(J)):
            if beta[i]>0:
                gamma=beta.copy(); gamma[i]-=1
                value=beta[i]*moment(J,tuple(gamma))
            else:
                value=moment(J[:i]+J[i+1:],tuple(beta[:i]+beta[i+1:]))
            rhs.append(value)
        return sum(inv[j,i]*rhs[i] for i in range(len(J)))
    return base,moment

def compute(dps=50):
    base,moment=make_engine(dps)
    basis=gap_basis()
    pref=2*mp.sqrt(3)/(3003*mp.mpf(10)**5*mp.pi**(mp.mpf(5)/2))
    G=mp.matrix(126,126)
    for i,a in enumerate(basis):
        for j,b in enumerate(basis):
            gamma=tuple(x+y for x,y in zip(a,b))
            G[i,j]=pref*moment(tuple(range(5)),gamma)
    records=orbit_records()
    t=[int(row["degree_coordinate"]) for row in records]
    if len(t)!=126: raise AssertionError("Chow vector ordering mismatch")
    c=mp.lu_solve(G,mp.matrix(t))
    residual=mp.norm(G*c-mp.matrix(t))
    return basis,records,G,t,c,residual,base,moment

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--dps",type=int,default=50)
    parser.add_argument("--csv",type=Path,default=Path("data/q6_ahk_degree5_riesz_numeric.csv"))
    parser.add_argument("--json",type=Path,default=Path("data/q6_ahk_degree5_riesz_numeric.json"))
    args=parser.parse_args()
    basis,records,G,t,c,residual,base,moment=compute(args.dps)
    args.csv.parent.mkdir(parents=True,exist_ok=True)
    with args.csv.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["index","exponents","block_sizes","orbit_size","chow_coordinate","riesz_coefficient_numeric"])
        for i,(r,v) in enumerate(zip(records,c)):
            w.writerow([i+1,":".join(map(str,r["exponents"])),":".join(map(str,r["block_sizes"])),
                        r["orbit_size"],t[i],mp.nstr(v,args.dps)])
    payload={"status":"NUMERIC_UNCERTIFIED","precision_decimal_digits":args.dps,
      "basis_dimension":126,"distinct_degree_ten_moments":1001,
      "face_base_integrals":{"exact_closed_form_dimensions":[1,2,3,5],
        "dimension_four":"Plackett one-dimensional representation evaluated by mpmath.quad",
        "interval_certified":False},
      "recurrence":"integration by parts on every coordinate face; equation (4.1) in Q6_AHK_D5_BERGMAN_GRAM.md",
      "gram_condition_number_numeric":mp.nstr(mp.norm(G)*mp.norm(G**-1),12),
      "linear_system_residual_numeric":mp.nstr(residual,args.dps),
      "riesz_coefficients_certified":False,
      "warning":"mpmath quadrature and linear solve are high precision floating-point calculations, not rigorous interval arithmetic.",
      "csv":str(args.csv)}
    args.json.write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(payload,indent=2))
if __name__=="__main__": main()
