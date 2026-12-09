"""Exact orientation-double-cover audit for T228; requires sympy."""
from collections import defaultdict, deque
from itertools import combinations
from sympy import zeros
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

FACES = [["001101","001011","000111"],["001110","001101","001011"],["010011","001011","000111"],["010101","001101","000111"],["010110","001110","000111"],["010110","010101","000111"],["010110","010101","010011"],["011001","010101","010011"],["011010","010011","001011"],["011010","010110","001110"],["011010","011001","001011"],["011100","001110","001101"],["011100","011001","001101"],["011100","011001","010101"],["011100","011010","010110"],["100011","010011","000111"],["100101","010101","001101"],["100101","100011","000111"],["100110","001110","000111"],["100110","100101","000111"],["101001","011001","001011"],["101001","011001","001101"],["101001","100011","001011"],["101001","100101","100011"],["101010","001110","001011"],["101010","011010","001110"],["101010","100011","001011"],["101010","100110","100011"],["101100","011100","001110"],["101100","100101","001101"],["101100","100110","001110"],["101100","101001","001101"],["101100","101010","100110"],["101100","101010","101001"],["110001","011001","010011"],["110001","100011","010011"],["110001","100101","010101"],["110001","101001","100101"],["110010","010110","010011"],["110010","011010","010011"],["110010","100110","010110"],["110010","100110","100011"],["110010","101010","011010"],["110010","110001","100011"],["110100","011100","010101"],["110100","011100","010110"],["110100","100110","010110"],["110100","100110","100101"],["110100","101100","100101"],["110100","110001","010101"],["110100","110010","110001"],["111000","011010","011001"],["111000","011100","011010"],["111000","101010","101001"],["111000","101100","011100"],["111000","110001","011001"],["111000","110001","101001"],["111000","110010","101010"],["111000","110100","101100"],["111000","110100","110010"]]
VERTICES = tuple("".join("1" if i in s else "0" for i in range(6)) for s in combinations(range(6),3))
EDGES = tuple(tuple(sorted((a,b))) for a,b in combinations(VERTICES,2) if sum(x!=y for x,y in zip(a,b))==2)
def ek(a,b): return tuple(sorted((a,b)))
class DSU:
    def __init__(self): self.p={}
    def find(self,x):
        self.p.setdefault(x,x)
        if self.p[x]!=x: self.p[x]=self.find(self.p[x])
        return self.p[x]
    def union(self,a,b):
        a,b=self.find(a),self.find(b)
        if a!=b: self.p[b]=a
def comps(adj):
    unseen=set(adj); out=[]
    while unseen:
        q=[next(iter(unseen))]; c=set()
        while q:
            x=q.pop()
            if x in c: continue
            c.add(x); unseen.discard(x); q.extend(adj[x]-c)
        out.append(c)
    return out

def audit():
    assert (len(VERTICES),len(EDGES),len(FACES))==(20,90,60)
    incidence=defaultdict(list)
    for fi,face in enumerate(FACES):
        a,b,c=sorted(face)
        for e,k in ((ek(b,c),1),(ek(a,c),-1),(ek(a,b),1)): incidence[e].append((fi,k))
    assert set(incidence)==set(EDGES) and all(len(x)==2 for x in incidence.values())

    # Transition t(f,g;e)=-c_f(e)c_g(e) is the orientation cocycle.
    dsu=DSU()
    for fi,face in enumerate(FACES):
        for s in (-1,1):
            for v in face: dsu.find((fi,s,v))
    for e,inc in incidence.items():
        (f,cf),(g,cg)=inc; t=-cf*cg
        for s in (-1,1):
            for v in e: dsu.union((f,s,v),(g,s*t,v))

    roots=sorted({dsu.find((fi,s,v)) for fi,face in enumerate(FACES) for s in (-1,1) for v in face},key=repr)
    vid={r:i for i,r in enumerate(roots)}
    lf=[]; lift_lookup={}
    for fi,face in enumerate(FACES):
        base_order=tuple(sorted(face))
        for s in (-1,1):
            f=tuple(vid[dsu.find((fi,s,v))] for v in base_order)
            lf.append(f); lift_lookup[(fi,s)]=f
    assert len(roots)==40 and len(set(tuple(sorted(f)) for f in lf))==120
    le=sorted({ek(f[i],f[j]) for f in lf for i,j in ((0,1),(0,2),(1,2))})
    assert len(le)==180

    edge_faces=defaultdict(list)
    for fi,f in enumerate(lf):
        a,b,c=f
        for e,k in ((ek(b,c),1),(ek(a,c),-1),(ek(a,b),1)): edge_faces[e].append((fi,k))
    assert set(edge_faces)==set(le) and all(len(x)==2 for x in edge_faces.values())

    links={}
    for v in range(40):
        link=defaultdict(set)
        for f in lf:
            if v in f:
                x,y=[z for z in f if z!=v]; link[x].add(y); link[y].add(x)
        assert len(link)==9 and set(map(len,link.values()))=={2}
        assert len(comps(link))==1
        links[v]=link
    graph={v:set() for v in range(40)}
    for x,y in le: graph[x].add(y); graph[y].add(x)
    assert len(comps(graph))==1, "cover must be connected"

    # Deck involution on corner classes; no fixed cells and quotient recovers base.
    deck={}
    for r,i in vid.items():
        fi,s,v=r
        deck[i]=vid[dsu.find((fi,-s,v))]
    assert all(deck[deck[v]]==v and deck[v]!=v for v in range(40))
    face_set={tuple(sorted(f)) for f in lf}
    assert all(tuple(sorted(deck[v] for v in f)) in face_set for f in lf)
    # On each oriented face, deck preserves the base vertex order but flips s.
    assert all(tuple(deck[v] for v in lift_lookup[(fi,s)])==lift_lookup[(fi,-s)]
               for fi in range(60) for s in (-1,1))

    # The s-weighted sum of lifted base-oriented faces is a fundamental cycle.
    bsum=defaultdict(int)
    for fi,face in enumerate(FACES):
        for s in (-1,1):
            a,b,c=lift_lookup[(fi,s)]
            for u,v,k in ((b,c,1),(a,c,-1),(a,b,1)):
                bsum[ek(u,v)] += s*k*(1 if u<v else -1)
    assert all(x==0 for x in bsum.values())

    # Integral H1 via the spanning-tree fundamental-cycle basis.
    parent={0:None}; tree=set(); q=deque([0])
    while q:
        v=q.popleft()
        for w in graph[v]:
            if w not in parent: parent[w]=v; tree.add(ek(v,w)); q.append(w)
    assert len(tree)==39
    chords=[e for e in le if e not in tree]; assert len(chords)==141
    row={e:i for i,e in enumerate(chords)}
    B=zeros(141,120)
    for j,f in enumerate(lf):
        a,b,c=f
        for u,v,k in ((b,c,1),(a,c,-1),(a,b,1)):
            e=ek(u,v)
            if e in row: B[row[e],j]=k*(1 if u<v else -1)
    snf=smith_normal_form(B,domain=ZZ)
    inv=[abs(int(snf[i,i])) for i in range(min(snf.rows,snf.cols)) if snf[i,i]!=0]
    assert len(inv)==119 and inv.count(1)==119
    # Rank 119 plus the primitive signed fundamental cycle gives H2=Z.
    assert len([s for _ in FACES for s in (-1,1)])==120
    return {"f_vector":(40,180,120),"euler_characteristic":-20,"connected":True,
      "vertex_links":"40 copies of C9","orientation_cover":True,
      "deck_involution":"fixed-point-free, order 2","deck_reverses_fundamental_class":True,
      "orientable":True,"orientable_genus":11,"H0":"Z","H1":"Z^22","H2":"Z",
      "H1_snf_rank":119,"H1_snf_invariants":inv,"covering_degree":2}
if __name__=="__main__": print(audit())
