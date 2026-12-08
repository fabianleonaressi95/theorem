#!/usr/bin/env python3
"""Local split-port sphere template: a triangulated S2 with six independent
port vertices u_i and connectors x_i joining consecutive port vertices.
Each attaching port is a proper corner disk, not the full closed star.
This is a local model only, not a global Q6 railway certificate.
"""
from collections import defaultdict
from itertools import combinations
import json

def build():
    cycle=[]
    u=[2*i for i in range(6)]
    x=[2*i+1 for i in range(6)]
    for i in range(6): cycle += [u[i],x[i]]
    P,Q=12,13
    faces=set()
    for i in range(12):
        a,b=cycle[i],cycle[(i+1)%12]
        faces.add(tuple(sorted((P,a,b))))
        faces.add(tuple(sorted((Q,b,a))))
    ports={}
    nxt=14
    for i in range(6):
        ui,xi=u[i],x[i]
        old=tuple(sorted((P,ui,xi)))
        adjacent=tuple(sorted((P,x[(i-1)%6],ui)))
        assert old in faces and adjacent in faces
        faces.remove(old)
        faces.remove(adjacent)
        ai,ci=nxt,nxt+1
        nxt+=2
        # Split the shared edge P-ui on both incident top faces.
        for tri in ((P,x[(i-1)%6],ai),(x[(i-1)%6],ui,ai),
                    (ui,ai,ci),(ai,P,ci),(P,xi,ci),(xi,ui,ci)):
            faces.add(tuple(sorted(tri)))
        ports[i]=(ui,ai,ci)
    return set(range(nxt)),faces,u,x,ports

def audit_surface(vertices,faces):
    edge_inc=defaultdict(int)
    vlinks=defaultdict(list)
    for f in faces:
        for e in combinations(f,2): edge_inc[tuple(sorted(e))]+=1
        for v in f: vlinks[v].append(tuple(z for z in f if z!=v))
    assert set(edge_inc.values())=={2}
    for v,tris in vlinks.items():
        adj=defaultdict(set)
        for a,b in tris: adj[a].add(b); adj[b].add(a)
        assert all(len(adj[z])==2 for z in adj),(v,adj)
        start=next(iter(adj)); seen={start}; todo=[start]
        while todo:
            z=todo.pop()
            for y in adj[z]:
                if y not in seen: seen.add(y); todo.append(y)
        assert seen==set(adj),(v,"disconnected vertex link")
    chi=len(vertices)-len(edge_inc)+len(faces)
    assert chi==2,chi
    return {"vertices":len(vertices),"edges":len(edge_inc),
            "triangles":len(faces),"euler_characteristic":chi,
            "edge_links":"circles","vertex_links":"circles"}

def main():
    V,F,u,x,ports=build()
    surface=audit_surface(V,F)
    pverts=[set(z) for z in ports.values()]
    for i in range(6):
        for j in range(i+1,6): assert pverts[i].isdisjoint(pverts[j])
    edges={tuple(sorted(e)) for f in F for e in combinations(f,2)}
    for i in range(6):
        j=(i+1)%6
        assert tuple(sorted((u[i],u[j]))) not in edges
        assert tuple(sorted((u[i],x[i]))) in edges
        assert tuple(sorted((u[j],x[i]))) in edges
        assert x[i] not in pverts[i] and x[i] not in pverts[j]
    cert={"status":"LOCAL_SPLIT_PORT_TEMPLATE_PASS","surface":surface,
          "port_vertices":u,"connectors":x,
          "ports":{str(i):list(ports[i]) for i in range(6)},
          "checks":{"six_disjoint_port_disks":True,
                    "port_vertices_independent":True,
                    "consecutive_pairs_share_external_connectors":True},
          "scope":"local S2 only; global 64-link gluing, 192 handles, manifold and railway checks remain open"}
    with open("q6_split_port_local_template.json","w") as f: json.dump(cert,f,indent=2)
    print("Q6 SPLIT-PORT LOCAL SPHERE TEMPLATE: PASS")
    print(f"S2: {surface['vertices']} vertices, {surface['edges']} edges, {surface['triangles']} triangles, chi=2")
    print("6 disjoint port disks; 6 connector vertices outside adjacent ports")
    print("port vertices independent; consecutive pairs share common connectors")
    print("OPEN: coherent 64-link/192-handle gluing and global railway")

if __name__=="__main__": main()
