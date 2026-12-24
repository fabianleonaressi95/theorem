"""Exact finite audit of the cyclic Fano pair and Csaszar torus."""
from __future__ import annotations
from collections import defaultdict, deque
from itertools import combinations

N=7
VERTICES=tuple(range(N))
A_FACES=tuple(tuple(sorted((i,(i+1)%N,(i+3)%N))) for i in VERTICES)
B_FACES=tuple(tuple(sorted((i,(i+2)%N,(i+3)%N))) for i in VERTICES)
FACES=A_FACES+B_FACES
EDGES=tuple(combinations(VERTICES,2))
# Encode a+b*alpha+c*alpha^2 by a+2b+4c.
ALPHA_MULTIPLICATION_MATRIX=((0,0,1),(1,0,1),(0,1,0))

def rotate_vertex(i): return (i+1)%N
def reflect_vertex(i): return (-i)%N
def rotate_face(face): return tuple(sorted(rotate_vertex(i) for i in face))
def reflect_face(face): return tuple(sorted(reflect_vertex(i) for i in face))

def field_multiply_alpha(encoded):
    a,b,c=encoded&1,(encoded>>1)&1,(encoded>>2)&1
    return c|((a^c)<<1)|(b<<2)

def field_power_table():
    out=[]; x=1
    for _ in range(7):
        out.append(x); x=field_multiply_alpha(x)
    return tuple(out)

def edge_face_incidence():
    incidence=defaultdict(list)
    for fi,face in enumerate(FACES):
        for edge in combinations(face,2): incidence[edge].append(fi)
    return incidence

def vertex_link(vertex):
    adjacency=defaultdict(set)
    for face in FACES:
        if vertex in face:
            x,y=(u for u in face if u!=vertex)
            adjacency[x].add(y); adjacency[y].add(x)
    return adjacency

def oriented_face_signs():
    incidence=defaultdict(list)
    for fi,(a,b,c) in enumerate(FACES):
        for edge,coefficient in (((b,c),1),((a,c),-1),((a,b),1)):
            incidence[edge].append((fi,coefficient))
    constraints=defaultdict(list)
    for edge,entries in incidence.items():
        if len(entries)!=2: raise AssertionError(f"edge {edge} has {len(entries)} incident faces")
        (f,cf),(g,cg)=entries
        relative=-cf*cg
        constraints[f].append((g,relative)); constraints[g].append((f,relative))
    signs={}
    for root in range(len(FACES)):
        if root in signs: continue
        signs[root]=1; queue=deque([root])
        while queue:
            face=queue.popleft()
            for neighbor,relative in constraints[face]:
                required=signs[face]*relative
                if neighbor in signs:
                    if signs[neighbor]!=required: raise ValueError("orientation constraints inconsistent")
                else:
                    signs[neighbor]=required; queue.append(neighbor)
    return tuple(signs[i] for i in range(len(FACES)))

def link_is_single_cycle(vertex):
    adjacency=vertex_link(vertex); expected=set(VERTICES)-{vertex}
    if set(adjacency)!=expected or any(len(adjacency[u])!=2 for u in expected): return False
    seen=set(); queue=[next(iter(expected))]
    while queue:
        u=queue.pop()
        if u in seen: continue
        seen.add(u); queue.extend(adjacency[u]-seen)
    return seen==expected

def audit():
    incidence=edge_face_incidence(); signs=oriented_face_signs()
    return {
        "vertices":len(VERTICES),"edges":len(EDGES),"faces":len(FACES),
        "distinct_faces":len(set(FACES)),
        "edge_face_degrees":sorted({len(v) for v in incidence.values()}),
        "link_cycles":all(link_is_single_cycle(v) for v in VERTICES),
        "orientable":len(signs)==len(FACES),"orientation_signs":signs,
        "euler_characteristic":len(VERTICES)-len(EDGES)+len(FACES),
        "reflection_exchange":all(reflect_face(A_FACES[i])==B_FACES[(-i-3)%N] for i in VERTICES),
        "rotation_preserves_A":all(rotate_face(A_FACES[i])==A_FACES[(i+1)%N] for i in VERTICES),
        "rotation_preserves_B":all(rotate_face(B_FACES[i])==B_FACES[(i+1)%N] for i in VERTICES),
        "field_power_table":field_power_table(),
    }

if __name__=="__main__":
    for key,value in audit().items(): print(f"{key}: {value}")
