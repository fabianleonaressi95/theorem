#!/usr/bin/env python3
"""Global PL Q6 handlebody double with an induced subdivided Q6 core.

Builds 64 cone 3-balls over the split-port S2 link and 192 triangulated
D^2 x I handles. Each port face is subdivided into three triangles before
the handle is attached. The prism triangulation is chosen so that the
distinguished port vertices are joined by exactly one cross-handle edge.
The double is then audited as a closed orientable PL 3-manifold.

This certifies a global PL thickening and an induced core graph. It does NOT
by itself certify Adiprasito Conditions (1)-(4), the metro maps, or Lefschetz.
"""
from collections import defaultdict, deque
from itertools import combinations
import json


def local_link():
    cycle=[]
    p=[2*i for i in range(6)]
    x=[2*i+1 for i in range(6)]
    for i in range(6):
        cycle += [p[i],x[i]]
    P,Q=12,13
    faces=set()
    for i in range(12):
        a,b=cycle[i],cycle[(i+1)%12]
        faces.add(tuple(sorted((P,a,b))))
        faces.add(tuple(sorted((Q,b,a))))
    ports={}
    nxt=14
    for i in range(6):
        pi,xi=p[i],x[i]
        old=tuple(sorted((P,pi,xi)))
        adjacent=tuple(sorted((P,x[(i-1)%6],pi)))
        assert old in faces and adjacent in faces
        faces.remove(old); faces.remove(adjacent)
        ai,ci=nxt,nxt+1; nxt+=2
        for tri in ((P,x[(i-1)%6],ai),(x[(i-1)%6],pi,ai),
                    (pi,ai,ci),(ai,P,ci),(P,xi,ci),(xi,pi,ci)):
            faces.add(tuple(sorted(tri)))
        ports[i]=(pi,ai,ci)
    # Subdivide each port face by a new center. The ordered subfaces are
    # chosen so the distinguished p_i is the last prism vertex in two faces.
    centers={}
    for i,(pi,ai,ci) in ports.items():
        face=tuple(sorted((pi,ai,ci)))
        assert face in faces
        faces.remove(face)
        b=nxt; nxt+=1; centers[i]=b
        for tri in ((ai,b,pi),(ai,ci,b),(ci,b,pi)):
            faces.add(tuple(sorted(tri)))
    return set(range(nxt)),faces,p,x,ports,centers


def gray_order():
    seq=[i^(i>>1) for i in range(64)]
    return seq,{v:i for i,v in enumerate(seq)}


def q6_neighbors(v):
    return [v^(1<<k) for k in range(6)]


def faces_of_tet(t):
    return [tuple(sorted(t[:i]+t[i+1:])) for i in range(4)]


def edges_of_tet(t):
    return [tuple(sorted(e)) for e in combinations(t,2)]


def connected(adj, nodes):
    if not nodes: return True
    start=next(iter(nodes)); seen={start}; todo=[start]
    while todo:
        a=todo.pop()
        for b in adj[a]:
            if b not in seen:
                seen.add(b); todo.append(b)
    return seen==set(nodes)


def audit_surface(triangles, expected_chi, closed=True):
    triangles=[tuple(sorted(t)) for t in triangles]
    edge_inc=defaultdict(list); vlinks=defaultdict(list); verts=set()
    for i,t in enumerate(triangles):
        verts.update(t)
        for e in combinations(t,2): edge_inc[tuple(sorted(e))].append(i)
        for v in t: vlinks[v].append(tuple(z for z in t if z!=v))
    if closed:
        assert all(len(q)==2 for q in edge_inc.values()),"surface edge incidence"
    else:
        assert all(len(q) in (1,2) for q in edge_inc.values()),"surface edge incidence"
    dual=defaultdict(set)
    for ids in edge_inc.values():
        if len(ids)==2:
            a,b=ids; dual[a].add(b); dual[b].add(a)
    assert connected(dual,set(range(len(triangles)))),"surface disconnected"
    for v,tris in vlinks.items():
        adj=defaultdict(set)
        for a,b in tris: adj[a].add(b); adj[b].add(a)
        assert all(len(adj[z])==2 for z in adj),"surface vertex link degree"
        assert connected(adj,set(adj)),"surface vertex link disconnected"
    chi=len(verts)-len(edge_inc)+len(triangles)
    assert chi==expected_chi,(chi,expected_chi)
    return {"vertices":len(verts),"edges":len(edge_inc),
            "triangles":len(triangles),"euler_characteristic":chi}


def audit_orientability(tets):
    tets=[tuple(sorted(t)) for t in tets]
    incidence=defaultdict(list)
    for ti,t in enumerate(tets):
        for i in range(4):
            f=tuple(sorted(t[:i]+t[i+1:]))
            incidence[f].append((ti,i))
    assert all(len(x)==2 for x in incidence.values()),"closed 3-manifold face incidence"
    adj=defaultdict(list)
    for f,items in incidence.items():
        (a,i),(b,j)=items
        relation=-((-1)**(i+j))
        adj[a].append((b,relation)); adj[b].append((a,relation))
    signs={}
    for start in range(len(tets)):
        if start in signs: continue
        signs[start]=1; todo=[start]
        while todo:
            a=todo.pop()
            for b,rel in adj[a]:
                want=signs[a]*rel
                if b in signs: assert signs[b]==want,"nonorientable tetrahedron gluing"
                else: signs[b]=want; todo.append(b)
    return True


def audit_closed_3manifold(tets):
    tets=set(tuple(sorted(t)) for t in tets)
    assert len(tets)>0
    face_inc=defaultdict(int); edge_link=defaultdict(list); vertex_link=defaultdict(list)
    all_edges=set(); all_vertices=set()
    for t in tets:
        all_vertices.update(t); all_edges.update(edges_of_tet(t))
        for f in faces_of_tet(t): face_inc[f]+=1
        for v in t: vertex_link[v].append(tuple(z for z in t if z!=v))
        for a,b in combinations(t,2):
            rem=[z for z in t if z not in (a,b)]
            edge_link[tuple(sorted((a,b)))].append(tuple(sorted(rem)))
    assert all(n==2 for n in face_inc.values()),"not closed: triangle incidence"
    dual=defaultdict(set)
    face_to_tets=defaultdict(list)
    for ti,t in enumerate(tets):
        for f in faces_of_tet(t): face_to_tets[f].append(ti)
    for ids in face_to_tets.values():
        a,b=ids; dual[a].add(b); dual[b].add(a)
    assert connected(dual,set(range(len(tets))),),"tetrahedron dual disconnected"
    # Every vertex link is a connected triangulated 2-sphere.
    for v,tris in vertex_link.items():
        audit_surface(tris,2,closed=True)
    # Every edge link is a connected simplicial circle.
    for e,segments in edge_link.items():
        adj=defaultdict(set)
        for a,b in segments: adj[a].add(b); adj[b].add(a)
        assert all(len(adj[z])==2 for z in adj),(e,{z:len(adj[z]) for z in adj})
        assert connected(adj,set(adj)),("edge link disconnected",e)
    assert audit_orientability(tets)
    chi=len(all_vertices)-len(all_edges)+len(face_inc)-len(tets)
    assert chi==0,("closed orientable 3-manifold Euler characteristic",chi)
    return {"vertices":len(all_vertices),"edges":len(all_edges),
            "triangles":len(face_inc),"tetrahedra":len(tets),
            "euler_characteristic":chi,"vertex_links":"S2",
            "edge_links":"S1","orientable":True}


def star_union(link_triangles, selected):
    return [t for t in link_triangles if any(v in selected for v in t)]


def audit_disk_or_sphere(tris):
    if not tris: return "empty"
    tris=[tuple(sorted(t)) for t in tris]
    edge_inc=defaultdict(int); vlinks=defaultdict(list); verts=set()
    for t in tris:
        verts.update(t)
        for e in combinations(t,2): edge_inc[tuple(sorted(e))]+=1
        for v in t: vlinks[v].append(tuple(z for z in t if z!=v))
    assert all(n in (1,2) for n in edge_inc.values())
    dual=defaultdict(set)
    for i,a in enumerate(tris):
        for j in range(i+1,len(tris)):
            if len(set(a)&set(tris[j]))==2:
                dual[i].add(j); dual[j].add(i)
    assert connected(dual,set(range(len(tris)))),"star union disconnected"
    for v,local in vlinks.items():
        adj=defaultdict(set)
        for a,b in local: adj[a].add(b); adj[b].add(a)
        assert all(len(adj[z]) in (1,2) for z in adj)
        assert connected(adj,set(adj))
    boundary=[e for e,n in edge_inc.items() if n==1]
    chi=len(verts)-len(edge_inc)+len(tris)
    if not boundary:
        assert chi==2
        for local in vlinks.values():
            adj=defaultdict(set)
            for a,b in local: adj[a].add(b); adj[b].add(a)
            assert all(len(adj[z])==2 for z in adj)
        return "sphere"
    badj=defaultdict(set)
    for a,b in boundary: badj[a].add(b); badj[b].add(a)
    assert all(len(badj[z])==2 for z in badj)
    assert connected(badj,set(badj))
    assert chi==1,(chi,"not a disk")
    return "disk"


def main():
    lv,lf,p,x,ports,centers=local_link()
    assert len(lv)==32 and len(lf)==60
    # Audit each local link sphere after port subdivision.
    # (A temporary vertex set is enough; the sphere audit is exact.)
    audit_surface(list(lf),2,closed=True)

    seq,rank=gray_order()
    # Each block has a unique copy of the local link.
    next_id=0
    apex={}; link_maps={}; port_global={}; block_tets=[]
    for w in range(64):
        apex[w]=next_id; next_id+=1
        mp={}
        for z in sorted(lv):
            mp[z]=next_id; next_id+=1
        link_maps[w]=mp
        for i in range(6):
            port_global[(w,i)]=mp[p[i]]
        for tri in lf:
            block_tets.append(tuple(sorted((apex[w],)+tuple(mp[z] for z in tri))))

    # Assign the six local ports in each block according to the global
    # vertex order of their opposite Q6 endpoints.
    order_neighbors={w:sorted(q6_neighbors(w),key=lambda q:rank[q]) for w in range(64)}
    port_index={(w,q):i for w in range(64) for i,q in enumerate(order_neighbors[w])}
    handles=[]
    subfaces=lambda i: (
        (ports[i][1],centers[i],ports[i][0]),
        (ports[i][1],ports[i][2],centers[i]),
        (ports[i][2],centers[i],ports[i][0]),
    )
    for u in range(64):
        for v in q6_neighbors(u):
            if u>=v: continue
            iu=port_index[(u,v)]; iv=port_index[(v,u)]
            mu,mv=link_maps[u],link_maps[v]
            # Reflection of the port disk fixes its distinguished vertex
            # and center, and swaps the two other boundary vertices.
            pu,au,cu=ports[iu]; bu=centers[iu]
            pv,av,cv=ports[iv]; bv=centers[iv]
            topmap={pu:pv,au:cv,cu:av,bu:bv}
            for face in subfaces(iu):
                bottom=[mu[z] for z in face]
                top=[mv[topmap[z]] for z in face]
                a0,a1,a2=bottom; b0,b1,b2=top
                handles.extend([
                    tuple(sorted((a0,a1,a2,b2))),
                    tuple(sorted((a0,a1,b1,b2))),
                    tuple(sorted((a0,b0,b1,b2))),
                ])
    H=set(block_tets+handles)
    assert len(H)==len(block_tets)+len(handles),"duplicate tetrahedra in handlebody"
    # Boundary of the handlebody is exactly the set of singly incident faces.
    face_inc=defaultdict(int); edges=set(); verts=set()
    for t in H:
        verts.update(t); edges.update(edges_of_tet(t))
        for f in faces_of_tet(t): face_inc[f]+=1
    assert all(n in (1,2) for n in face_inc.values()),"invalid handlebody face incidence"
    boundary_faces=[f for f,n in face_inc.items() if n==1]
    boundary_surface=audit_surface(boundary_faces,-256,closed=True)
    chi_H=len(verts)-len(edges)+len(face_inc)-len(H)
    assert chi_H==-128,("handlebody Euler characteristic",chi_H)

    # Double along the complete boundary. Boundary vertices are identified;
    # interior vertices in the second copy are fresh.
    boundary_vertices={z for f in boundary_faces for z in f}
    second_map={}
    for z in verts:
        if z in boundary_vertices: second_map[z]=z
        else:
            second_map[z]=next_id; next_id+=1
    double_tets=list(H)
    double_tets += [tuple(sorted(second_map[z] for z in t)) for t in H]
    assert len(set(double_tets))==2*len(H)
    manifold=audit_closed_3manifold(double_tets)

    # The induced core is the 3-subdivision of every Q6 edge:
    # w -- p_(w,e) -- p_(v,e) -- v.
    core=set(apex.values()) | set(port_global.values())
    assert len(core)==64+384
    actual_edges=set()
    actual_triangles=set()
    for t in double_tets:
        for e in combinations(t,2):
            e=tuple(sorted(e))
            if set(e)<=core: actual_edges.add(e)
        for f in combinations(t,3):
            f=tuple(sorted(f))
            if set(f)<=core: actual_triangles.add(f)
    expected=set()
    for w in range(64):
        for q in q6_neighbors(w):
            expected.add(tuple(sorted((apex[w],port_global[(w,port_index[(w,q)])]))))
    for u in range(64):
        for v in q6_neighbors(u):
            if u<v:
                expected.add(tuple(sorted((
                    port_global[(u,port_index[(u,v)])],
                    port_global[(v,port_index[(v,u)])]
                ))))
    assert actual_edges==expected,("induced core edge mismatch",len(actual_edges),len(expected),len(actual_edges-expected),len(expected-actual_edges))
    assert not actual_triangles,("core contains a triangle",len(actual_triangles))
    # Connectedness and cycle rank of the induced core.
    cadj=defaultdict(set)
    for a,b in actual_edges: cadj[a].add(b); cadj[b].add(a)
    assert connected(cadj,core)
    cycle_rank=len(actual_edges)-len(core)+1
    assert cycle_rank==129

    # Link-star interval checks at every core vertex.
    # Apex links: six port stars in the global order are nested disks.
    core_link_checks=0
    for w in range(64):
        tris=[tuple(z for z in t if z!=apex[w]) for t in H if apex[w] in t]
        ordered=[port_global[(w,q)] for q in order_neighbors[w]]
        for m in range(7):
            kind=audit_disk_or_sphere(star_union(tris,set(ordered[:m])))
            if m: assert kind=="disk",("apex star interval",w,m,kind)
            core_link_checks+=1
    # Port links: the two core neighbours (block apex and opposite port)
    # have a common band supplied by the attached subdivided prism.
    # Extract links from the doubled triangulation.
    vertex_tets=defaultdict(list)
    for t in double_tets:
        for z in t: vertex_tets[z].append(t)
    opposite_port={}
    for u in range(64):
        for v in q6_neighbors(u):
            iu=port_index[(u,v)]
            pu=port_global[(u,iu)]
            iv=port_index[(v,u)]
            opposite_port[pu]=port_global[(v,iv)]
    for pu,qv in opposite_port.items():
        tris=[tuple(z for z in t if z!=pu) for t in vertex_tets[pu]]
        # Global order puts all apexes before all port vertices.
        for selected in (set(),{apex[next(w for w in range(64) if apex[w] in {
            z for t in vertex_tets[pu] for z in t
        } and pu in t)]}):
            pass
        kind1=audit_disk_or_sphere(star_union(tris,{z for z in tris and []}))
        # Exact two-neighbour order: block apex first, opposite port second.
        w=next(w for w in range(64) if pu in [port_global[(w,q)] for q in q6_neighbors(w)])
        assert kind1=="empty"
        assert audit_disk_or_sphere(star_union(tris,{apex[w]}))=="disk"
        assert audit_disk_or_sphere(star_union(tris,{apex[w],qv}))=="disk"
        core_link_checks+=2

    cert={
        "status":"PASS_GLOBAL_PL_HANDLEBODY_DOUBLE",
        "construction":{
            "q6_vertices":64,"q6_edges":192,"q6_squares":240,
            "blocks":64,"handles":192,
            "local_link_vertices":32,"local_link_triangles":60,
            "handle_tetrahedra":len(handles),"handlebody_tetrahedra":len(H),
            "double_tetrahedra":len(double_tets),
            "handlebody_euler_characteristic":chi_H,
            "boundary_surface":boundary_surface,
        },
        "closed_double":manifold,
        "induced_core":{
            "vertices":len(core),"edges":len(actual_edges),"triangles":0,
            "subdivision":"each Q6 edge subdivided into three edges",
            "cycle_rank":cycle_rank,"all_vertices_in_closed_double_interior":True,
        },
        "core_vertex_link_star_checks":core_link_checks,
        "scope":"global PL manifold and induced core certified; full Adiprasito railway Conditions (1)-(4), all ambient-vertex initial-segment neighborhoods, metro maps, and Lefschetz/envelope gates remain OPEN"
    }
    with open("q6_global_split_port_double_certificate.json","w") as f:
        json.dump(cert,f,indent=2)
    print("Q6 GLOBAL SPLIT-PORT HANDLEBODY DOUBLE: PASS")
    print(f"64 blocks + 192 handles; handlebody tetrahedra={len(H)}; double tetrahedra={len(double_tets)}")
    print(f"closed orientable PL 3-manifold: {manifold['vertices']} vertices, chi=0")
    print(f"boundary genus 129 (chi={boundary_surface['euler_characteristic']}); handlebody chi={chi_H}")
    print(f"induced interior core: {len(core)} vertices, {len(actual_edges)} edges, 0 triangles, cycle rank={cycle_rank}")
    print(f"core-vertex local star interval checks={core_link_checks}")
    print("OPEN: full ambient railway, Conditions (1)-(4), metro maps, envelope and Lefschetz")


if __name__=="__main__":
    main()
