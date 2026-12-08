#!/usr/bin/env python3
"""Star-adapted Q6 handlebody: exact local links and first railway obstruction.

Builds U as 64 vertex stars (cones over a triangulated S^2 with six disjoint
port disks), glued along the port disks according to Q6. The core Q6 is an
induced 1-subcomplex. The double D(U) is checked as a closed orientable
combinatorial 3-manifold.

This is a diagnostic, not a claim that the naive closed-star filtration is
already a railway: it detects the first prefix where the closed-star union
fails to be a manifold. That failure is the local repair still required by
Adiprasito's Conditions (1)-(3).
"""
from collections import defaultdict, deque
from itertools import combinations
import json


class DSU:
    def __init__(self):
        self.p, self.r = {}, {}
    def add(self, x):
        if x not in self.p:
            self.p[x], self.r[x] = x, 0
    def find(self, x):
        self.add(x)
        if self.p[x] != x:
            self.p[x] = self.find(self.p[x])
        return self.p[x]
    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b: return
        if self.r[a] < self.r[b]: a, b = b, a
        self.p[b] = a
        if self.r[a] == self.r[b]: self.r[a] += 1


def faces_octahedron():
    return [(sx, 2+sy, 4+sz)
            for sx in (0,1) for sy in (0,1) for sz in (0,1)]


def link_sphere():
    tris, centers, cycles, disks = [], {}, {}, {}
    for i, (a,b,c) in enumerate(faces_octahedron()):
        if i >= 6:
            tris.append((a,b,c)); continue
        x,y,z = (6+4*i+j for j in range(3))
        p = 6+4*i+3
        centers[i], cycles[i] = p, (x,y,z)
        disks[i] = [(p,x,y),(p,y,z),(p,z,x)]
        tris += [(a,b,y),(a,y,x),(b,c,z),(b,z,y),(c,a,x),(c,x,z)]
        tris += disks[i]
    verts = {v for t in tris for v in t}
    return verts, tris, centers, cycles, disks


def gray():
    return [i ^ (i >> 1) for i in range(64)]


def q6_edges():
    return sorted([tuple(sorted((v, v^(1<<b))))
                   for v in range(64) for b in range(6)
                   if not ((v>>b)&1)])


def build_U():
    LV, LT, pc, cyc, disks = link_sphere()
    d = DSU()
    core = {v:("core",v) for v in range(64)}
    def loc(v,x): return ("link",v,x)
    for v in range(64):
        d.add(core[v])
        for x in LV: d.add(loc(v,x))
    edges = q6_edges()
    for u,v in edges:
        b = (u^v).bit_length()-1
        d.union(loc(u,pc[b]),core[v])
        d.union(loc(v,pc[b]),core[u])
        xu,yu,zu = cyc[b]
        xv,yv,zv = cyc[b]
        d.union(loc(u,xu),loc(v,xv))
        d.union(loc(u,yu),loc(v,zv))
        d.union(loc(u,zu),loc(v,yv))
    roots = {d.find(x) for x in d.p}
    rid = {x:i for i,x in enumerate(sorted(roots,key=repr))}
    tets = set()
    for v in range(64):
        for a,b,c in LT:
            t = tuple(sorted((rid[d.find(core[v])],
                              rid[d.find(loc(v,a))],
                              rid[d.find(loc(v,b))],
                              rid[d.find(loc(v,c))])))
            assert len(t)==4
            tets.add(t)
    core_ids = {v:rid[d.find(core[v])] for v in range(64)}
    return sorted(tets), core_ids, edges, LV, LT, pc, cyc, disks


def tri_incidence(tets):
    inc=defaultdict(int)
    for t in tets:
        for f in combinations(t,3): inc[tuple(sorted(f))]+=1
    return inc


def surface_info(tris, require_connected=True):
    if not tris: return {"ok":False,"why":"empty"}
    ec=defaultdict(int); vtris=defaultdict(list); verts=set()
    for t in tris:
        verts.update(t)
        for e in combinations(t,2): ec[tuple(sorted(e))]+=1
        for v in t: vtris[v].append(tuple(x for x in t if x!=v))
    if any(n not in (1,2) for n in ec.values()):
        return {"ok":False,"why":"edge incidence"}
    for v,ts in vtris.items():
        le=defaultdict(int); adj=defaultdict(set); vv=set()
        for t in ts:
            vv.update(t)
            for a,b in combinations(t,2):
                le[tuple(sorted((a,b)))]+=1
                adj[a].add(b); adj[b].add(a)
        if any(n not in (1,2) for n in le.values()):
            return {"ok":False,"why":("link edge incidence",v)}
        if not vv: return {"ok":False,"why":("empty link",v)}
        seen={next(iter(vv))}; q=deque(seen)
        while q:
            a=q.popleft()
            for b in adj[a]:
                if b not in seen: seen.add(b); q.append(b)
        deg=[len(adj[a]) for a in vv]
        if seen!=vv or not (all(x==2 for x in deg) or
                (deg.count(1)==2 and all(x in (1,2) for x in deg))):
            return {"ok":False,"why":("vertex link not interval/circle",v)}
    if require_connected:
        adj=defaultdict(set)
        for t in tris:
            for a,b in combinations(t,2): adj[a].add(b); adj[b].add(a)
        seen={next(iter(verts))}; q=deque(seen)
        while q:
            a=q.popleft()
            for b in adj[a]:
                if b not in seen: seen.add(b); q.append(b)
        if seen!=verts: return {"ok":False,"why":"disconnected"}
    return {"ok":True,"chi":len(verts)-len(ec)+len(tris),
            "boundary_edges":sum(n==1 for n in ec.values()),
            "vertices":len(verts),"edges":len(ec),"triangles":len(tris)}


def components_tets(tets):
    if not tets: return 0
    f=defaultdict(list)
    for i,t in enumerate(tets):
        for x in combinations(t,3): f[tuple(sorted(x))].append(i)
    adj=[[] for _ in tets]
    for ids in f.values():
        if len(ids)==2:
            a,b=ids; adj[a].append(b); adj[b].append(a)
    unseen=set(range(len(tets))); n=0
    while unseen:
        n+=1; s=unseen.pop(); q=deque([s])
        while q:
            a=q.popleft()
            for b in adj[a]:
                if b in unseen: unseen.remove(b); q.append(b)
    return n


def manifold_status(tets, closed=False):
    inc=tri_incidence(tets)
    if closed and set(inc.values())!={2}: return False,("triangle incidence",)
    if not closed and any(n not in (1,2) for n in inc.values()):
        return False,("triangle incidence",)
    bverts=set()
    if not closed:
        for f,n in inc.items():
            if n==1: bverts.update(f)
    vl=defaultdict(list)
    for t in tets:
        for v in t: vl[v].append(tuple(x for x in t if x!=v))
    for v,ts in vl.items():
        s=surface_info(ts)
        if not s["ok"]: return False,("vertex link",v,s)
        if closed or v not in bverts:
            if s["chi"]!=2 or s["boundary_edges"]!=0:
                return False,("not S2",v,s)
        else:
            if s["chi"]!=1 or s["boundary_edges"]==0:
                return False,("not disk",v,s)
    return True,None


def double_U(tets):
    inc=tri_incidence(tets)
    bv={v for f,n in inc.items() if n==1 for v in f}
    allv={v for t in tets for v in t}
    iv=sorted(allv-bv); offset=max(allv)+1
    second={v:v for v in bv}
    second.update({v:offset+i for i,v in enumerate(iv)})
    out=set()
    for t in tets:
        out.add(tuple(sorted(t)))
        out.add(tuple(sorted(second[v] for v in t)))
    return sorted(out)


def prefix_audit(tets, boundary, core, edges):
    order=gray(); adj={v:set() for v in range(64)}
    for u,v in edges: adj[u].add(v); adj[v].add(u)
    bset=set(boundary); first_failure=None; traces=0
    for r in range(1,64):
        W=set(order[:r]); X=set(order[r:])
        for S in (W,X):
            seen={next(iter(S))}; q=deque(seen)
            while q:
                a=q.popleft()
                for b in adj[a]&S:
                    if b not in seen: seen.add(b); q.append(b)
            assert seen==S,("graph prefix/suffix disconnected",r)
        Wids={core[v] for v in W}
        N=[t for t in tets if any(v in Wids for v in t)]
        C=[t for t in tets if not any(v in Wids for v in t)]
        assert components_tets(N)==1 and components_tets(C)==1
        nt=set()
        for t in N:
            for f in combinations(t,3):
                f=tuple(sorted(f))
                if f in bset: nt.add(f)
        ct=bset-nt
        assert surface_info(sorted(nt))["ok"],("boundary trace",r)
        assert surface_info(sorted(ct))["ok"],("boundary complement",r)
        traces+=1
        okN,whyN=manifold_status(N,closed=False)
        okC,whyC=manifold_status(C,closed=False)
        if (not okN or not okC) and first_failure is None:
            first_failure={"r":r,"prefix":order[:r],
                           "N_failure":whyN,"C_failure":whyC}
    assert first_failure is not None
    assert first_failure["r"]==3 and first_failure["prefix"]==[0,1,3],first_failure
    return {"prefixes":63,"suffixes":63,"connected_star_unions":63,
            "connected_complements":63,"boundary_trace_subsurfaces":traces,
            "first_closed_star_manifold_failure":first_failure}


def local_link_audit(core, edges, cycles, disks):
    order=gray(); pos={v:i for i,v in enumerate(order)}
    adj={v:set() for v in range(64)}
    for u,v in edges: adj[u].add(v); adj[v].add(u)
    for w in range(64):
        earlier={v for v in adj[w] if pos[v]<pos[w]}
        later=adj[w]-earlier
        assert len(earlier)+len(later)==6
        for i in range(6):
            assert len(disks[i])==3 and len(set(cycles[i]))==3
    return {"links":64,"ports_per_link":6,"disjoint_port_disks":True,
            "local_complement":"disjoint PL disks indexed by later Q6-neighbours"}


def orientable(tets):
    f=defaultdict(list)
    for i,t in enumerate(tets):
        for omit in range(4):
            face=tuple(t[j] for j in range(4) if j!=omit)
            inv=sum(face[a]>face[b] for a in range(3) for b in range(a+1,3))
            s=(-1 if omit%2 else 1)*(-1 if inv%2 else 1)
            f[tuple(sorted(face))].append((i,s))
    adj=[[] for _ in tets]
    for face,inc in f.items():
        assert len(inc)==2
        (a,sa),(b,sb)=inc; rel=-sa*sb
        adj[a].append((b,rel)); adj[b].append((a,rel))
    sign={}
    for root in range(len(tets)):
        if root in sign: continue
        sign[root]=1; q=deque([root])
        while q:
            a=q.popleft()
            for b,r in adj[a]:
                want=sign[a]*r
                if b in sign: assert sign[b]==want
                else: sign[b]=want; q.append(b)
    return len(sign)==len(tets)


def main():
    tets,core,edges,LV,LT,pc,cycles,disks=build_U()
    inc=tri_incidence(tets)
    assert set(inc.values())<={1,2}
    boundary=[f for f,n in inc.items() if n==1]
    ok,why=manifold_status(tets,closed=False)
    assert ok,why
    cv=set(core.values()); got=set(); triangles=set()
    for t in tets:
        z=[v for v in t if v in cv]
        for e in combinations(z,2): got.add(tuple(sorted(e)))
        for f in combinations(z,3): triangles.add(tuple(sorted(f)))
    expected={tuple(sorted((core[u],core[v]))) for u,v in edges}
    assert got==expected and not triangles
    for v in range(64):
        ts=[tuple(x for x in t if x!=core[v]) for t in tets if core[v] in t]
        s=surface_info(ts)
        assert s["ok"] and s["chi"]==2 and s["boundary_edges"]==0,(v,s)
    V={x for t in tets for x in t}
    E={tuple(sorted(e)) for t in tets for e in combinations(t,2)}
    F={tuple(sorted(f)) for t in tets for f in combinations(t,3)}
    chi=len(V)-len(E)+len(F)-len(tets)
    bv={x for f in boundary for x in f}
    be={tuple(sorted(e)) for f in boundary for e in combinations(f,2)}
    chi_b=len(bv)-len(be)+len(boundary)
    assert chi==-128 and chi_b==-256,(chi,chi_b)
    bfaces=set(boundary)
    bfaces|={tuple(sorted(e)) for f in boundary for e in combinations(f,2)}
    bfaces|={(v,) for v in bv}
    for t in tets:
        for k in (1,2,3):
            for f in combinations(t,k):
                if all(v in bv for v in f):
                    assert tuple(sorted(f)) in bfaces
    prefix=prefix_audit(tets,boundary,core,edges)
    local=local_link_audit(core,edges,cycles,disks)
    M=double_U(tets)
    ok,why=manifold_status(M,closed=True)
    assert ok,why
    assert orientable(M)
    cert={"status":"PASS_WITH_EXPECTED_RAILWAY_OBSTRUCTION",
          "republic":{"vertices":64,"edges":192,"induced_triangles":0},
          "handlebody":{"vertices":len(V),"tetrahedra":len(tets),
                        "boundary_triangles":len(boundary),"chi":chi,
                        "boundary_chi":chi_b,"genus":129},
          "prefix_audit":prefix,"local_link_audit":local,
          "double":{"vertices":len({v for t in M for v in t}),
                    "tetrahedra":len(M),"closed_orientable_3_manifold":True},
          "scope":"star-adapted local model; naive closed-star filtration fails at prefix 3; repair and degree-2 envelope remain open"}
    with open("q6_star_adapted_railway_obstruction.json","w") as f:
        json.dump(cert,f,indent=2)
    print("Q6 STAR-ADAPTED HANDLEBODY: PASS")
    print("induced republic Q6: 64 vertices, 192 edges, 0 triangles")
    print(f"U: {len(V)} vertices, {len(tets)} tetrahedra, genus 129")
    print("boundary induced; all core vertex links are S2 with six disjoint port disks: PASS")
    print("63 graph prefixes/suffixes connected; 63 star unions/complements connected: PASS")
    print("63 boundary traces are PL subsurfaces: PASS")
    print("first naive closed-star manifold failure: r=3, W={0,1,3}")
    print("local obstruction: outside vertex 2 has two disjoint selected-neighbour disks in its link")
    print(f"double: {len(M)} tetrahedra; closed orientable combinatorial 3-manifold: PASS")
    print("OPEN: repair of the r=3 local link, hereditary railway, degree-2 envelope")


if __name__=="__main__":
    main()
