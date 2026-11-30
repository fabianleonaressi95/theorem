#!/usr/bin/env python3
"""Archive-backed SE(3) cubical Bianchi audit for the Q6 carrier coframe."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
from scripts.audit_q6_archived_carrier_coframe import (
    build_edge_lookup, q6_coordinate_squares, radial_frame, cycle_torsion
)
from scripts.audit_q6_se3_cartan_bianchi import (
    IDENTITY, se3_mul, se3_inv, se3_distance, q6_cubes,
    face_holonomy, random_se3_gauge
)
try:
    from scripts.audit_q6_archived_carrier_coframe import (
        build_edge_lookup, q6_coordinate_squares, radial_frame, cycle_torsion
    )
    from scripts.audit_q6_se3_cartan_bianchi import (
        IDENTITY, se3_mul, se3_inv, se3_distance, q6_cubes,
        face_holonomy, random_se3_gauge
    )
except ModuleNotFoundError:
    from audit_q6_archived_carrier_coframe import (
        build_edge_lookup, q6_coordinate_squares, radial_frame, cycle_torsion
    )
    from audit_q6_se3_cartan_bianchi import (
        IDENTITY, se3_mul, se3_inv, se3_distance, q6_cubes,
        face_holonomy, random_se3_gauge
    )

TOL=1e-10
GAUGE_SEED=20261129

def build_archived_links(fibre_path,embedding_path):
    with np.load(fibre_path,allow_pickle=False) as fz, np.load(embedding_path,allow_pickle=False) as ez:
        edges=np.asarray(fz["edges"],dtype=int)
        normals=np.asarray(fz["normals"],dtype=float)
        r_stored=np.asarray(fz["R_SO3"],dtype=float)
        points=np.asarray(ez["X_Oh_reconstructed"],dtype=float)
        states=np.asarray(ez["Q6_states"],dtype=int)
    if edges.shape!=(192,3) or normals.shape!=(64,3) or r_stored.shape!=(192,3,3) or points.shape!=(64,3):
        raise ValueError("Unexpected archived Q6 array shapes")
    expected=np.array([[(g>>(5-j))&1 for j in range(6)] for g in range(64)],dtype=int)
    if states.shape!=(64,6) or not np.array_equal(states,expected):
        raise ValueError("Q6 state labels do not match canonical bit ordering")
    for g0,h0,d0 in edges:
        g,h,d=int(g0),int(h0),int(d0)
        if d not in range(6) or h!=(g^(1<<d)):
            raise ValueError(f"Bad archived edge metadata {(g,h,d)}")
    lookup=build_edge_lookup(edges)
    squares=q6_coordinate_squares(edges,lookup)
    frames=np.asarray([radial_frame(x) for x in points])
    local_R=np.asarray([frames[int(h)].T@r_stored[k]@frames[int(g)]
                        for k,(g,h,_) in enumerate(edges)])
    local_E=np.asarray([
        .5*(frames[int(g)].T@(points[int(h)]-points[int(g)])
            +local_R[k].T@frames[int(h)].T@(points[int(h)]-points[int(g)]))
        for k,(g,h,_) in enumerate(edges)])
    links={}
    for k,(g0,h0,_) in enumerate(edges):
        g,h=int(g0),int(h0)
        L=(local_R[k],local_R[k]@local_E[k])
        links[(g,h)]=L
        links[(h,g)]=se3_inv(L)
    return points,edges,lookup,squares,frames,local_R,local_E,links

def cube_face_sequence(links,base,axes):
    a,b,c=axes
    perms=[(a,b,c),(b,a,c),(b,c,a),(c,b,a),(c,a,b),(a,c,b),(a,b,c)]
    seq=[]
    for p,q in zip(perms[:-1],perms[1:]):
        swap=next(k for k in range(2) if p[k]!=q[k])
        prefix=p[:swap]
        i,j=p[swap],p[swap+1]
        face_base=int(base)
        for axis in prefix: face_base|=1<<axis
        H=face_holonomy(links,face_base,i,j)
        P=IDENTITY
        current=int(base)
        for axis in prefix:
            nxt=current|(1<<axis)
            P=se3_mul(links[(current,nxt)],P)
            current=nxt
        seq.append(se3_mul(se3_mul(se3_inv(P),H),P))
    return seq

def translation_sector_residual(seq):
    # For H6...H1=I: tau6 + R5 tau5 + ... + R5 R4 R3 R2 R1 tau1 = 0.
    rotations=[H[0] for H in seq]
    taus=[H[0].T@H[1] for H in seq]
    acc=taus[5].copy()
    prefix=rotations[4].copy()
    for idx in range(4,-1,-1):
        acc+=prefix@taus[idx]
        if idx>0: prefix=prefix@rotations[idx-1]
    return float(np.linalg.norm(acc))

def face_cycle_axes(cycle):
    base,v1,_,v3=map(int,cycle)
    return base,(v1^base).bit_length()-1,(v3^base).bit_length()-1

def run(fibre_path,embedding_path,output_path):
    points,edges,lookup,squares,frames,R,E,links=build_archived_links(fibre_path,embedding_path)
    closure_match=0.0
    closure_norms=[]
    for cycle in squares:
        base,i,j=face_cycle_axes(cycle)
        H=face_holonomy(links,base,i,j)
        tau=H[0].T@H[1]
        T=cycle_torsion(cycle,points,frames,R,edges,lookup)
        closure_match=max(closure_match,float(np.linalg.norm(tau-T)))
        closure_norms.append(float(np.linalg.norm(tau)))
    cubes=q6_cubes()
    bianchi_rot=[]; bianchi_trans=[]; translation_sector=[]
    for base,axes in cubes:
        seq=cube_face_sequence(links,base,axes)
        product=IDENTITY
        for H in seq: product=se3_mul(H,product)
        dr,dt=se3_distance(product,IDENTITY)
        bianchi_rot.append(dr); bianchi_trans.append(dt)
        translation_sector.append(translation_sector_residual(seq))
    gauges=random_se3_gauge(GAUGE_SEED)
    changed={(g,h):se3_mul(se3_mul(gauges[h],link),se3_inv(gauges[g]))
             for (g,h),link in links.items()}
    face_rot_cov=[]; face_trans_cov=[]
    for cycle in squares:
        base,i,j=face_cycle_axes(cycle)
        H=face_holonomy(links,base,i,j)
        Hp=face_holonomy(changed,base,i,j)
        expected=se3_mul(se3_mul(gauges[base],H),se3_inv(gauges[base]))
        dr,dt=se3_distance(Hp,expected)
        face_rot_cov.append(dr); face_trans_cov.append(dt)
    gauge_cube_rot=[]; gauge_cube_trans=[]; gauge_translation_sector=[]
    for base,axes in cubes:
        seq=cube_face_sequence(changed,base,axes)
        product=IDENTITY
        for H in seq: product=se3_mul(H,product)
        dr,dt=se3_distance(product,IDENTITY)
        gauge_cube_rot.append(dr); gauge_cube_trans.append(dt)
        gauge_translation_sector.append(translation_sector_residual(seq))
    residuals={
        "affine_face_closure_vs_archived_path_sum_max":closure_match,
        "cube_bianchi_rotation_max":max(bianchi_rot),
        "cube_bianchi_translation_max":max(bianchi_trans),
        "translation_sector_ordered_sum_max":max(translation_sector),
        "face_holonomy_gauge_rotation_max":max(face_rot_cov),
        "face_holonomy_gauge_translation_max":max(face_trans_cov),
        "gauge_transformed_cube_rotation_max":max(gauge_cube_rot),
        "gauge_transformed_cube_translation_max":max(gauge_cube_trans),
        "gauge_transformed_translation_sector_max":max(gauge_translation_sector)}
    failures={k:v for k,v in residuals.items() if v>TOL}
    report={
      "title":"Archive-backed Q6 coframe and SE(3) cubical Bianchi audit",
      "classification":{
        "archived_A13_link_alignment":"numerically_verified_by_companion_audit",
        "affine_face_translation_vs_coframe_path_sum":"numerically_verified",
        "160_cube_SE3_Bianchi":"numerically_verified",
        "translation_sector_ordered_identity":"numerically_verified",
        "full_SE3_gauge_covariance":"numerically_verified",
        "continuum_Cartan_torsion_Bianchi":"open",
        "deWit_Nye_Burgers_identification":"open"},
      "carrier":{"vertices":64,"edges":192,"square_faces":len(squares),"elementary_3_cubes":len(cubes)},
      "affine_link":{
        "group":"SE(3)=SO(3) semidirect R^3",
        "encoding":"G_gh=(Rloc_gh, Rloc_gh E_gh)",
        "face_closure":"tau_p=H_p^-1 t_p=R_p^T t_p",
        "mean_face_closure_norm":float(np.mean(closure_norms)),
        "max_face_closure_norm":float(np.max(closure_norms))},
      "translation_sector_identity":{
        "ordered_product":"H_6 H_5 H_4 H_3 H_2 H_1 = I",
        "expanded_translation":"t_6 + R_6 t_5 + R_6 R_5 t_4 + ... + R_6 R_5 R_4 R_3 R_2 t_1 = 0",
        "closure_vector_form":"tau_6 + R_5 tau_5 + R_5 R_4 tau_4 + ... + R_5 R_4 R_3 R_2 R_1 tau_1 = 0",
        "qualification":"Exact translation component of the finite affine group Bianchi identity; not by itself the continuum Cartan identity D_omega T=R wedge e."},
      "residuals":residuals,
      "samples":{"cubes":len(cubes),"faces":len(squares),"full_SE3_vertex_gauges":64},
      "gauge_seed":GAUGE_SEED,"tolerance":TOL,"failures":failures,
      "provenance":{
        "fibre_archive":str(fibre_path),"embedding_archive":str(embedding_path),
        "companion_archived_coframe_run":46411114538,
        "companion_archived_coframe_run_url":"https://github.com/fabianleonaressi95/theorem/actions/runs/46411114538"},
      "limitations":[
        "The identity is an exact finite lattice groupoid consistency relation.",
        "The translational face holonomy is an affine closure observable and only a candidate discrete torsion diagnostic.",
        "No refinement/convergence theorem, continuum Cartan torsion Bianchi equation, physical field equation, or Burgers interpretation is established."]}
    output_path.parent.mkdir(parents=True,exist_ok=True)
    output_path.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print(json.dumps(report,indent=2,sort_keys=True))
    if failures: raise AssertionError(f"Archive-backed Q6 SE(3) audit failed: {failures}")
    return report

def main():
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--fibre",type=Path,default=Path("data/psu_fibre_connection_matrices.npz"))
    parser.add_argument("--embedding",type=Path,default=Path("data/RGS_PSU_all_matrices.npz"))
    parser.add_argument("--out",type=Path,default=Path("audits/Q6_ARCHIVED_COFRAME_SE3_BIANCHI_2026-11-30.json"))
    args=parser.parse_args()
    run(args.fibre,args.embedding,args.out)

if __name__=="__main__":
    main()
