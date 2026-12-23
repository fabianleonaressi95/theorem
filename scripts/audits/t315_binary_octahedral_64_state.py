#!/usr/bin/env python3
"""T315: exact 2O action and its canonical cube/pennant projection.

The 64-point set is 2O disjoint-union 2O/C3. Its two pieces project
equivariantly to the six directed cube-face normals and eight cube vertices:
48 = 6*8 and 16 = 8*2. Arithmetic is exact in Q(sqrt(2)).
"""
from __future__ import annotations
from itertools import product, combinations

ZERO=(0,0); ONE=(2,0); NEG_ONE=(-2,0)

def raw(u,v):
    p,q=u; r,s=v
    return (p*r+2*q*s,p*s+q*r)

def qmul(x,y):
    a,b,c,d=x; e,f,g,h=y
    def combine(terms):
        u=sum(t*raw(l,r)[0] for t,l,r in terms)
        v=sum(t*raw(l,r)[1] for t,l,r in terms)
        assert u%2==0 and v%2==0
        return (u//2,v//2)
    return (
      combine([(1,a,e),(-1,b,f),(-1,c,g),(-1,d,h)]),
      combine([(1,a,f),(1,b,e),(1,c,h),(-1,d,g)]),
      combine([(1,a,g),(-1,b,h),(1,c,e),(1,d,f)]),
      combine([(1,a,h),(1,b,g),(-1,c,f),(1,d,e)]))

def qconj(x):
    return (x[0],)+tuple((-u,-v) for u,v in x[1:])

def group_2o():
    out=set()
    # Eight coordinate units: ±1, ±i, ±j, ±k.
    for i in range(4):
        for s in (-1,1):
            q=[ZERO]*4; q[i]=(2*s,0); out.add(tuple(q))
    # Sixteen half-units (±1±i±j±k)/2.
    for signs in product((-1,1),repeat=4):
        out.add(tuple((s,0) for s in signs))
    # Twenty-four units with two coordinates ±1/sqrt(2).
    for i,j in combinations(range(4),2):
        for si,sj in product((-1,1),repeat=2):
            q=[ZERO]*4; q[i]=(0,si); q[j]=(0,sj); out.add(tuple(q))
    return out

def qact(q,v):
    pure=((0,0),)+tuple((2*x,0) for x in v)
    out=qmul(qmul(q,pure),qconj(q))
    assert out[0]==(0,0)
    vals=[]
    for a,b in out[1:]:
        assert b==0 and a%2==0
        vals.append(a//2)
    return tuple(vals)

def cosets(group,subgroup):
    unseen=set(group); out=[]
    while unseen:
        a=min(unseen)
        c=frozenset(qmul(a,h) for h in subgroup)
        assert len(c)==len(subgroup) and c<=group
        out.append(c); unseen-=set(c)
    return out

def main():
    G=group_2o()
    one=(ONE,ZERO,ZERO,ZERO)
    z=(NEG_ONE,ZERO,ZERO,ZERO)
    assert len(G)==48
    assert all(qmul(a,b) in G for a in G for b in G)
    assert all(qmul(q,qconj(q))==one for q in G)
    assert all(qmul(z,g)==qmul(g,z) for g in G)

    # q0=(1+i+j+k)/2 has order six; h=q0^2 has order three.
    q0=tuple((1,0) for _ in range(4))
    assert qmul(qmul(q0,q0),q0)==z
    h=qmul(q0,q0); h2=qmul(h,h)
    assert h!=one and h2!=one and qmul(h2,h)==one
    H={one,h,h2}
    assert len(H)==3 and all(qmul(a,b) in H for a in H for b in H)

    # The six spherical pennants are the spherical Voronoi cells of
    # the six directed face normals ±e_x, ±e_y, ±e_z.
    ex=(1,0,0)
    axes={qact(g,ex) for g in G}
    assert len(axes)==6
    face_fibres={a:[g for g in G if qact(g,ex)==a] for a in axes}
    assert sorted(map(len,face_fibres.values()))==[8]*6
    axis_stabilizer=face_fibres[ex]
    assert len(axis_stabilizer)==8
    # The preimage of the C4 face-axis stabilizer is cyclic C8.
    axis_generator=((0,1),(0,1),ZERO,ZERO)  # (1+i)/sqrt(2)
    axis_powers=[]; current=one
    for _ in range(8):
        axis_powers.append(current); current=qmul(current,axis_generator)
    assert current==one and len(set(axis_powers))==8
    assert set(axis_powers)==set(axis_stabilizer)
    assert qmul(qmul(qmul(axis_generator,axis_generator),
                     qmul(axis_generator,axis_generator)),one)==z

    # H fixes the body-diagonal vertex v0=(1,1,1); its full stabilizer
    # is <H,z>, of order six. Therefore G/H is a 2-fold lift of 8 vertices.
    v0=(1,1,1)
    assert qact(h,v0)==v0 and qact(h2,v0)==v0
    Q=cosets(G,H)
    assert len(Q)==16
    vertex_of={}
    for c in Q:
        images={qact(a,v0) for a in c}
        assert len(images)==1, "coset-to-vertex map must be well-defined"
        vertex_of[c]=next(iter(images))
    vertices=set(vertex_of.values())
    assert len(vertices)==8
    vertex_fibres={v:[c for c in Q if vertex_of[c]==v] for v in vertices}
    assert sorted(map(len,vertex_fibres.values()))==[2]*8
    vertex_stabilizer={g for g in G if qact(g,v0)==v0}
    assert len(vertex_stabilizer)==6
    assert vertex_stabilizer==H|{qmul(z,a) for a in H}

    # Equivariance of both geometric projections.
    for g in G:
        for k in G:
            assert qact(qmul(g,k),ex)==qact(g,qact(k,ex))
        for c in Q:
            moved=frozenset(qmul(g,a) for a in c)
            assert moved in Q
            assert vertex_of[moved]==qact(g,vertex_of[c])

    # The two pieces are disjoint, giving 48+16=64 actual states.
    omega=[("frame",g) for g in sorted(G)]
    omega += [("vertex_lift",c) for c in sorted(Q,key=lambda x:repr(sorted(x)))]
    index={x:i for i,x in enumerate(omega)}
    assert len(omega)==64

    def act(g,item):
        kind,obj=item
        if kind=="frame":
            return ("frame",qmul(g,obj))
        return ("vertex_lift",frozenset(qmul(g,a) for a in obj))

    for g in G:
        for x in omega:
            assert act(g,x) in index
    for g in G:
        for k in G:
            for x in omega:
                assert act(qmul(g,k),x)==act(g,act(k,x))
    perms={tuple(index[act(g,x)] for x in omega) for g in G}
    assert len(perms)==48, "action must be faithful"

    # Central -1 has 32 transpositions, preserving each geometric fibre.
    zperm=tuple(index[act(z,x)] for x in omega)
    assert all(zperm[i]!=i and zperm[zperm[i]]==i for i in range(64))
    pairs=[]; seen=set()
    for i in range(64):
        if i not in seen:
            j=zperm[i]; pairs.append((i,j)); seen.update((i,j))
    assert len(pairs)==32 and len(seen)==64
    state={}
    for k,(i,j) in enumerate(pairs):
        state[i]=k; state[j]=63-k
    assert len(state)==64
    assert all(state[zperm[i]]==(state[i]^63) for i in range(64))

    frame_pairs=sum(1 for i,j in pairs if omega[i][0]=="frame")
    vertex_pairs=sum(1 for i,j in pairs if omega[i][0]=="vertex_lift")
    assert (frame_pairs,vertex_pairs)==(24,8)

    print("T315 exact quaternion/pennant/vertex audit: PASS")
    print("|2O|=48; |H|=3; |2O/H|=16; |Omega|=64")
    print("six directed face normals: 6 fibres x 8 quaternion frames")
    print("eight cube vertices: 8 fibres x 2 coset lifts")
    print("axis stabilizer: cyclic group C8; quotient by {+1,-1} is C4")
    print("vertex stabilizer: order 6, <H,-1> = C6")
    print("both geometric projections are 2O-equivariant")
    print("central -1: 32 pairs = 24 frame pairs + 8 vertex-lift pairs")
    print("pair labeling identifies -1 with v -> v xor 63")
    print("No canonical identification with standard Q6 edges is claimed.")

if __name__=="__main__":
    main()
