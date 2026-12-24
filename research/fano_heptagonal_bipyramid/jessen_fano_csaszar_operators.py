"""T361: exact operator maps between F8 states, Fano faces and Csaszar complex.

The zero state is an exceptional fixed state. The seven nonzero states are
identified with Z/7 by powers of alpha. All matrices/permutations are exact.
"""
from __future__ import annotations
from itertools import combinations

N=7
A=tuple(tuple(sorted((i,(i+1)%7,(i+3)%7))) for i in range(7))
B=tuple(tuple(sorted((i,(i+2)%7,(i+3)%7))) for i in range(7))
FACES=A+B
EDGES=tuple(combinations(range(7),2))
POWERS=(1,2,4,3,6,7,5)  # 1, alpha, ..., alpha^6 in bit encoding a+2b+4c
STATE_TO_LABEL={state:i for i,state in enumerate(POWERS)}
LABEL_TO_STATE={i:state for i,state in enumerate(POWERS)}

def mul_alpha(x):
    a,b,c=x&1,(x>>1)&1,(x>>2)&1
    return c|((a^c)<<1)|(b<<2)

def inv_nonzero(x):
    if x==0: raise ValueError("zero has no multiplicative inverse")
    y=1
    for _ in range(6): y=mul_alpha(y)
    # x=alpha^i; return alpha^(7-i), found by exact finite lookup.
    powers={p:i for i,p in enumerate(POWERS)}
    return POWERS[(-powers[x])%7]

def state_M(x): return mul_alpha(x)
def state_S(x): return 0 if x==0 else inv_nonzero(x)
def state_translation(x,a): return x^a
def label_R(i): return (i+1)%7
def label_S(i): return (-i)%7

def apply_vertex_perm_to_face(face,perm):
    return tuple(sorted(perm[v] for v in face))

def face_index(face):
    return FACES.index(tuple(sorted(face)))

def induced_face_permutation(perm):
    return tuple(face_index(apply_vertex_perm_to_face(face,perm)) for face in FACES)

def induced_edge_permutation(perm):
    return tuple(EDGES.index(tuple(sorted(perm[v] for v in edge))) for edge in EDGES)

def signed_permutation_matrix(permutation):
    n=len(permutation)
    return tuple(tuple(int(permutation[j]==i) for j in range(n)) for i in range(n))

def boundary_matrix_2():
    # Rows are edges, columns are sorted oriented triangles [a,b,c].
    rows=[]
    for edge in EDGES:
        row=[]
        for a,b,c in FACES:
            coeff=0
            if edge==(b,c): coeff=1
            elif edge==(a,c): coeff=-1
            elif edge==(a,b): coeff=1
            row.append(coeff)
        rows.append(tuple(row))
    return tuple(rows)

def boundary_matrix_1():
    # Rows are vertices, columns are sorted oriented edges [a,b].
    return tuple(tuple((-1 if edge[0]==v else 1 if edge[1]==v else 0)
                       for edge in EDGES) for v in range(7))

def apply_signed_vertex_map_to_edge(edge,perm):
    u,v=edge
    pu,pv=perm[u],perm[v]
    target=tuple(sorted((pu,pv)))
    sign=1 if pu<pv else -1
    return EDGES.index(target),sign

def apply_signed_vertex_map_to_face(face,perm):
    a,b,c=face
    image=(perm[a],perm[b],perm[c])
    inversions=sum(image[i]>image[j] for i,j in ((0,1),(0,2),(1,2)))
    sign=-1 if inversions%2 else 1
    return FACES.index(tuple(sorted(image))),sign

def chain_map_residuals(vertex_perm):
    edge_images=[apply_signed_vertex_map_to_edge(e,vertex_perm) for e in EDGES]
    face_images=[apply_signed_vertex_map_to_face(f,vertex_perm) for f in FACES]
    d1=boundary_matrix_1()
    d2=boundary_matrix_2()
    # Check d1 P1 = P0 d1 and d2 P2 = P1 d2 by applying both to basis cells.
    # Return exact boolean checks via sparse boundary dictionaries.
    def edge_boundary(edge):
        a,b=edge
        return {a:-1,b:1}
    def face_boundary(face):
        a,b,c=face
        return {(b,c):1,(a,c):-1,(a,b):1}
    edge_ok=True
    for j,e in enumerate(EDGES):
        target,sign=edge_images[j]
        lhs={vertex_perm[e[0]]:-1,vertex_perm[e[1]]:1}
        rhs={EDGES[target][0]:-sign,EDGES[target][1]:sign}
        edge_ok &= lhs==rhs
    face_ok=True
    for face,(target,sign) in zip(FACES,face_images):
        lhs={}
        for edge,coeff in face_boundary(face).items():
            image,edge_sign=apply_signed_vertex_map_to_edge(edge,vertex_perm)
            lhs[EDGES[image]]=lhs.get(EDGES[image],0)+coeff*edge_sign
        rhs={edge:coeff*sign for edge,coeff in face_boundary(FACES[target]).items()}
        face_ok &= lhs==rhs
    return bool(edge_ok),bool(face_ok)

def vertex_permutation_for_label_map(map_fn):
    return tuple(map_fn(i) for i in range(7))

def state_operator_permutations():
    # M and S on 8 states; their restrictions induce R and S on labels.
    m_perm=tuple(state_M(x) for x in range(8))
    s_perm=tuple(state_S(x) for x in range(8))
    return m_perm,s_perm

def audit():
    m8,s8=state_operator_permutations()
    r7=vertex_permutation_for_label_map(label_R)
    s7=vertex_permutation_for_label_map(label_S)
    # Verify the coding conjugates M to R and inversion to S on nonzero states.
    coding_M=all(STATE_TO_LABEL[state_M(x)]==label_R(STATE_TO_LABEL[x]) for x in POWERS)
    coding_S=all(STATE_TO_LABEL[state_S(x)]==label_S(STATE_TO_LABEL[x]) for x in POWERS)
    # Face action on A/B blocks.
    face_R=induced_face_permutation(r7)
    face_S=induced_face_permutation(s7)
    expected_R=tuple((i+1)%7 for i in range(7))+tuple(7+(i+1)%7 for i in range(7))
    expected_S=tuple(7+(-i-3)%7 for i in range(7))+tuple((-i-3)%7 for i in range(7))
    # M is F2-linear; inversion S is not additive. Exhibit a counterexample.
    nonadditive_witness=next((x,y) for x in range(1,8) for y in range(1,8)
                             if state_S(x^y)!=(state_S(x)^state_S(y)))
    # Any equivariant map from all eight states to the 7-cycle target under M/R
    # would send fixed 0 to a fixed point of R; R has no fixed point.
    no_fixed_target_points=all(label_R(i)!=i for i in range(7))
    return {
        "state_count":8,"nonzero_state_count":7,"powers":POWERS,
        "M_permutation_8":m8,"S_permutation_8":s8,
        "M_order_7_on_nonzero":all(state_M_n(x,7)==x for x in POWERS),
        "S_involution":all(state_S(state_S(x))==x for x in range(8)),
        "coding_conjugates_M_to_R":coding_M,
        "coding_conjugates_inversion_to_S":coding_S,
        "R_face_permutation":face_R,"S_face_permutation":face_S,
        "R_preserves_each_face_family":face_R==expected_R,
        "S_exchanges_face_families":face_S==expected_S,
        "M_chain_map_degrees_1_2":chain_map_residuals(r7),
        "S_chain_map_degrees_1_2":chain_map_residuals(s7),
        "inversion_not_F2_linear_witness":nonadditive_witness,
        "no_equivariant_extension_to_all_8_states":no_fixed_target_points,
        "translation_witnesses":{a:state_translation(a,a) for a in range(1,8)},
    }

def state_M_n(x,n):
    for _ in range(n): x=state_M(x)
    return x

if __name__=="__main__":
    for key,value in audit().items(): print(f"{key}: {value}")
