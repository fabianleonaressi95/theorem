#!/usr/bin/env python3
"""GEOM-NARESSI-06AC: directional derivative of the full T386.5 operator."""
import json, math, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/"scripts/audits/q6_b7_bgtd_connection_spectrum.py"
EPS_LIST=[2e-4,1e-4,5e-5,2.5e-5,1.25e-5]
def build(g,tau):
    src=BASE.read_text(encoding="utf-8")
    old="""verts = {0: np.array([0., 0., 1.]), 1: np.array([0., 0., -1.])}
for i in range(N):
    t = TAU * i / N
    verts[2+i] = np.array([math.cos(t), math.sin(t), 0.])"""
    new="""g = np.array([float(x) for x in sys.argv[1:4]])
tau = float(sys.argv[4])
b = math.sin(2.0*math.pi/7.0)**2/9.0
c = 1.0/9.0
a = 2.0*math.cos(math.pi/7.0)**2/9.0
verts = {0: np.array([tau*a*g[0], tau*a*g[1], 1.]), 1: np.array([tau*a*g[0], tau*a*g[1], -1.])}
for i in range(N):
    t = TAU*i/N
    e = np.array([math.cos(t), math.sin(t), 0.])
    tangent = np.array([-math.sin(t), math.cos(t), 0.])
    verts[2+i] = e + tau*(b*np.dot(g,tangent)*tangent + c*g[2]*np.array([0.,0.,1.]))"""
    if old not in src: raise RuntimeError("T386.5 source vertex block changed; refusing stale instrumentation")
    src=src.replace("import math\nimport numpy as np","import math\nimport sys\nimport numpy as np").replace(old,new)
    needle='    "angles_radians": [float(x) for x in alpha],'
    if needle not in src: raise RuntimeError("T386.5 output schema changed")
    src=src.replace(needle,needle+'\n    "D0_matrix": D0.tolist(),\n    "D1_matrix": D1.tolist(),')
    with tempfile.TemporaryDirectory() as td:
        p=Path(td)/"instrumented_t3865.py"; p.write_text(src)
        raw=subprocess.check_output([sys.executable,str(p),*map(str,g),str(tau)],text=True)
    data=json.loads(raw)
    D0=np.asarray(data["D0_matrix"]); D1=np.asarray(data["D1_matrix"])
    Delta=D0@D0.T+D1.T@D1
    return data,0.5*(Delta+Delta.T)
def angle_diff(x,y): return math.atan2(math.sin(x-y),math.cos(x-y))
def group_slopes(evals,U,dDelta,tol=2e-7):
    groups=[]; start=0
    while start<len(evals):
        end=start+1
        while end<len(evals) and abs(evals[end]-evals[start])<tol: end+=1
        P=U[:,start:end]
        H=P.T@dDelta@P
        slopes=np.linalg.eigvalsh(0.5*(H+H.T))
        groups.append({"lambda":float(np.mean(evals[start:end])),"multiplicity":end-start,
                       "slopes":slopes.tolist(),"slope_min":float(slopes[0]),"slope_max":float(slopes[-1])})
        start=end
    return groups
def one_direction(g,eps):
    dm,mm=build(g,-eps); d0,m0=build(g,0.0); dp,mp=build(g,eps)
    dDelta=(mp-mm)/(2*EPS)
    asym=float(np.linalg.norm(dDelta-dDelta.T))
    evals,U=np.linalg.eigh(m0)
    groups=group_slopes(evals,U,dDelta)
    return {"D0_shape":list(np.asarray(d0["D0_matrix"]).shape),
            "D1_shape":list(np.asarray(d0["D1_matrix"]).shape),
            "delta_dot_frobenius":float(np.linalg.norm(dDelta)),
            "delta_dot_symmetry_residual":asym,
            "eigenvalue_derivative_groups":groups,
            "min_eigenvalue":float(evals[0]),
            "min_eigenvalue_directional_derivative":groups[0]["slope_min"],
            "epsilon":eps,
            "gauss_bonnet":[dm["gauss_bonnet_total_defect"],d0["gauss_bonnet_total_defect"],dp["gauss_bonnet_total_defect"]],
            "curvature_obstruction":[dm["curved_covariant_obstruction_frobenius"],d0["curved_covariant_obstruction_frobenius"],dp["curved_covariant_obstruction_frobenius"]]}
def main():
    directions={"x":[1,0,0],"y":[0,1,0],"z":[0,0,1],"xyz":[1,1,1]}
    results={}
    for name,g in directions.items():
        results[name]=[one_direction(g,eps) for eps in EPS_LIST]
    zero=one_direction([0,0,0],EPS_LIST[-1])
    assert zero["delta_dot_frobenius"]<1e-7
    for name,rows in results.items():
        for r in rows:
            assert r["D0_shape"]==[42,18] and r["D1_shape"]==[28,42]
            assert r["delta_dot_symmetry_residual"]<1e-7
            assert max(abs(x-4*math.pi) for x in r["gauss_bonnet"])<1e-8
    stability={}
    for name,rows in results.items():
        slopes=[r["min_eigenvalue_directional_derivative"] for r in rows]
        stability[name]={"slopes_by_epsilon":slopes,
                         "last_step_change":abs(slopes[-1]-slopes[-2]),
                         "relative_last_step_change":abs(slopes[-1]-slopes[-2])/max(abs(slopes[-1]),1e-12)}
    print(json.dumps({"audit":"GEOM-NARESSI-06AD","status":"NUMERIC_STEP_SIZE_STABILITY",
      "operator":"full T386.5 Delta1 including vertex-star transports",
      "epsilon_values":EPS_LIST,"zero_gradient_delta_dot_norm":zero["delta_dot_frobenius"],
      "stability":stability,"full_results":results},indent=2,sort_keys=True))
if __name__=="__main__": main()
