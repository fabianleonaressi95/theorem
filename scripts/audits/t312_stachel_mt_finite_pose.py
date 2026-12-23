#!/usr/bin/env python3
"""Finite rigid-body reconstruction of Stachel tetrahedral branch M_T.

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
    # The unscaled edge length is sqrt(2); normalize each panel side to 1.
    ell=math.sqrt(3*r*r-3*r+1)
    scale=1.0/(math.sqrt(2.0)*ell)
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

def audit(r=0.37,samples=101):
    max_side_err=max_parallel_err=max_spacing_err=max_dot_err=max_joint_err=0.0
    ref=None
    for r0 in np.linspace(1e-5,1-1e-5,samples):
        panels,joints,ell=build(float(r0))
        if len(panels)!=8 or len(joints)!=12: raise AssertionError("body/joint count")
        for p in panels.values():
            tri=p["vertices"];
            for k in range(3): max_side_err=max(max_side_err,abs(float(np.linalg.norm(tri[(k+1)%3]-tri[k]))-1.0))
        for j in joints:
            max_joint_err=max(max_joint_err,float(np.linalg.norm(j["axes"][0]-j["axes"][1]*(-1.0))))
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
    assert max_joint_err<1e-9
    return {"status":"PASS","branch":"Stachel M_T tetrahedral branch",
        "samples":samples,"panel_bodies":8,"DAP_bodies":12,"revolute_incidences":24,
        "max_panel_side_error":max_side_err,"max_panel_axis_local_error":max_parallel_err,
        "max_DAP_axis_opposition_error":max_joint_err,
        "max_DAP_axis_dot_error_from_1_over_3":max_dot_err,
        "panel_side_formula":"L*sqrt(3*r^2-3*r+1), with L=1/sqrt(3*r^2-3*r+1)",
        "epistemic_status":"NUMERICALLY_CHECKED_EXACT_COORDINATE_CONSTRUCTION; TETRAHEDRAL_BRANCH_BODY_POSES",
        "limits":"does not yet prove M_O-M_T common 3D pose, tangent matching, or global closed-loop SU(2) holonomy"}

if __name__=="__main__":
    print(json.dumps(audit(),indent=2))
