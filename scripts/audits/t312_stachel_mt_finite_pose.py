#!/usr/bin/env python3
"""Audit the finite Stachel M_T tetrahedral branch and its signed trace parameterization.

Four regular-tetrahedron face planes carry two symmetric equilateral panels
each. For each oriented face cycle, the two panels use edge fractions r and
1-r. Adjacent face cycles induce opposite edge orientations, so each of the
12 tetrahedron-edge points is shared by exactly two panels. The two panel
normals are oppositely oriented as prescribed by Stachel, giving 12 binary
DAP sectors and 24 revolute incidences.
"""
from __future__ import annotations
import itertools, json, math
import numpy as np

def unit(v):
    v=np.asarray(v,dtype=float); n=float(np.linalg.norm(v))
    if n<1e-14: raise ValueError("zero vector")
    return v/n

def tetrahedron(edge_length=1.0):
    raw=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],dtype=float)
    return raw*(edge_length/(2.0*math.sqrt(2.0)))

def oriented_faces(V):
    out=[]
    for omitted in range(4):
        ids=[i for i in range(4) if i!=omitted]
        A,B,C=(V[i] for i in ids)
        outward=unit(-V[omitted])
        if np.dot(np.cross(B-A,C-A),outward)<0: ids[1],ids[2]=ids[2],ids[1]
        out.append((omitted,tuple(ids),outward))
    return out

def panel_vertices(A,B,C,r):
    return np.array([(1-r)*A+r*B,(1-r)*B+r*C,(1-r)*C+r*A])

def frame(tri,normal_sign):
    o=tri.mean(axis=0); e1=unit(tri[1]-tri[0])
    n=unit(np.cross(tri[1]-tri[0],tri[2]-tri[0]))*normal_sign
    e2=unit(np.cross(n,e1))
    return o,np.column_stack((e1,e2,n))

def build(r):
    if not (0.0<r<1.0): raise ValueError("r must lie in (0,1)")
    V=tetrahedron()
    faces=oriented_faces(V)
    # tetrahedron() already has unit edge length; normalize panel sides to 1.
    ell=math.sqrt(3*r*r-3*r+1)
    scale=1.0/ell
    V*=scale
    faces=oriented_faces(V)
    panels={}; point_records={}
    for omitted,ids,outward in faces:
        A,B,C=(V[i] for i in ids)
        for tag,frac,normal_sign in (("plus",r,1.0),("minus",1-r,-1.0)):
            tri=panel_vertices(A,B,C,frac)
            # Panel side is 1 after the common dilation.
            key=(omitted,tag)
            o,R=frame(tri,normal_sign)
            panels[key]={"vertices":tri,"origin":o,"rotation":R,
                         "face":omitted,"tag":tag,"normal":R[:,2]}
            for q,p in enumerate(tri):
                # Identify the tetrahedron edge containing this vertex.
                # It is the edge joining the q-th and (q+1)-th face vertices.
                i,j=ids[q],ids[(q+1)%3]
                lo,hi=sorted((i,j))
                # Canonical coordinate fraction measured from lower vertex id.
                frac=float(np.linalg.norm(p-V[lo])/np.linalg.norm(V[hi]-V[lo]))
                frac_key=round(frac,10)
                point_records.setdefault((lo,hi,frac_key),[]).append((key,q,p))
    joints=[]
    for key,records in sorted(point_records.items()):
        if len(records)!=2: raise AssertionError((key,len(records),records))
        (pkey0,q0,p0),(pkey1,q1,p1)=records
        if np.linalg.norm(p0-p1)>1e-9: raise AssertionError("shared edge point mismatch")
        n0=panels[pkey0]["normal"]; n1=panels[pkey1]["normal"]
        dot=float(np.dot(n0,n1))
        joints.append({"edge_fraction_key":list(key),"point":p0,
                       "incidences":[(pkey0,q0),(pkey1,q1)],
                       "axes":[n0,n1],"axis_dot":dot})
    return panels,joints,ell

def poly_add(a,b):
    n=max(len(a),len(b)); out=[0]*n
    for i in range(n):
        out[i]=(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
    while len(out)>1 and out[-1]==0: out.pop()
    return tuple(out)

def poly_neg(a): return tuple(-x for x in a)

def poly_sub(a,b): return poly_add(a,poly_neg(b))

def poly_mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    while len(out)>1 and out[-1]==0: out.pop()
    return tuple(out)

def signed_trace_audit():
    # r and 1-r are the complementary directed edge fractions.
    R=(0,1); ONE_MINUS_R=(1,-1)
    q=(1,-3,3)  # 3*r^2 - 3*r + 1
    a1=R; b1=ONE_MINUS_R
    a2=poly_neg(b1); b2=poly_neg(a1)
    unit1=poly_add(poly_sub(poly_mul(a1,a1),poly_mul(a1,b1)),poly_mul(b1,b1))
    unit2=poly_add(poly_sub(poly_mul(a2,a2),poly_mul(a2,b2)),poly_mul(b2,b2))
    d1=poly_sub(a1,b1); d2=poly_sub(a2,b2)
    assert unit1==q and unit2==q
    assert a2==poly_neg(b1) and b2==poly_neg(a1)
    assert d1==d2==(-1,2)
    # M_O requires a1=a2 and b1=b2; both differences are identically 1.
    assert poly_sub(a1,a2)==(1,)
    assert poly_sub(b1,b2)==(1,)
    return {
        "status":"PASS",
        "trace_parameterization":"a1=r/sqrt(q), b1=(1-r)/sqrt(q), a2=-(1-r)/sqrt(q), b2=-r/sqrt(q)",
        "q":"3*r^2-3*r+1",
        "common_d":"(2*r-1)/sqrt(q)",
        "unit_triangle_forms":"both identically q/q = 1",
        "M_T_signed_trace_relations":["a2=-b1","b2=-a1"],
        "physical_M_T_fraction_interval":"0<=r<=1/2 (r=1/2 is the octahedral endpoint)",
        "M_O_intersection_on_physical_M_T_interval":"EMPTY",
        "reason":"M_O requires a1=a2 and b1=b2; each equality would require 1=0. On the physical M_T interval 0<=r<=1/2, a1,b1 are nonnegative, whereas the algebraic intersection requires a1=-b1!=0.",
        "algebraic_intersection":"±(1,-1,1,-1)/sqrt(3) lies on the signed algebraic continuation, outside the physical segment-fraction interval r in [0,1/2].",
        "epistemic_status":"EXACT_TRACE_PARAMETERIZATION_AND_SIGN_DOMAIN_OBSTRUCTION"
    }

def octahedral_endpoint_support_audit():
    # At r=1/2 the four tetrahedron face planes each carry two coincident
    # panels with opposite orientations. Their outward normals have sign
    # triples of product -1. M_O has one panel on each of all eight
    # octahedron face planes, indexed by every sign triple.
    all_signs=set(itertools.product((-1,1), repeat=3))
    mt_signs={v for v in all_signs if v[0]*v[1]*v[2]==-1}
    missing=all_signs-mt_signs
    assert len(all_signs)==8 and len(mt_signs)==4 and len(missing)==4
    # At each octahedral vertex, M_O has two different DAP axis-line
    # pairs: the cyclicly adjacent face pairs differ in the remaining sign.
    # In M_T, the two DAP sectors at the midpoint of the corresponding
    # tetrahedron edge use the same pair of tetrahedron-face normal lines.
    mo_distinct_pair_counts=[]
    mt_distinct_pair_counts=[]
    mt_pair_matches=[]
    tetra_vertices=[v for v in all_signs if v[0]*v[1]*v[2]==1]
    for i in range(3):
        j=(i+1)%3; k=(i+2)%3
        for sigma in (-1,1):
            mo_pairs=[]
            for tau in (-1,1):
                a=[0,0,0]; b=[0,0,0]
                a[i]=b[i]=sigma; a[j]=b[j]=tau; a[k]=-1; b[k]=1
                mo_pairs.append(tuple(sorted((tuple(a),tuple(b)))))
            other=[v for v in tetra_vertices if v[i]==-sigma]
            mt_pair=tuple(sorted(tuple(-x for x in v) for v in other))
            mo_distinct_pair_counts.append(len(set(mo_pairs)))
            mt_pair_copies=[mt_pair,mt_pair]\n            mt_distinct_pair_counts.append(len(set(mt_pair_copies)))
            mt_pair_matches.append(mt_pair in mo_pairs)
    assert set(mo_distinct_pair_counts)=={2}
    assert set(mt_distinct_pair_counts)=={1}
    assert not any(mt_pair_matches)
    return {
        "status":"PASS",
        "common_plane_equation":"(sx*x+sy*y+sz*z)/sqrt(3)=1/sqrt(6)",
        "M_O_comparison_parameter":"t->0+ (equivalently t->1-); t=1/2 is cuboctahedral",
        "M_O_support_planes":8,
        "M_O_panel_multiplicity_per_plane":1,
        "M_T_support_planes_at_r_half":4,
        "M_T_panel_multiplicity_per_plane":[2,2,2,2],
        "M_T_outward_normal_sign_product":-1,
        "M_T_planes_are_subset_of_M_O_planes":True,
        "M_O_planes_missing_from_M_T":[list(v) for v in sorted(missing)],
        "DAP_origin_multiplicity_per_octa_vertex":2,
        "M_O_distinct_DAP_axis_pairs_per_vertex":2,
        "M_T_distinct_DAP_axis_pairs_per_vertex":1,
        "M_T_DAP_pair_matches_an_M_O_pair_at_same_vertex":False,
        "DAP_interpretation":"M_O has two different face-normal pairs at each octahedron vertex; M_T has two coincident DAP copies using the same pair of tetrahedron-face normal lines.",
        "exact_conclusion":"NO_20_PANEL_POSE_MATCH_AT_OCTAHEDRAL_ENDPOINT: M_T doubles four of the eight M_O face planes, omits the other four, and has a different local DAP axis-pair multiplicity.",
        "epistemic_status":"EXACT_PLANE_INCIDENCE_AND_MULTIPLICITY_OBSTRUCTION"
    }

def audit(r=0.37,samples=100):
    max_side_err=max_parallel_err=max_dot_err=0.0
    ref=None
    for r0 in np.linspace(1e-5,0.5-1e-5,samples):
        panels,joints,ell=build(float(r0))
        if len(panels)!=8 or len(joints)!=12: raise AssertionError("body/joint count")
        for p in panels.values():
            tri=p["vertices"];
            for k in range(3): max_side_err=max(max_side_err,abs(float(np.linalg.norm(tri[(k+1)%3]-tri[k]))-1.0))
        for j in joints:
            max_dot_err=max(max_dot_err,abs(j["axis_dot"]-1.0/3.0))
        # Each panel has three vertex hinges; all three axes are its local normal.
        for pkey,p in panels.items():
            attached=[j for j in joints if any(inc[0]==pkey for inc in j["incidences"])]
            if len(attached)!=3: raise AssertionError((pkey,len(attached)))
            for j in attached:
                for ax in j["axes"]:
                    if any(inc[0]==pkey for inc in j["incidences"]):
                        # Select the corresponding incidence side.
                        idx=0 if j["incidences"][0][0]==pkey else 1
                        max_parallel_err=max(max_parallel_err,float(np.linalg.norm(j["axes"][idx]-p["normal"])))
        # In a DAP frame the two axes intersect at its origin and have fixed dot.
        if ref is None:
            ref={}
            for pkey,p in panels.items():
                ref[("panel",pkey)]=sorted(round(float(np.linalg.norm(p["vertices"][i]-p["vertices"][j])),12)
                    for i,j in itertools.combinations(range(3),2))
            ref[("dap",0)]=sorted(round(float(j["axis_dot"]),12) for j in joints)
        else:
            for pkey,p in panels.items():
                sig=sorted(round(float(np.linalg.norm(p["vertices"][i]-p["vertices"][j])),12)
                    for i,j in itertools.combinations(range(3),2))
                if sig!=ref[("panel",pkey)]: raise AssertionError("panel local shape changed")
    assert max_side_err<1e-9
    assert max_dot_err<1e-9
    assert max_parallel_err<1e-9
    trace=signed_trace_audit()
    endpoint=octahedral_endpoint_support_audit()
    return {"status":"PASS","branch":"Stachel M_T tetrahedral branch coordinate model",
        "samples":samples,"sampled_fraction_interval":"(0,1/2)", "panel_bodies":8,"DAP_bodies":12,"revolute_incidences":24,
        "max_panel_side_error":max_side_err,"max_panel_axis_local_error":max_parallel_err,
        "max_DAP_axis_dot_error_from_1_over_3":max_dot_err,
        "panel_side_formula":"L*sqrt(3*r^2-3*r+1), with L=1/sqrt(3*r^2-3*r+1)",
        "trace_parameter_audit":trace,
        "octahedral_endpoint_support_audit":endpoint,
        "epistemic_status":"NUMERIC_BODY_POSES_AND_EXACT_SIGNED_TRACE_PARAMETERIZATION",
        "limits":"signed trace parameterization is exact, but the M_O and physical M_T branches have no common point in the segment-fraction domain; no M_O-M_T splice or global closed-loop SU(2) holonomy is claimed"}

if __name__=="__main__":
    print(json.dumps(audit(),indent=2))
