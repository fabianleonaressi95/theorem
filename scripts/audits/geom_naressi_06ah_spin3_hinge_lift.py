#!/usr/bin/env python3
"""GEOM-NARESSI-06AH: geometric SO(3) hinge transport and Spin(3) lift on B7."""
import json, math
import numpy as np

N=7
verts={0:np.array([0.,0.,1.]),1:np.array([0.,0.,-1.])}
for i in range(N):
    t=2*math.pi*i/N
    verts[2+i]=np.array([math.cos(t),math.sin(t),0.])
faces=[]
for i in range(N):
    j=(i+1)%N
    faces.append((0,2+i,2+j))
for i in range(N):
    j=(i+1)%N
    faces.append((1,2+j,2+i))

def unit(x):
    n=np.linalg.norm(x)
    if n<1e-14: raise ValueError("degenerate vector")
    return x/n

normals=[]
for f in faces:
    p0,p1,p2=(verts[k] for k in f)
    normals.append(unit(np.cross(p1-p0,p2-p0)))

edges=[]
for i in range(N): edges.append((2+i,2+(i+1)%N,"e",i))
for i in range(N): edges.append((0,2+i,"a",i))
for i in range(N): edges.append((1,2+i,"b",i))

def boundary(f):
    return [(f[s],f[(s+1)%3]) for s in range(3)]

def skew(u):
    x,y,z=u
    return np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])

def qmul(p,q):
    a,b,c,d=p; e,f,g,h=q
    return np.array([a*e-b*f-c*g-d*h,
                     a*f+b*e+c*h-d*g,
                     a*g-b*h+c*e+d*f,
                     a*h+b*g-c*f+d*e])

def qinv(q):
    return np.array([q[0],-q[1],-q[2],-q[3]])/np.dot(q,q)

def qrot(q):
    q=q/np.linalg.norm(q)
    w,x,y,z=q
    return np.array([
      [1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],
      [2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],
      [2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])

records=[]
for u,v,typ,idx in edges:
    left=right=None
    for fi,f in enumerate(faces):
        bd=boundary(f)
        if (u,v) in bd: left=fi
        if (v,u) in bd: right=fi
    if left is None or right is None: raise RuntimeError("missing incident face")
    nr,nl=normals[right],normals[left]
    cross=np.cross(nr,nl); sn=np.linalg.norm(cross)
    dot=float(np.clip(np.dot(nr,nl),-1.,1.))
    theta=math.atan2(sn,dot)
    if sn<1e-13:
        if dot>0: axis=np.array([1.,0.,0.])
        else: raise RuntimeError("antipodal adjacent normals")
    else: axis=cross/sn
    K=skew(axis)
    G=np.eye(3)+math.sin(theta)*K+(1-math.cos(theta))*(K@K)
    q=np.concatenate(([math.cos(theta/2)],axis*math.sin(theta/2)))
    records.append(dict(edge=f"{typ}{idx}",left=left,right=right,G=G,q=q,theta=theta))

# Fundamental integral cycles from the 06Y convention, edge order e,a,b.
def unit_edge(k):
    z=np.zeros(21,dtype=int); z[k]=1; return z
E=[unit_edge(i) for i in range(7)]
A=[unit_edge(7+i) for i in range(7)]
BB=[unit_edge(14+i) for i in range(7)]
cycles=[sum(A)]
for i in range(1,7): cycles.append(BB[i]+E[i-1]+A[i]-E[i])
cycles.append(BB[0]+E[6]-sum(A[1:])-E[0])

# Directed dual edge is right-face -> left-face for coefficient +1.
cycle_hols=[]
for ci,cyc in enumerate(cycles):
    selected=[i for i,c in enumerate(cyc) if c]
    adj={}
    for ei in selected:
        r=records[ei]; sgn=int(cyc[ei])
        start,end=(r["right"],r["left"]) if sgn==1 else (r["left"],r["right"])
        adj.setdefault(start,[]).append((end,ei,sgn))
        adj.setdefault(end,[]).append((start,ei,-sgn))
    if any(len(v)!=2 for v in adj.values()):
        raise AssertionError(f"cycle {ci} is not a simple degree-two cycle")
    start=min(adj); cur=start; prev=None; qtot=np.array([1.,0.,0.,0.]); used=set()
    while True:
        choices=[x for x in adj[cur] if x[1] not in used]
        if not choices: break
        nxt,ei,sgn=choices[0]
        r=records[ei]
        qedge=r["q"] if sgn==1 else qinv(r["q"])
        qtot=qmul(qedge,qtot)
        qtot=qtot/np.linalg.norm(qtot)
        used.add(ei); prev,cur=cur,nxt
    if len(used)!=len(selected) or cur!=start:
        raise AssertionError(f"cycle {ci} traversal incomplete")
    cycle_hols.append({"cycle":ci,"edge_count":len(selected),
                       "quaternion":qtot.tolist(),
                       "scalar_angle":2*math.acos(float(np.clip(abs(qtot[0]),0,1)))})

rot_res=[]; lift_res=[]; unit_res=[]
for r in records:
    G,q=r["G"],r["q"]
    rot_res.append(np.linalg.norm(G.T@G-np.eye(3)))
    lift_res.append(np.linalg.norm(qrot(q)-G))
    unit_res.append(abs(np.dot(q,q)-1))
    if np.linalg.norm(G@normals[r["right"]]-normals[r["left"]])>1e-9:
        raise AssertionError("hinge rotation does not map right normal to left normal")

out={
 "audit":"GEOM-NARESSI-06AH",
 "construction":"minimal normal-to-normal hinge rotation, then Spin(3) quaternion lift",
 "face_count":len(faces),"dual_edge_count":len(records),
 "max_SO3_orthogonality_residual":float(max(rot_res)),
 "max_SO3_determinant_residual":float(max(abs(np.linalg.det(r["G"])-1) for r in records)),
 "max_normal_transport_residual":float(max(np.linalg.norm(r["G"]@normals[r["right"]]-normals[r["left"]]) for r in records)),
 "max_Spin_unit_residual":float(max(unit_res)),
 "max_Spin_to_SO3_lift_residual":float(max(lift_res)),
 "cycle_holonomies":cycle_hols,
 "status":"NUMERIC_GEOMETRIC_SPIN_LIFT_CANDIDATE"
}
for key in ["max_SO3_orthogonality_residual","max_SO3_determinant_residual","max_normal_transport_residual","max_Spin_unit_residual","max_Spin_to_SO3_lift_residual"]:
    if out[key]>1e-9: raise AssertionError(f"{key} exceeds tolerance")
print(json.dumps(out,indent=2,sort_keys=True))
