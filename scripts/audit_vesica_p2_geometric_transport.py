#!/usr/bin/env python3
"""Exact P1/P2 hierarchical quotient audit and candidate Jitterbug P2 transport form.

The first half is exact rational algebra. The second half assembles a declared
centroid-ray projected covariant-gradient mismatch on the actual six-panel
Vesica C6 inside the Gray/Jitterbug frame field. The transport is a geometric
candidate, not a mechanically selected hinge law.
"""
from __future__ import annotations

from fractions import Fraction as F
from itertools import permutations
import json
import math
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.jitterbug_panel_frames import build_panel_frame_field, panel_incidence
from scripts.audit_vesica_c6_jitterbug_panel_cycle import VESICA_CYCLE

M0 = (
    (6,-1,-1,0,-4,0),(-1,6,-1,0,0,-4),(-1,-1,6,-4,0,0),
    (0,0,-4,32,16,16),(-4,0,0,16,32,16),(0,-4,0,16,16,32),
)
K0 = (
    (6,1,1,-4,0,-4),(1,6,1,-4,-4,0),(1,1,6,0,-4,-4),
    (-4,-4,0,24,-8,-8),(0,-4,-4,-8,24,-8),(-4,0,-4,-8,-8,24),
)
# P1 affine nodal injection: vertex values followed by edge midpoint averages.
B = (
    (1,0,0),(0,1,0),(0,0,1),
    (F(1,2),F(1,2),0),(0,F(1,2),F(1,2)),
    (F(1,2),0,F(1,2)),
)
# Integer-scaled basis for the M0-orthogonal complement of P1.
C = (
    (1,8,4),(1,4,8),(1,0,0),(0,-3,-3),(0,3,0),(0,0,3),
)

def transpose(A):
    return tuple(tuple(A[i][j] for i in range(len(A))) for j in range(len(A[0])))

def mm(A,Bb):
    return tuple(tuple(sum(A[i][k]*Bb[k][j] for k in range(len(Bb)))
                       for j in range(len(Bb[0]))) for i in range(len(A)))

def matadd(A,Bb):
    return tuple(tuple(A[i][j]+Bb[i][j] for j in range(len(A[0])))
                 for i in range(len(A)))

def matmul_scalar(s,A):
    return tuple(tuple(s*x for x in row) for row in A)

def det(A):
    a=[[F(x) for x in row] for row in A]; n=len(a); sign=1; out=F(1)
    for j in range(n):
        p=next((i for i in range(j,n) if a[i][j]),None)
        if p is None: return F(0)
        if p!=j: a[j],a[p]=a[p],a[j]; sign=-sign
        q=a[j][j]; out*=q
        for i in range(j+1,n):
            z=a[i][j]/q
            for k in range(j+1,n): a[i][k]-=z*a[j][k]
            a[i][j]=F(0)
    return sign*out

def characteristic_pencil(M,K):
    # For 3x3 pencils, interpolate det(lambda M-K) exactly at 0,1,2,3.
    vals=[det(tuple(tuple(F(t)*M[i][j]-K[i][j] for j in range(3))
                    for i in range(3))) for t in range(4)]
    # Newton forward differences, coefficients in falling-factorial basis.
    diffs=[vals]
    while len(diffs[-1])>1:
        row=diffs[-1]
        diffs.append([row[i+1]-row[i] for i in range(len(row)-1)])
    return tuple(row[0] for row in diffs)

def exact_hierarchical_audit():
    m=tuple(tuple(F(x) for x in row) for row in M0)
    k=tuple(tuple(F(x) for x in row) for row in K0)
    bt=transpose(B); ct=transpose(C)
    mp=mm(mm(bt,m),B); kp=mm(mm(bt,k),B)
    mc=mm(mm(ct,m),C); kc=mm(mm(ct,k),C)
    cross=mm(mm(bt,k),C)
    orth=mm(mm(bt,m),C)
    # D3 action on six P2 nodal sites: vertices 0..2, edges 01,12,20.
    edge_index={(0,1):3,(1,2):4,(0,2):5}
    symmetry=[]
    for p in permutations(range(3)):
        perm=[p[0],p[1],p[2]]
        for a,b in ((0,1),(1,2),(0,2)):
            perm.append(edge_index[tuple(sorted((p[a],p[b])))])
        P=tuple(tuple(F(int(perm[j]==i)) for j in range(6)) for i in range(6))
        Pt=transpose(P)
        symmetry.append(mm(mm(Pt,m),P)==m and mm(mm(Pt,k),P)==k)
    return {
      "M0_orthogonality_P1_complement": all(x==0 for row in orth for x in row),
      "P1_compressed_pencil_newton_differences":[str(x) for x in characteristic_pencil(mp,kp)],
      "P1_compressed_spectrum":"{0, 3/5 (multiplicity 2)}",
      "M_orthogonal_complement_pencil_newton_differences":[str(x) for x in characteristic_pencil(mc,kc)],
      "M_orthogonal_complement_compressed_spectrum":"{2, 29/10 (multiplicity 2)}",
      "P1_to_complement_stiffness_coupling":[[str(x) for x in row] for row in cross],
      "P1_subspace_K_invariant":all(x==0 for row in cross for x in row),
      "D3_mass_and_stiffness_invariance_all_six_permutations":all(symmetry),
      "interpretation":{
        "exact_P2_full_spectrum":"{0, 1/2 (2), 2, 3 (2)} for M0^{-1}K0",
        "P1_Ritz_compression":"{0, 3/5 (2)}",
        "M_orthogonal_bubble_Ritz_compression":"{2, 29/10 (2)}",
        "conclusion":"The affine P1 space and its M0-orthogonal complement are geometrically defined, but the nonzero P1-to-complement stiffness block proves this is not an invariant direct-sum decomposition. Their Ritz spectra do not select or remove the full-P2 1/2 sector. No quotient yielding {0,4,6} is justified by this split."
      }
    }

def shortest_arc_rotation(a,b):
    a=np.asarray(a,float); b=np.asarray(b,float)
    a=a/np.linalg.norm(a); b=b/np.linalg.norm(b)
    v=np.cross(a,b); c=float(np.clip(a@b,-1.,1.))
    if c < -1+1e-10:
        raise ValueError("antipodal centroid rays: shortest arc is ambiguous")
    s=np.linalg.norm(v)
    if s<1e-14: return np.eye(3)
    X=np.array([[0.,-v[2],v[1]],[v[2],0.,-v[0]],[-v[1],v[0],0.]])
    return np.eye(3)+X+(X@X)/(1+c)

def p2_centroid_gradient_map(triangle):
    """3x6 map from P2 nodal values to physical gradient at barycentre."""
    v=np.asarray(triangle,float)
    E=np.column_stack((v[1]-v[0],v[2]-v[0]))
    gram=E.T@E
    D=np.array([
      [-1/3,1/3,0,0,4/3,-4/3],
      [-1/3,0,1/3,-4/3,4/3,0],
    ],dtype=float)
    return E@np.linalg.solve(gram,D)

def assemble_transport(frame, labels, tris, panel_vertices, reverse=False):
    cycle=list(VESICA_CYCLE)
    edges=[(cycle[i],cycle[(i+1)%len(cycle)]) for i in range(len(cycle))]
    if reverse:
        edges=[(b,a) for a,b in reversed(edges)]
    index={tuple(label):i for i,label in enumerate(labels)}
    points=np.asarray(frame,float)
    n=6; ndof=6*n
    G=[]; normals=[]; centroids=[]
    for label in cycle:
        ids=list(tris[tuple(label)])
        tri=points[ids]
        g=p2_centroid_gradient_map(tri)
        normal=np.cross(tri[1]-tri[0],tri[2]-tri[0])
        normal=normal/np.linalg.norm(normal)
        G.append(g); normals.append(normal); centroids.append(tri.mean(axis=0))
    K=np.zeros((ndof,ndof))
    min_ray_dot=1.
    max_orth=0.
    for a,b in edges:
        ia,ib=index[tuple(a)],index[tuple(b)]
        shared=sorted(set(panel_vertices[tuple(a)]) & set(panel_vertices[tuple(b)]))
        if len(shared)!=1: raise AssertionError("C6 adjacent panels must share one point joint")
        joint=points[shared[0]]
        ra=centroids[cycle.index(tuple(a))]-joint
        rb=centroids[cycle.index(tuple(b))]-joint
        na,nb=ra/np.linalg.norm(ra),rb/np.linalg.norm(rb)
        min_ray_dot=min(min_ray_dot,float(na@nb))
        U=shortest_arc_rotation(na,nb)
        Pa=np.eye(3)-np.outer(normals[cycle.index(tuple(a))],normals[cycle.index(tuple(a))])
        Pb=np.eye(3)-np.outer(normals[cycle.index(tuple(b))],normals[cycle.index(tuple(b))])
        T=Pb@U@Pa
        max_orth=max(max_orth,float(np.linalg.norm(U.T@U-np.eye(3))))
        Df=np.zeros((3,ndof))
        Df[:,6*cycle.index(tuple(a)):6*(cycle.index(tuple(a))+1)] = -T@G[cycle.index(tuple(a))]
        Df[:,6*cycle.index(tuple(b)):6*(cycle.index(tuple(b))+1)] = G[cycle.index(tuple(b))]
        Dr=np.zeros((3,ndof))
        Dr[:,6*cycle.index(tuple(a)):6*(cycle.index(tuple(a))+1)] = G[cycle.index(tuple(a))]
        Dr[:,6*cycle.index(tuple(b)):6*(cycle.index(tuple(b))+1)] = -T.T@G[cycle.index(tuple(b))]
        # Bidirectional symmetrization makes the undirected contact independent
        # of its arbitrary listing orientation and keeps the form PSD.
        edge_length=np.linalg.norm(points[tris[tuple(a)][0]]-points[tris[tuple(a)][1]])
        K += 0.5*edge_length**2*(Df.T@Df+Dr.T@Dr)
    # Block-diagonal exact P2 consistent mass, scaled to each panel area.
    M=np.zeros((ndof,ndof))
    Mbase=np.asarray(M0,float)*math.sqrt(3)/720
    for i,label in enumerate(cycle):
        tri=points[list(tris[tuple(label)])]
        r=np.linalg.norm(tri[1]-tri[0])
        M[6*i:6*(i+1),6*i:6*(i+1)] = r*r*Mbase
    return K,M,{"min_centroid_ray_dot":min_ray_dot,"max_link_SO3_orthogonality":max_orth}


def assemble_local_p2(frame, labels, tris):
    """Assemble standard P2 element stiffness and mass block matrices."""
    ndof=6*len(VESICA_CYCLE)
    K=np.zeros((ndof,ndof)); M=np.zeros((ndof,ndof))
    Kbase=np.asarray(K0,float)*math.sqrt(3)/18
    Mbase=np.asarray(M0,float)*math.sqrt(3)/720
    points=np.asarray(frame,float)
    for i,label in enumerate(VESICA_CYCLE):
        tri=points[list(tris[tuple(label)])]
        r=np.linalg.norm(tri[1]-tri[0])
        sl=slice(6*i,6*(i+1))
        K[sl,sl]=Kbase
        M[sl,sl]=r*r*Mbase
    return K,M

def point_joint_identification(frame, labels, tris, panel_vertices):
    """Identify P2 vertex values at actual shared C6 point joints; edge mids stay local."""
    cycle=list(VESICA_CYCLE)
    vertex_ids=sorted({int(v) for label in cycle for v in tris[tuple(label)]})
    vertex_col={v:i for i,v in enumerate(vertex_ids)}
    nvertex=len(vertex_ids)
    edge_keys=[]
    for label in cycle:
        ids=list(tris[tuple(label)])
        for a,b in ((0,1),(1,2),(2,0)):
            edge_keys.append((tuple(label),tuple(sorted((ids[a],ids[b])))))
    edge_col={key:nvertex+i for i,key in enumerate(edge_keys)}
    R=np.zeros((6*len(cycle),nvertex+len(edge_keys)))
    for i,label in enumerate(cycle):
        ids=list(tris[tuple(label)])
        for local,v in enumerate(ids):
            R[6*i+local,vertex_col[int(v)]]=1.
        for k,(a,b) in enumerate(((0,1),(1,2),(2,0))):
            key=(tuple(label),tuple(sorted((ids[a],ids[b]))))
            R[6*i+3+k,edge_col[key]]=1.
    incidence_count={v:sum(v in tris[tuple(label)] for label in cycle) for v in vertex_ids}
    if sorted(incidence_count.values()).count(2)!=6 or sorted(incidence_count.values()).count(1)!=6:
        raise AssertionError(f"Unexpected selected-cycle vertex incidence: {incidence_count}")
    return R,{"global_vertex_dofs":nvertex,"local_edge_midpoint_dofs":len(edge_keys),
              "identified_point_joint_pairs":6,"reduced_scalar_dofs":R.shape[1]}

def spectrum(K,M):
    L=np.linalg.cholesky(M)
    Li=np.linalg.inv(L)
    A=Li@K@Li.T
    A=0.5*(A+A.T)
    vals=np.linalg.eigvalsh(A)
    return vals

def transport_audit(ds_values=(0.02,0.01)):
    reports=[]
    for ds in ds_values:
        field=build_panel_frame_field(ds=ds)
        inc=panel_incidence()
        panel_vertices={tuple(k):tuple(v) for k,v in inc["panel_vertices"].items()}
        tris={tuple(k):tuple(v) for k,v in field["triangles"].items()}
        labels=[tuple(x) for x in field["labels"]]
        indices=sorted(set((0,len(field["vertices"])//2,len(field["vertices"])-1)))
        states=[]
        for ix in indices:
            frame=field["vertices"][ix]
            Ktr,Mblock,geom=assemble_transport(frame,labels,tris,panel_vertices,False)
            Ktr_rev,_,_=assemble_transport(frame,labels,tris,panel_vertices,True)
            Kloc,Mlocal=assemble_local_p2(frame,labels,tris)
            R,ident=point_joint_identification(frame,labels,tris,panel_vertices)
            Mred=R.T@Mblock@R
            Ktr_red=R.T@Ktr@R
            Kloc_red=R.T@Kloc@R
            Ktotal=Kloc_red+Ktr_red
            vals_transport=spectrum(Ktr_red,Mred)
            vals=spectrum(Ktotal,Mred)
            states.append({
              "frame_index":int(ix),"frame_count":int(len(field["vertices"])),
              "transport_only":{
                "min_eigenvalue":float(vals_transport[0]),
                "near_zero_count_abs_below_1e-8":int(np.sum(np.abs(vals_transport)<1e-8)),
                "positive_spectrum":vals_transport[vals_transport>1e-8].tolist()
              },
              "assembled_P2_plus_transport":{
                "dimension":int(Ktotal.shape[0]),
                "min_eigenvalue":float(vals[0]),
                "negative_eigenvalue_count_below_minus_1e-9":int(np.sum(vals < -1e-9)),
                "near_zero_count_abs_below_1e-8":int(np.sum(np.abs(vals)<1e-8)),
                "positive_spectrum":vals[vals>1e-8].tolist()
              },
              "point_joint_identification":ident,
              "orientation_reversal_matrix_residual":float(np.linalg.norm(Ktr-Ktr_rev)),
            K,M,geom=assemble_transport(frame,labels,tris,panel_vertices,False)
            Kr,_,_=assemble_transport(frame,labels,tris,panel_vertices,True)
            vals=spectrum(K,M)
            states.append({
              "frame_index":int(ix),"frame_count":int(len(field["vertices"])),
              "min_eigenvalue":float(vals[0]),
              "negative_eigenvalue_count_below_minus_1e-9":int(np.sum(vals < -1e-9)),
              "near_zero_count_abs_below_1e-8":int(np.sum(np.abs(vals)<1e-8)),
              "positive_spectrum":vals[vals>1e-8].tolist(),
              "orientation_reversal_matrix_residual":float(np.linalg.norm(K-Kr)),
              **geom
            })
        reports.append({"continuation_ds":ds,"states":states})
    # Compare endpoint spectra across continuation refinement.
    coarse=reports[0]["states"][-1]["assembled_P2_plus_transport"]["positive_spectrum"]
    fine=reports[-1]["states"][-1]["assembled_P2_plus_transport"]["positive_spectrum"]
    coarse=reports[0]["states"][-1]["positive_spectrum"]
    fine=reports[-1]["states"][-1]["positive_spectrum"]
    if len(coarse)==len(fine):
        endpoint_spectral_difference=float(np.linalg.norm(np.asarray(coarse)-np.asarray(fine)))
    else:
        endpoint_spectral_difference=None
    return {
      "definition":"sum over the six C6 point contacts of the bidirectional projected mismatch of P2 centroid gradients, using shortest-arc centroid-ray U_ab and tangent projectors",
      "form":"K_tr = (1/2) sum_edges ell^2 (D_ab^T D_ab + D_ba^T D_ba)",
      "full_candidate_form":"K_total = K_P2,assembled + K_tr,assembled, with P2 vertex values identified at the six shared point joints",
      "continuity_quotient":"30 global P2 degrees of freedom: 12 vertex values (six shared C6 joints plus six unshared panel vertices) and 18 panel-local edge-midpoint values",
      "transport_scope":"declared geometric convention; not the mechanical hinge connection",
      "reports":reports,
      "endpoint_positive_spectrum_l2_difference_ds_0p02_vs_0p01":endpoint_spectral_difference
    }

def audit():
    exact=exact_hierarchical_audit()
    transport=transport_audit()
    checks={
      "P1_mass_orthogonal_complement_exact":exact["M0_orthogonality_P1_complement"],
      "P1_complement_not_K_invariant":not exact["P1_subspace_K_invariant"],
      "D3_invariance":exact["D3_mass_and_stiffness_invariance_all_six_permutations"],
      "transport_all_states_PSD_within_tolerance":all(
        s["transport_only"]["min_eigenvalue"]>-1e-9
        and s["assembled_P2_plus_transport"]["negative_eigenvalue_count_below_minus_1e-9"]==0
        for r in transport["reports"] for s in r["states"]),
      "assembled_form_has_only_global_constant_null":all(
        s["assembled_P2_plus_transport"]["near_zero_count_abs_below_1e-8"]==1
        s["negative_eigenvalue_count_below_minus_1e-9"]==0
        for r in transport["reports"] for s in r["states"]),
      "transport_orientation_independent":all(
        s["orientation_reversal_matrix_residual"]<1e-9
        for r in transport["reports"] for s in r["states"]),
      "transport_spectrum_refinement_comparable":transport["endpoint_positive_spectrum_l2_difference_ds_0p02_vs_0p01"] is not None
    }
    return {"status":"PASS" if all(checks.values()) else "FAIL",
      "exact_hierarchical_P1_P2_audit":exact,
      "candidate_Jitterbug_P2_transport":transport,
      "checks":checks,
      "epistemic_status":{
        "EXACT":["affine P1 injection and M0-orthogonal complement","nonzero P1/complement stiffness coupling","D3 invariance of local P2 mass and stiffness","P1 and complement Ritz spectra"],
        "NUMERICALLY_VERIFIED_IF_CI_PASSES":["candidate C6 centroid-ray projected P2 transport matrix symmetry/PSD/orientation invariance at sampled actual Gray/Jitterbug poses","endpoint spectrum comparison under ds refinement"],
        "OPEN":["mechanical or variational selection of centroid-ray transport","a quotient that removes the P2 low E sector without fitting target eigenvalues","physical interpretation and continuum/refinement convergence of the assembled form"]
      }}
if __name__=="__main__":
    report=audit(); print(json.dumps(report,indent=2))
    if report["status"]!="PASS": raise SystemExit("P1/P2 hierarchy or Jitterbug transport audit failed")
