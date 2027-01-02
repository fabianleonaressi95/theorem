#!/usr/bin/env python3
"""Exact GF(2) homology representation audit for the 06S Fano defect complex."""
from itertools import combinations, product

def rank3(cols):
    rows=[sum(((cols[c] >> r)&1) << c for c in range(3)) for r in range(3)]
    rr=0
    for c in range(3):
        p=next((i for i in range(rr,3) if (rows[i] >> c)&1),None)
        if p is None: continue
        rows[rr],rows[p]=rows[p],rows[rr]
        for i in range(3):
            if i != rr and ((rows[i] >> c)&1): rows[i] ^= rows[rr]
        rr += 1
    return rr

def gl3():
    return [c for c in product(range(1,8), repeat=3) if rank3(c)==3]

def act3(A,x):
    y=0
    for i in range(3):
        if (x >> i)&1: y ^= A[i]
    return y

def fano_lines():
    return sorted({frozenset((a,b,a^b)) for a,b in combinations(range(1,8),2)},
                  key=lambda z: tuple(sorted(z)))

def add_basis(v,piv):
    while v:
        k=v.bit_length()-1
        if k in piv: v ^= piv[k]
        else: piv[k]=v; return True
    return False

def main():
    vertices=[(x,y) for x in range(8) for y in range(8)]
    vid={v:i for i,v in enumerate(vertices)}
    pairs=list(combinations(range(8),2))
    lines=fano_lines()
    L=frozenset((1,2,3))
    assert len(lines)==7 and L in lines
    line_edges=set(combinations(sorted(L),2))
    nontri=[t for t in combinations(range(8),3) if (t[0]^t[1]^t[2]) != 0]
    lefttri=[t for t in nontri if len(set(combinations(t,2)) & line_edges)%2==0]
    edges=[]; eid={}
    def add_edge(p,q):
        k=tuple(sorted((p,q)))
        if k not in eid: eid[k]=len(edges); edges.append(k)
    for y in range(8):
        for a,b in pairs: add_edge((a,y),(b,y))
    for x in range(8):
        for a,b in pairs: add_edge((x,a),(x,b))
    def E(p,q): return eid[tuple(sorted((p,q)))]
    d2=[]
    for y in range(8):
        for a,b,c in lefttri:
            d2.append(sum(1<<E((u,y),(v,y)) for u,v in combinations((a,b,c),2)))
    for x in range(8):
        for a,b,c in nontri:
            d2.append(sum(1<<E((x,u),(x,v)) for u,v in combinations((a,b,c),2)))
    for a,b in pairs:
        for c,d in pairs:
            d2.append(sum(1<<i for i in (E((a,c),(b,c)),E((a,d),(b,d)),
                                           E((a,c),(a,d)),E((b,c),(b,d)))))
    assert len(edges)==448 and len(d2)==1448

    # Spanning tree and fundamental-cycle coordinates (one coordinate per chord).
    adj=[[] for _ in vertices]
    for e,(p,q) in enumerate(edges):
        i,j=vid[p],vid[q]; adj[i].append((j,e)); adj[j].append((i,e))
    parent=[None]*64; pedge=[None]*64; parent[0]=-1; order=[0]
    for u in order:
        for v,e in adj[u]:
            if parent[v] is None: parent[v]=u; pedge[v]=e; order.append(v)
    tree=set(pedge[1:])
    chords=[e for e in range(len(edges)) if e not in tree]
    assert len(chords)==385
    cindex={e:i for i,e in enumerate(chords)}
    def path_edges(u,v):
        anc={}; pu=[]; x=u
        while x!=-1:
            anc[x]=len(pu)
            if parent[x]==-1: break
            pu.append(pedge[x]); x=parent[x]
        pv=[]; x=v
        while x not in anc: pv.append(pedge[x]); x=parent[x]
        return pu[:anc[x]]+pv
    fundamental=[]
    for e in chords:
        u,v=(vid[z] for z in edges[e]); cyc=1<<e
        for te in path_edges(u,v): cyc ^= 1<<te
        fundamental.append(cyc)
    def cycle_coords(cyc):
        out=0
        for j,e in enumerate(chords):
            if (cyc>>e)&1: out |= 1<<j
        return out
    boundary=[cycle_coords(c) for c in d2]
    bp={}
    for v in boundary: add_basis(v,bp)
    assert len(bp)==382

    # Extend the boundary basis by three homology representatives and retain tags.
    qreps=[]; full={}
    for v in boundary: add_basis(v,full)
    for j in range(385):
        if add_basis(1<<j,full): qreps.append(1<<j)
    assert len(qreps)==3
    tagged={}
    for v in boundary:
        x=v; tag=0
        while x:
            k=x.bit_length()-1
            if k in tagged: x ^= tagged[k][0]; tag ^= tagged[k][1]
            else: tagged[k]=(x,tag); break
    for j,v in enumerate(qreps):
        x=v; tag=1<<j
        while x:
            k=x.bit_length()-1
            if k in tagged: x ^= tagged[k][0]; tag ^= tagged[k][1]
            else: tagged[k]=(x,tag); break
    def quotient_coords(v):
        tag=0
        while v:
            k=v.bit_length()-1
            assert k in tagged
            v0,t=tagged[k]; v ^= v0; tag ^= t
        return tag
    def coords_to_cycle(c):
        out=0
        for j in range(385):
            if (c>>j)&1: out ^= fundamental[j]
        return out

    G=gl3()
    stabilizer=[A for A in G if {act3(A,x) for x in L}==set(L)]
    assert len(G)==168 and len(stabilizer)==24
    # The chosen Fano loop in the right-channel fibre y=0.
    loop=sum(1<<E((a,0),(b,0)) for a,b in line_edges)
    loop_h=quotient_coords(cycle_coords(loop))
    assert loop_h==7

    images=set()
    generator_actions={}
    for A in stabilizer:
        for B in G:
            vmap=[vid[(act3(A,x),act3(B,y))] for x,y in vertices]
            emap=[E(vertices[vmap[vid[p]]],vertices[vmap[vid[q]]]) for p,q in edges]
            cols=[]
            for q in qreps:
                cyc=coords_to_cycle(q); moved=0; z=cyc
                while z:
                    bit=(z&-z).bit_length()-1
                    moved ^= 1<<emap[bit]; z &= z-1
                cols.append(quotient_coords(cycle_coords(moved)))
            rows=tuple(sum(((cols[c]>>r)&1)<<c for c in range(3)) for r in range(3))
            images.add(rows)
            if B==(1,2,4): generator_actions.setdefault(rows, A)
    expected={(1,2,4),(1,4,2),(2,1,4),(2,4,1),(4,1,2),(4,2,1)}
    assert images==expected
    # Fixed geometric generators used by GEOM-NARESSI-06W.
    assert generator_actions[(4,1,2)]==(3,1,4)  # order-three left Fano automorphism
    assert generator_actions[(2,1,4)]==(1,3,4)  # order-two left Fano automorphism
    # The Fano-loop class is the all-ones vector, fixed by all coordinate permutations.
    for M in images:
        assert sum(((M[r].bit_count() & 1) << r) for r in range(3)) == 7

    print("GL(3,2) order:",len(G))
    print("Fano-line stabilizer order:",len(stabilizer))
    print("H1 dimension:",3)
    print("induced image on H1: S3, order",len(images))
    print("canonical quotient basis: qreps are standard chord-coordinate representatives in greedy extension order")
    for M,A in sorted(generator_actions.items()):
        print("left stabilizer columns",A,"induced H1 rows",M)
    print("06W pinned generators: A_R=(3,1,4)->M_R=(4,1,2); A_S=(1,3,4)->M_S=(2,1,4)")
    print("distinguished Fano-loop class coordinates:",format(loop_h,"03b"))
    print("distinguished class fixed by stabilizer: YES")
    print("H1 = <111> direct_sum even-weight plane over F2")
    print("quotient action on even-weight plane: GL(2,2) ~= S3")
    print("PASS: exact stabilizer representation on H1")

if __name__=="__main__":
    main()
