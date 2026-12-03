"""Canonical S6-class-average lift of the q=5 Davenport-Heilbronn phase to Q6 cochains."""
from __future__ import annotations
import itertools, math
import numpy as np

N=6
KAPPA5=(math.sqrt(10.0-2.0*math.sqrt(5.0))-2.0)/(math.sqrt(5.0)-1.0)

def q6_complex():
    vertices=list(itertools.product((0,1),repeat=N))
    vertex_id={v:i for i,v in enumerate(vertices)}
    edges=[]; edge_id={}
    for v in vertices:
        for d in range(N):
            w=list(v); w[d]^=1; w=tuple(w)
            if vertex_id[v]<vertex_id[w]:
                edge_id[(vertex_id[v],vertex_id[w])]=len(edges)
                edges.append((vertex_id[v],vertex_id[w],d))
    faces=[]; face_id={}
    for i in range(N):
        for j in range(i+1,N):
            for v in vertices:
                if v[i] or v[j]: continue
                v1=list(v); v1[i]^=1; v1=tuple(v1)
                v2=list(v1); v2[j]^=1; v2=tuple(v2)
                v3=list(v); v3[j]^=1; v3=tuple(v3)
                cyc=(vertex_id[v],vertex_id[v1],vertex_id[v2],vertex_id[v3])
                face_id[frozenset(cyc)]=len(faces); faces.append(cyc)
    d0=np.zeros((len(edges),len(vertices)),dtype=np.int64)
    for e,(a,b,_d) in enumerate(edges): d0[e,a],d0[e,b]=-1,1
    def boundary(cycle):
        out=np.zeros(len(edges),dtype=np.int64)
        for a,b in zip(cycle,cycle[1:]+cycle[:1]):
            out[edge_id[tuple(sorted((a,b)))]] += 1 if a<b else -1
        return out
    d1=np.zeros((len(faces),len(edges)),dtype=np.int64)
    for f,cyc in enumerate(faces): d1[f]=boundary(cyc)
    return dict(vertices=vertices,vertex_id=vertex_id,edges=edges,edge_id=edge_id,
                faces=faces,face_id=face_id,D0=d0,D1=d1,boundary=boundary)

def four_cycles():
    cycles=[]
    for subset in itertools.combinations(range(N),4):
        for tail in itertools.permutations(subset[1:]):
            seq=(subset[0],)+tail
            p=list(range(N))
            for a,b in zip(seq,seq[1:]+seq[:1]): p[a]=b
            cycles.append(tuple(p))
    if len(cycles)!=90 or len(set(cycles))!=90:
        raise ArithmeticError("expected 90 distinct four-cycles in S6")
    return cycles

def induced_actions(permutation,c):
    vertices,vid=c["vertices"],c["vertex_id"]
    edges,eid=c["edges"],c["edge_id"]
    faces,fid=c["faces"],c["face_id"]
    p0=np.zeros((64,64),dtype=np.int64)
    p1=np.zeros((192,192),dtype=np.int64)
    p2=np.zeros((240,240),dtype=np.int64)
    def image_vertex(v):
        out=[0]*N
        for i in range(N): out[permutation[i]]=v[i]
        return tuple(out)
    vi=[vid[image_vertex(v)] for v in vertices]
    for v,w in enumerate(vi): p0[w,v]=1
    for e,(a,b,_d) in enumerate(edges):
        x,y=vi[a],vi[b]
        p1[eid[tuple(sorted((x,y)))],e]=1 if x<y else -1
    for f,cyc in enumerate(faces):
        img=tuple(vi[v] for v in cyc)
        target=fid[frozenset(img)]
        orient=int(c["boundary"](img) @ c["boundary"](faces[target]) // 4)
        if orient not in (-1,1): raise ArithmeticError("invalid face orientation")
        p2[target,f]=orient
    return p0,p1,p2

def class_average_operators():
    c=q6_complex()
    sums=[np.zeros((n,n),dtype=np.int64) for n in (64,192,240)]
    for p in four_cycles():
        p0,p1,p2=induced_actions(p,c)
        if np.any(c["D0"]@p0-p1@c["D0"]) or np.any(c["D1"]@p1-p2@c["D1"]):
            raise ArithmeticError("four-cycle failed cochain equivariance")
        for q,action in enumerate((p0,p1,p2)): sums[q]+=action
    if any(not np.array_equal(a,a.T) for a in sums):
        raise ArithmeticError("inverse-closed class average is not symmetric")
    return c,tuple(sums)

def cayley_lift(kappa=KAPPA5):
    if not math.isfinite(kappa): raise ValueError("kappa must be finite")
    c,sums=class_average_operators()
    units=[]
    for numerator in sums:
        a=numerator.astype(float)/90.0
        eye=np.eye(a.shape[0],dtype=complex)
        units.append(np.linalg.solve(eye-1j*kappa*a,eye+1j*kappa*a))
    return c,sums,tuple(units)

def direction_compression(sum_edge_operator):
    c=q6_complex()
    b=np.zeros((192,6),dtype=float)
    for e,(_a,_b,d) in enumerate(c["edges"]): b[e,d]=1.0/math.sqrt(32.0)
    return b.T@(sum_edge_operator.astype(float)/90.0)@b

def sphere_tree_inverse_alpha(k):
    if k<=0 or not math.isfinite(k): raise ValueError("k must be positive")
    def f(a):
        s=1-k*a
        return 16/((4+s)*(2-s)**2)-math.pi*math.sqrt(1-a*a)
    lo,hi=1e-4,0.05
    flo,fhi=f(lo),f(hi)
    if flo*fhi>0: raise ValueError("root not bracketed")
    for _ in range(100):
        mid=(lo+hi)/2; fm=f(mid)
        if flo*fm<=0: hi,fhi=mid,fm
        else: lo,flo=mid,fm
    return 1/((lo+hi)/2)

def audit():
    c,sums,us=cayley_lift()
    a_dir=direction_compression(sums[1])
    expected=np.eye(6)/5+2*np.ones((6,6))/15
    d0,d1=c["D0"],c["D1"]; u0,u1,u2=us
    w=(1+1j*KAPPA5)/(1-1j*KAPPA5)
    constant=np.ones(64,dtype=complex)/8
    return {
      "four_cycle_count":len(four_cycles()),"cochain_dimensions":(64,192,240),
      "D1_D0_zero":bool(np.array_equal(d1@d0,np.zeros((240,64),dtype=np.int64))),
      "class_average_symmetric":all(np.array_equal(s,s.T) for s in sums),
      "direction_compression_error":float(np.max(np.abs(a_dir-expected))),
      "unitarity_errors":tuple(float(np.linalg.norm(u.conj().T@u-np.eye(u.shape[0]))) for u in us),
      "cochain_intertwining_errors":(float(np.linalg.norm(d0@u0-u1@d0)),float(np.linalg.norm(d1@u1-u2@d1))),
      "constant_mode_phase_error":float(np.linalg.norm(u0@constant-w*constant)),
      "sphere_inverse_alpha_kappa":sphere_tree_inverse_alpha(KAPPA5),
      "sphere_inverse_alpha_sqrt2":sphere_tree_inverse_alpha(math.sqrt(2)),
      "de_aquino_common_coupling_map":"OPEN: no physical scalar map derived",
    }

if __name__=="__main__":
    for key,value in audit().items(): print(f"{key}: {value}")
