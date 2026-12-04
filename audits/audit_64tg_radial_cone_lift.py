"""Radial-cone extension of the 64-TG vertex map along the Gray Jitterbug path."""
"""Radial-cone extension of the 64-TG vertex map along the Gray Jitterbug path.

This candidate is tested independently from the graph-harmonic extension.
"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path: sys.path.insert(0,str(ROOT))
from audits.jitterbug_gray_kinematics import cuboctahedron, rigid_triangles, tetrahedral_group, orbit_data, jitterbug_path, configs
from audits.audit_64tg_gray_harmonic_lift import _build_extension, _simplex_audit_set, _tet_det

DATA=ROOT/"data"/"64tg_fcc_coordinates.json"


def surface_triangles(V0,tris):
    faces=[tuple(int(i) for i in ids) for ids in tris.values()]
    for axis in range(3):
        other=[k for k in range(3) if k!=axis]
        for sign in (-1.0,1.0):
            ids=[i for i,p in enumerate(V0) if abs(p[axis]-sign/np.sqrt(2.0))<1e-10]
            if len(ids)!=4: raise AssertionError("square face must have four vertices")
            ids.sort(key=lambda i:np.arctan2(V0[i,other[1]],V0[i,other[0]]))
            faces.extend(((ids[0],ids[1],ids[2]),(ids[0],ids[2],ids[3])))
    if len(faces)!=20: raise AssertionError("expected 20 cuboctahedron boundary triangles")
    return faces

def simplex_metrics(positions,X,edge_ids,simplices,base_dets):
    ratios=[]; min_sigma=float("inf")
    for k,(_,ids) in enumerate(simplices):
        p=positions[ids]; ratios.append(_tet_det(p)/base_dets[k])
        Xm=np.column_stack((X[ids[1]]-X[ids[0]],X[ids[2]]-X[ids[0]],X[ids[3]]-X[ids[0]]))
        Ym=np.column_stack((p[1]-p[0],p[2]-p[0],p[3]-p[0]))
        min_sigma=min(min_sigma,float(np.linalg.svd(Ym@np.linalg.inv(Xm),compute_uv=False)[-1]))
    er=[float(np.linalg.norm(positions[i]-positions[j])/np.linalg.norm(X[i]-X[j])) for i,j in edge_ids]
    return float(min(ratios)),min_sigma,min(er),max(er)

def barycentric(point, tri):
    a,b,c=tri; e1=b-a; e2=c-a; v=point-a
    G=np.array([[e1@e1,e1@e2],[e1@e2,e2@e2]])
    uv=np.linalg.solve(G,np.array([e1@v,e2@v]))
    weights=np.array([1-uv.sum(),uv[0],uv[1]])
    residual=float(np.linalg.norm(a+uv[0]*e1+uv[1]*e2-point))
    return weights,residual

def radial_map(X,vertices_n,W,V0,surface_faces):
    out=np.empty_like(X); max_res=0.0
    for i,n in enumerate(vertices_n):
        # The eight cube corners lie outside the cuboctahedron and are pinned.
        if all(abs(int(z))==2 for z in n):
            out[i]=X[i]; continue
        x=X[i]; m=float(np.max(np.abs(x))); ell=float(np.sum(np.abs(x)))
        if m<1e-14 or ell<1e-14:
            out[i]=x; continue
        scale=min((1/np.sqrt(2))/m,np.sqrt(2)/ell)
        p=scale*x; hit=None
        for ids in surface_faces:
            weights,res=barycentric(p,V0[list(ids)])
            if res<2e-8 and np.min(weights)>=-2e-8 and np.max(weights)<=1+2e-8:
                hit=(ids,weights,res); break
        if hit is None: raise AssertionError(f"radial projection missed surface for vertex {i}, n={n}")
        ids,weights,res=hit; max_res=max(max_res,res)
        out[i]=(weights@W[list(ids)])/scale
    return out,max_res

def audit(ds=0.03):
    data=json.loads(DATA.read_text(encoding="utf-8"))
    X,anchors,interior,edge_ids,extension,anchor_to_gray,simplices,base_dets=_build_extension(data)
    V0=cuboctahedron(); T=tetrahedral_group(); A,Qs=orbit_data(V0,T)
    path=jitterbug_path(V0,A,Qs,ds=ds); W=configs(path,A)
    tris=rigid_triangles(V0); surface_faces=surface_triangles(V0,tris)
    anchor_error=float(np.max(np.min(np.linalg.norm(X[anchors,None,:]-V0[None,:,:],axis=2),axis=1)))
    frames=[]; first_bad=None; min_ratio_global=float("inf"); min_edge=float("inf"); max_edge=0.0
    max_lookup=0.0; initial_error=None
    for k,joints in enumerate(W):
        pos,lookup=radial_map(X,data["vertices_n"],joints,V0,surface_faces)
        max_lookup=max(max_lookup,lookup)
        if k==0: initial_error=float(np.max(np.linalg.norm(pos-X,axis=1)))
        vmin,smin,emin,emax=simplex_metrics(pos,X,edge_ids,simplices,base_dets)
        min_ratio_global=min(min_ratio_global,vmin); min_edge=min(min_edge,emin); max_edge=max(max_edge,emax)
        if first_bad is None and vmin<=1e-8: first_bad=k
        arc=float(np.sum(np.linalg.norm(np.diff(path[:k+1],axis=0),axis=1)))
        total=float(np.sum(np.linalg.norm(np.diff(path,axis=0),axis=1)))
        frames.append({"frame":k,"normalized_pseudo_arclength":0 if total==0 else arc/total,
            "min_oriented_simplex_volume_ratio":vmin,"min_deformation_singular_value":smin,
            "min_fcc_edge_length_ratio":emin,"max_fcc_edge_length_ratio":emax})
    status="ORIENTATION_PRESERVED_ON_SAMPLED_PATH" if first_bad is None else "CELL_DEGENERATION_OR_FOLD_DETECTED"
    return {"status":status,"map":"F_t(r p)=r f_t(p) on the cuboctahedron star; eight outer cube corners fixed",
        "surface_triangulation":"8 triangular panels plus 2-triangle splits of each of 6 square faces (20 triangles)",
        "counts":{"vertices_mapped":len(X),"driven_cuboctahedron_vertices":len(anchors),
          "radially_extended_vertices":len(interior),"stored_tetrahedra_checked":64,
          "octahedra_checked":14,"square_pyramids_checked":24,
          "orientation_test_simplices":len(simplices),"path_frames":len(W)},
        "boundary_match_max_error":anchor_error,"initial_identity_error":initial_error,
        "max_radial_boundary_lookup_residual":max_lookup,
        "min_oriented_simplex_volume_ratio_over_path":min_ratio_global,
        "first_degenerate_or_flipped_frame":first_bad,
        "min_fcc_edge_length_ratio_over_path":min_edge,"max_fcc_edge_length_ratio_over_path":max_edge,
        "frames":frames,
        "epistemic_status":{"12-point_reference_congruence":"EXACT",
          "63-vertex_radial_extension":"EXPLICITLY_DEFINED",
          "local_orientation":"NUMERICALLY_AUDITED_ON_SAMPLED_PATH",
          "global_non_self_intersection":"NOT_TESTED",
          "isometry_or_physical_elasticity":"NOT_CLAIMED",
          "outer_cube_corners":"PINNED_BOUNDARY_CONDITION",
          "M_T_identification":"NOT_ASSUMED; Stachel M_T is a separate branch"}}

def main():
    p=argparse.ArgumentParser(); p.add_argument("--ds",type=float,default=0.03); p.add_argument("--output",type=Path)
    a=p.parse_args(); r=audit(a.ds); s=json.dumps(r,indent=2); print(s)
    if a.output: a.output.write_text(s+"\n",encoding="utf-8")
    if r["counts"]["vertices_mapped"]!=63: raise SystemExit("incomplete 64-TG map")
if __name__=="__main__": main()
