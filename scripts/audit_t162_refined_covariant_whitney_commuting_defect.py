#!/usr/bin/env python3
"""T162: covariant Whitney commuting-defect scaling on T159 refinements."""
from __future__ import annotations
import importlib.util
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss

ROOT = Path(__file__).resolve().parents[1]
def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

T157 = load_module("t162_t157", ROOT/"scripts/audit_t157_full_covariant_whitney_curvature.py")
T159 = load_module("t162_t159", ROOT/"scripts/audit_t159_curved_feec_refinement.py")
FACTORS = (1, 2, 3, 4)
STEPS = (1e-4, 5e-5)
ORDER = 3
PAIRS = ((0,1),(1,2),(2,0))


def q_rule(order):
    z,w=leggauss(order); z=(z+1)/2; w=w/2
    return [(np.asarray([1-u,u*(1-v),u*v]),2*u*wu*wv)
            for u,wu in zip(z,w) for v,wv in zip(z,w)]


def run_factor(factor):
    coarse=T157.geometry(T157.PSI_SG,False)
    (_,facets,polar,cycles,coarse_V,coarse_T,coarse_E,coarse_N,
     _,_,antipode,_)=coarse
    V,N,tris,edges,parents,parent_maps,keys,node_index=T159.refine_surface(
        coarse_V,coarse_N,coarse_T,factor
    )
    frames,fallback_count,min_projection=T159.make_atlas_frames(N)
    edge_index={e:i for i,e in enumerate(edges)}
    links=[]
    for i,j in edges:
        R=T157.minimal_rotation(N[i],N[j])
        T=frames[j].T@R@frames[i]
        links.append(complex(T[0,0],T[1,0]))
    links=np.asarray(links)

    def U(a,b):
        val=links[edge_index[tuple(sorted((a,b)))]]
        return val if a<b else np.conj(val)

    quadrature=q_rule(ORDER)
    results=[]
    for step in STEPS:
        total_area=0.0; l2sq=0.0; linf=0.0; tri_rms=[]
        for face,tri in enumerate(tris):
            p=V[list(tri)]
            E=np.column_stack((p[1]-p[0],p[2]-p[0]))
            Ginv=np.linalg.inv(E.T@E)
            grad1,grad2=E@Ginv[:,0],E@Ginv[:,1]
            gradlam=np.asarray([-grad1-grad2,grad1,grad2])
            area=np.sqrt(np.linalg.det(E.T@E))/2
            parent_tri=coarse_T[parents[face]]
            parent_map=parent_maps[face]
            local_l2=0.0; local_linf=0.0

            def qv(lam,a):
                parent_lam=lam@parent_map
                raw=parent_lam@coarse_N[list(parent_tri)]
                nx=raw/np.linalg.norm(raw)
                base=tri[0]; vertex=tri[a]
                R_xbase=T157.minimal_rotation(nx,N[base])
                R_vx=T157.minimal_rotation(N[vertex],nx)
                Q=frames[base].T@R_xbase@R_vx@frames[vertex]
                return complex(Q[0,0],Q[1,0])

            for lam,weight in quadrature:
                q=np.asarray([qv(lam,a) for a in range(3)])
                dq=np.zeros((3,2),dtype=complex)
                for direction in (1,2):
                    delta=np.zeros(3); delta[direction]=step; delta[0]=-step
                    qp=np.asarray([qv(lam+delta,a) for a in range(3)])
                    qm=np.asarray([qv(lam-delta,a) for a in range(3)])
                    dq[:,direction-1]=(qp-qm)/(2*step)
                gradq=dq[:,0,None]*grad1[None,:]+dq[:,1,None]*grad2[None,:]
                gradI0=q[:,None]*gradlam+lam[:,None]*gradq
                gradI1=np.zeros((3,3),dtype=complex)
                for a,b in PAIRS:
                    Uab=U(tri[a],tri[b])
                    wab=lam[a]*gradlam[b]-lam[b]*gradlam[a]
                    gradI1[b]+=q[b]*wab
                    gradI1[a]-=q[b]*Uab*wab
                C=gradI0-gradI1
                pn=float(np.linalg.norm(C))
                local_linf=max(local_linf,pn)
                local_l2+=pn**2*area*weight
            total_area+=area; l2sq+=local_l2
            tri_rms.append(float(np.sqrt(local_l2/area)))
            linf=max(linf,local_linf)
        results.append({
            "step":step,
            "commuting_defect_L2":float(np.sqrt(l2sq)),
            "surface_RMS":float(np.sqrt(l2sq/total_area)),
            "quadrature_Linf":linf,
            "max_triangle_RMS":float(max(tri_rms)),
            "min_triangle_RMS":float(min(tri_rms)),
        })
    return {
        "factor":factor,"counts":[len(V),len(edges),len(tris)],
        "vesica_axis_fallback_nodes":fallback_count,
        "minimum_frame_projection_norm":float(min_projection),
        "finite_difference_results":results,
        "relative_step_change":float(abs(results[1]["surface_RMS"]-results[0]["surface_RMS"])
            /max(results[1]["surface_RMS"],1e-30)),
    }


def build_report():
    meshes=[run_factor(m) for m in FACTORS]
    return {
        "geometry":"fixed T158 supergolden parent normal map",
        "normal_field":"T159 parent-barycentric restriction; not re-fitted on refined meshes",
        "connection":"T158 pullback sphere Levi-Civita connection and vertex-to-x-to-base path transport",
        "commutator":"d(sum_v lambda_v Q_v,T(x) u_v) - sum_(a,b) Q_b,T(x)(u_b-U_ab u_a) w_ab",
        "quadrature_order":ORDER,
        "meshes":meshes,
        "interpretation":"Finite-difference consistency-defect scaling on four nested meshes. This is diagnostic evidence only, not an analytic FEEC estimate.",
    }


def main():
    report=build_report()
    expected=[[32,90,60],[122,360,240],[272,810,540],[482,1440,960]]
    assert [r["counts"] for r in report["meshes"]]==expected
    for r in report["meshes"]:
        vals=[x["surface_RMS"] for x in r["finite_difference_results"]]
        assert all(np.isfinite(vals)) and min(vals)>1e-8
        assert r["relative_step_change"]<2e-3
    out=ROOT/"results/json/t162_refined_covariant_whitney_commuting_defect.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    main()
