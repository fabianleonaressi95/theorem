#!/usr/bin/env python3
"""Exact local star-band certificate for the Q6 split-port link sphere.

The six railway-direction vertices p_i are independent. Their closed stars
are nested in Gray-neighbour order: every initial or terminal interval has a
disk as its union. Consecutive stars overlap in the edge Q-x_i, which is the
local band absent from the disjoint-full-star model.

This is a local link certificate only. It does not construct the outer collar
or the global 64-block/192-handle railway.
"""
from collections import defaultdict
from itertools import combinations
import json


def build():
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
    return set(range(nxt)),faces,p,x,ports,Q


def audit_sphere(vertices,faces):
    faces=sorted(faces)
    used={v for f in faces for v in f}
    assert used==set(vertices)
    edge_inc=defaultdict(list); vlinks=defaultdict(list)
    for fi,f in enumerate(faces):
        for e in combinations(f,2): edge_inc[tuple(sorted(e))].append(fi)
        for v in f: vlinks[v].append(tuple(z for z in f if z!=v))
    assert all(len(ids)==2 for ids in edge_inc.values())
    dual=defaultdict(set)
    for a,b in edge_inc.values():
        dual[a].add(b); dual[b].add(a)
    seen={0}; todo=[0]
    while todo:
        a=todo.pop()
        for b in dual[a]:
            if b not in seen: seen.add(b); todo.append(b)
    assert seen==set(range(len(faces)))
    for v,tris in vlinks.items():
        adj=defaultdict(set)
        for a,b in tris: adj[a].add(b); adj[b].add(a)
        assert all(len(adj[z])==2 for z in adj)
        st=next(iter(adj)); seen_v={st}; todo=[st]
        while todo:
            a=todo.pop()
            for b in adj[a]:
                if b not in seen_v: seen_v.add(b); todo.append(b)
        assert seen_v==set(adj)
    chi=len(vertices)-len(edge_inc)+len(faces)
    assert chi==2
    return {"vertices":len(vertices),"edges":len(edge_inc),
            "triangles":len(faces),"euler_characteristic":chi,
            "triangle_dual_connected":True,"vertex_links":"circles"}


def disk_certificate(faces):
    if not faces:
        return {"empty":True,"triangles":0,"euler_characteristic":0,
                "boundary_edges":0}
    edge_inc=defaultdict(int); vtris=defaultdict(list); verts=set()
    for tri in faces:
        verts.update(tri)
        for e in combinations(tri,2): edge_inc[tuple(sorted(e))]+=1
        for v in tri: vtris[v].append(tuple(z for z in tri if z!=v))
    assert all(n in (1,2) for n in edge_inc.values())
    # Triangle adjacency through full edges is connected.
    tadj=defaultdict(set)
    for i,a in enumerate(faces):
        for j in range(i+1,len(faces)):
            if len(set(a)&set(faces[j]))==2:
                tadj[i].add(j); tadj[j].add(i)
    seen={0}; todo=[0]
    while todo:
        a=todo.pop()
        for b in tadj[a]:
            if b not in seen: seen.add(b); todo.append(b)
    assert seen==set(range(len(faces)))
    # Vertex links in a PL disk are connected paths or circles.
    for v,tris in vtris.items():
        adj=defaultdict(set)
        for a,b in tris: adj[a].add(b); adj[b].add(a)
        assert all(len(adj[z]) in (1,2) for z in adj)
        st=next(iter(adj)); sv={st}; todo=[st]
        while todo:
            a=todo.pop()
            for b in adj[a]:
                if b not in sv: sv.add(b); todo.append(b)
        assert sv==set(adj)
        deg=[len(adj[z]) for z in adj]
        assert all(d==2 for d in deg) or (deg.count(1)==2 and all(d in (1,2) for d in deg))
    boundary=[e for e,n in edge_inc.items() if n==1]
    badj=defaultdict(set)
    for a,b in boundary: badj[a].add(b); badj[b].add(a)
    assert all(len(z)==2 for z in badj.values())
    st=next(iter(badj)); sb={st}; todo=[st]
    while todo:
        a=todo.pop()
        for b in badj[a]:
            if b not in sb: sb.add(b); todo.append(b)
    assert sb==set(badj)
    chi=len(verts)-len(edge_inc)+len(faces)
    assert chi==1,chi
    return {"empty":False,"triangles":len(faces),
            "vertices":len(verts),"edges":len(edge_inc),
            "euler_characteristic":chi,"boundary_edges":len(boundary),
            "connected":True,"boundary":"one circle","vertex_links":"intervals/circles"}


def star_union(all_faces,selected):
    return sorted(f for f in all_faces if any(v in selected for v in f))


def main():
    vertices,face_set,p,x,ports,Q=build()
    faces=sorted(face_set)
    sphere=audit_sphere(vertices,faces)
    pverts=set(p)
    edges={tuple(sorted(e)) for f in faces for e in combinations(f,2)}
    assert len(pverts)==6
    for i in range(6):
        for j in range(i+1,6):
            assert tuple(sorted((p[i],p[j]))) not in edges
        assert tuple(sorted(ports[i])) in face_set
    for i in range(6):
        common=set()
        si={f for f in faces if p[i] in f}
        sj={f for f in faces if p[(i+1)%6] in f}
        common_vertices={v for f in si for v in f}&{v for f in sj for v in f}
        common_edges={e for f in si for e in combinations(f,2)} & {e for f in sj for e in combinations(f,2)}
        assert common_vertices=={Q,x[i]},(i,common_vertices)
        assert common_edges=={tuple(sorted((Q,x[i])))},(i,common_edges)
        assert not (si&sj)
    rows=[]
    for m in range(7):
        left=star_union(faces,set(p[:m]))
        right=star_union(faces,set(p[m:]))
        L=disk_certificate(left) if left else disk_certificate([])
        R=disk_certificate(right) if right else disk_certificate([])
        rows.append({"cut":m,"selected_ports":list(range(m)),
                     "later_ports":list(range(m,6)),
                     "selected_star_union":L,"later_star_union":R})
    cert={
        "status":"PASS_LOCAL_NESTED_STAR_BANDS",
        "sphere":sphere,
        "ports":{"count":6,"pairwise_vertex_disjoint_corner_triangles":True,
                 "port_vertices_independent":True},
        "consecutive_star_intersections":{
            "count":6,"intersection":"exactly the edge Q-x_i",
            "forms_local_band":True},
        "interval_cuts":rows,
        "verified_nonempty_disk_unions":12,
        "scope":"local link only; global collar, handle gluing, Conditions (1)-(3), and envelope identity remain OPEN"
    }
    with open("q6_split_port_star_band_certificate.json","w") as f:
        json.dump(cert,f,indent=2)
    print("Q6 SPLIT-PORT NESTED STAR-BAND CERTIFICATE: PASS")
    print(f"local link S2: {sphere['vertices']} vertices, {sphere['edges']} edges, {sphere['triangles']} triangles")
    print("six independent direction vertices; six disjoint corner port triangles")
    print("each consecutive pair of direction stars intersects exactly in edge Q-x_i")
    print("all 7 initial/suffix cuts checked; 12 nonempty star unions are PL disks")
    print("OPEN: global outer collar, handle gluing, railway and degree-two envelope")


if __name__=="__main__":
    main()
