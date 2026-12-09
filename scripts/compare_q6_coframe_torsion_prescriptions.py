#!/usr/bin/env python3
"""Compare two finite coframe prescriptions on the same Q6 radial SO(3) links."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from scripts.audit_q6_discrete_cartan import (
    reconstruct_seed, spatial_coframes, build_discrete_cartan, q6_squares
)

TOL=1e-10
SEED=20261127
NGAUGE=1000
NAMB=100

def skew(w):
    x,y,z=map(float,w)
    return np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])

def random_rotation(rng):
    w=rng.normal(size=3); th=float(np.linalg.norm(w))
    if th<1e-14: return np.eye(3)
    W=skew(w)
    return np.eye(3)+np.sin(th)/th*W+(1.-np.cos(th))/th**2*(W@W)

def radial_frame(x):
    n=np.asarray(x,float)/np.linalg.norm(x)
    ref=np.array([0.,0.,1.])
    if abs(float(ref@n))>.9: ref=np.array([1.,0.,0.])
    e1=np.cross(ref,n); e1/=np.linalg.norm(e1)
    e2=np.cross(n,e1)
    return np.column_stack((e1,e2,n))

def summary(x):
    x=np.asarray(x,float)
    return {"min":float(x.min()),"mean":float(x.mean()),
            "rms":float(np.sqrt(np.mean(x*x))),
            "p95":float(np.quantile(x,.95)),"max":float(x.max()),
            "nonzero_count_gt_1e-10":int(np.count_nonzero(x>1e-10))}

def main():
    X,edges=reconstruct_seed()
    Esite=spatial_coframes(X)
    A=build_discrete_cartan(X,edges,Esite)
    squares=q6_squares()
    lookup={(int(g),int(h)):k for k,(g,h,_) in enumerate(edges)}
    F=np.asarray([radial_frame(x) for x in X])
    U=A["links"]
    R=np.asarray([F[int(h)].T@U[k]@F[int(g)]
                  for k,(g,h,_) in enumerate(edges)])
    E=np.asarray([.5*(F[int(g)].T@(X[int(h)]-X[int(g)])
                  +R[k].T@F[int(h)].T@(X[int(h)]-X[int(g)]))
                  for k,(g,h,_) in enumerate(edges)])

    def dr(a,b,RR):
        return RR[lookup[(a,b)]] if (a,b) in lookup else RR[lookup[(b,a)]].T
    def de(a,b,RR,EE):
        Rab=dr(a,b,RR)
        return .5*(F[a].T@(X[b]-X[a])+Rab.T@F[b].T@(X[b]-X[a]))
    def cycle(cyc,RR,EE):
        total=np.zeros(3); P=np.eye(3); vv=[int(v) for v in cyc]
        for a,b in zip(vv,vv[1:]+vv[:1]):
            total+=P.T@de(a,b,RR,EE)
            P=dr(a,b,RR)@P
        return total

    TB=np.asarray([cycle(c,R,E) for c in squares])
    TA=np.asarray(A["torsions"])
    na=np.linalg.norm(TA,axis=1); nb=np.linalg.norm(TB,axis=1)
    angles=np.asarray(A["curvature_angles"])
    TBamb=np.asarray([F[int(c[0])]@TB[k] for k,c in enumerate(squares)])
    cosine=np.sum(TA*TBamb,axis=1)/(np.linalg.norm(TA,axis=1)*np.linalg.norm(TBamb,axis=1))
    vdiff=np.linalg.norm(TA-TBamb,axis=1)

    reverse=bound=0.
    for k,(g0,h0,_) in enumerate(edges):
        g,h=int(g0),int(h0)
        reverse=max(reverse,float(np.linalg.norm(de(h,g,R,E)+R[k]@E[k])))
        ratio=float(np.linalg.norm(E[k])/np.linalg.norm(X[h]-X[g]))
        bound=max(bound,max(0.,ratio-1.))

    rng=np.random.default_rng(SEED); gauge_error=0.
    for _ in range(NGAUGE):
        S=np.asarray([random_rotation(rng) for _ in range(64)])
        Rg=np.asarray([S[int(h)]@R[k]@S[int(g)].T for k,(g,h,_) in enumerate(edges)])
        Eg=np.asarray([S[int(g)]@E[k] for k,(g,_,_) in enumerate(edges)])
        for k,cyc in enumerate(squares):
            total=np.zeros(3); P=np.eye(3); vv=[int(v) for v in cyc]
            for a,b in zip(vv,vv[1:]+vv[:1]):
                if (a,b) in lookup:
                    idx=lookup[(a,b)]; Rab=Rg[idx]; eab=Eg[idx]
                else:
                    idx=lookup[(b,a)]; Rab=Rg[idx].T; eab=-Rab.T@Eg[idx]
                total+=P.T@eab; P=Rab@P
            gauge_error=max(gauge_error,float(np.linalg.norm(total-S[int(cyc[0])]@TB[k])))

    ambient_error=0.
    for _ in range(NAMB):
        Q=random_rotation(rng); Xq=X@Q.T; Fq=np.asarray([Q@f for f in F])
        Uq=np.asarray([Q@u@Q.T for u in U])
        Rq=np.asarray([Fq[int(h)].T@Uq[k]@Fq[int(g)] for k,(g,h,_) in enumerate(edges)])
        Eq=np.asarray([.5*(Fq[int(g)].T@(Xq[int(h)]-Xq[int(g)])
                    +Rq[k].T@Fq[int(h)].T@(Xq[int(h)]-Xq[int(g)]))
                    for k,(g,h,_) in enumerate(edges)])
        ambient_error=max(ambient_error,float(np.linalg.norm(Rq-R)),float(np.linalg.norm(Eq-E)))

    report={
      "title":"Q6 comparison of site-SPD and radial chord-average coframes",
      "classification":{
        "carrier":"hash-checked 64-site RGS seed on exact Q6 incidence",
        "connection":"same shortest-radial SO(3) link family in both prescriptions",
        "coframe_A":"sitewise SPD covariance coframe theta_gh=E_g(X_h-X_g)",
        "coframe_B":"radial-frame symmetric chord average on each edge",
        "result":"finite numerical comparison; no constitutive selection",
        "continuum_Cartan_limit":"open","variational_selection":"open",
        "raw_A13_binary_replay":"not_performed_in_this_comparison"},
      "counts":{
        "vertices":64,"edges":192,"square_faces":len(squares),
        "faces_with_nonzero_curvature":int(np.count_nonzero(angles>1e-10)),
        "faces_with_nonzero_torsion_A":int(np.count_nonzero(na>1e-10)),
        "faces_with_nonzero_torsion_B":int(np.count_nonzero(nb>1e-10))},
      "torsion_norms":{
        "A_site_SPD":summary(na),"B_radial_chord_average":summary(nb)},
      "same_connection_curvature_angle_mean_rad":float(np.mean(angles)),
      "cross_comparison":{
        "norm_correlation":float(np.corrcoef(na,nb)[0,1]),
        "direction_cosine_after_common_ambient_frame_conversion":{
          "mean":float(np.mean(cosine)),"median":float(np.median(cosine)),
          "min":float(np.min(cosine))},
        "fraction_same_hemisphere":float(np.mean(cosine>0)),
        "vector_difference_norm":summary(vdiff),
        "mean_absolute_torsion_norm_difference":float(np.mean(np.abs(na-nb))),
        "max_absolute_torsion_norm_difference":float(np.max(np.abs(na-nb)))},
      "coframe_B_checks":{
        "direct_reverse_identity_max":reverse,"norm_bound_excess_max":bound,
        "local_SO3_gauge_covariance_max":gauge_error,
        "ambient_SO3_invariance_max":ambient_error,
        "gauge_samples":NGAUGE,"ambient_samples":NAMB,"seed":SEED,"tolerance":TOL},
      "interpretation":[
        "The two coframes share the same finite Q6 carrier and shortest-radial SO(3) connection but are not the same cochain.",
        "Their torsion magnitudes and vectors differ materially; the discrete torsion observable is prescription-dependent at this finite level.",
        "The radial chord-average construction is gauge covariant, but this does not select it as the physical coframe.",
        "The raw A13 binary arrays were not loaded; archive replay remains a separate verification gate.",
        "No continuum Cartan torsion, deWit-Nye density, Burgers vector, or field equation is inferred." ]}
    out=Path("audits/Q6_COFRAME_PRESCRIPTION_COMPARISON_2026-11-30.json")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print(json.dumps(report,indent=2,sort_keys=True))
    if max(reverse,bound,gauge_error,ambient_error)>TOL:
        raise AssertionError("Radial chord-average coframe checks failed")

if __name__=="__main__":
    main()
