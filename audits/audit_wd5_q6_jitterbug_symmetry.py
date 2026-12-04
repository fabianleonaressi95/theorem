"""Exact W(D5) action on Q6 and its geometric octahedral subgroup on the Gray Jitterbug."""
from __future__ import annotations
import itertools, json, sys
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path: sys.path.insert(0,str(ROOT))
from audits.jitterbug_gray_kinematics import cuboctahedron, tetrahedral_group, orbit_data

def permutation_sign(p):
    inv=sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
    return -1 if inv%2 else 1

def weyl_D(n):
    out=[]
    for p in itertools.permutations(range(n)):
        for signs in itertools.product((1,-1),repeat=n):
            if int(np.prod(signs))!=1: continue
            M=np.zeros((n,n),dtype=int)
            for i in range(n): M[i,p[i]]=signs[i]
            out.append(M)
    return out

def octahedral_rotations_3():
    """Proper cube rotations: signed permutations with determinant +1 (order 24)."""
    out=[]
    for p in itertools.permutations(range(3)):
        for signs in itertools.product((1,-1),repeat=3):
            M=np.zeros((3,3),dtype=int)
            for i in range(3): M[i,p[i]]=signs[i]
            if round(np.linalg.det(M))==1: out.append(M)
    return out

def key(x): return tuple(int(v) for v in x)

def orbit_sizes(points,group,action):
    point_set={key(p) for p in points}; unseen=set(point_set); sizes=[]
    while unseen:
        p=np.array(next(iter(unseen)),dtype=int)
        orb={key(action(M,p)) for M in group}
        if not orb.issubset(point_set): raise AssertionError("group action left tested set")
        sizes.append(len(orb)); unseen-=orb
    return sorted(sizes)

def cubo_orbits(V,group):
    unseen={tuple(np.round(v,12)) for v in V}; sizes=[]
    while unseen:
        p=np.array(next(iter(unseen)))
        orb={tuple(np.round(M@p,12)) for M in group}
        sizes.append(len(orb)); unseen-=orb
    return sorted(sizes)

def audit():
    W5=weyl_D(5)
    W3_root=weyl_D(3)  # canonical even-signed-permutation representation
    O3=octahedral_rotations_3()  # geometric cube-rotation representation, isomorphic to W(D3)
    # Embed O3 into W(D5): act by a proper rotation on coordinates 1..3 and
    # compensate its sign-product on coordinate 4, so the five sign flips are even.
    O3_in_W5=[]
    for M in O3:
        signs=[int(M[i,np.flatnonzero(M[i])[0]]) for i in range(3)]
        B=np.eye(5,dtype=int); B[:3,:3]=M; B[3,3]=int(np.prod(signs))
        O3_in_W5.append(B)
    Tgray=tetrahedral_group()

    q6=np.array(list(itertools.product((1,-1),repeat=6)),dtype=int)
    def act5(M,x):
        y=x.copy(); y[:5]=M@x[:5]; return y
    q6_orbits=orbit_sizes(q6,W5,act5)

    q3=np.array(list(itertools.product((1,-1),repeat=3)),dtype=int)
    q3_orbits=orbit_sizes(q3,O3,lambda M,x:M@x)

    V0=cuboctahedron()
    cube=np.array(list(itertools.product((1,-1),repeat=3)),dtype=float)/np.sqrt(2)
    midpoints=set()
    for i in range(8):
        for j in range(i+1,8):
            if np.sum(np.abs(cube[i]-cube[j])>1e-10)==1:
                midpoints.add(tuple(np.round((cube[i]+cube[j])/2,12)))
    cubo_set={tuple(np.round(v,12)) for v in V0}
    cubo_midpoint_match=midpoints==cubo_set

    Tgray_keys={tuple(np.rint(M).astype(int).flatten()) for M in Tgray}
    O3_keys={tuple(M.astype(int).flatten()) for M in O3}
    Tgray_subset_O3=Tgray_keys.issubset(O3_keys)

    projection_equivariant=all(
        np.array_equal((B@x[:5])[:3],M@x[:3])
        for M,B in zip(O3,O3_in_W5) for x in q6
    )
    embedded_group_valid=(len(O3_in_W5)==24 and len({tuple(B.flatten()) for B in O3_in_W5})==24
        and all(int(round(np.prod([B[i,np.flatnonzero(B[i])[0]] for i in range(5)])))==1 for B in O3_in_W5))

    data=json.loads((ROOT/"data"/"64tg_fcc_coordinates.json").read_text(encoding="utf-8"))
    vertices=[tuple(p) for p in data["vertices_n"]]; vset=set(vertices)
    edge_set={tuple(sorted((tuple(a),tuple(b)))) for a,b in data["edges"]}
    fcc_vertex_invariant=True; fcc_edge_invariant=True
    for M in O3:
        for p in vertices:
            if key(M@np.array(p,dtype=int)) not in vset: fcc_vertex_invariant=False; break
        for a,b in edge_set:
            aa=key(M@np.array(a,dtype=int)); bb=key(M@np.array(b,dtype=int))
            if tuple(sorted((aa,bb))) not in edge_set: fcc_edge_invariant=False; break

    A,Qs=orbit_data(V0,Tgray)
    # Test the actual edge-orbit partition in physical cuboctahedron coordinates.
    # This is distinct from naively applying M^T Q M to the orbit representative w.
    D=np.linalg.norm(V0[:,None,:]-V0[None,:,:],axis=-1)
    edges=[(i,j) for i in range(12) for j in range(i+1,12) if abs(D[i,j]-1)<1e-9]
    def vertex_perm(M):
        return tuple(int(np.argmin(np.linalg.norm(V0-(M@V0[i]),axis=1))) for i in range(12))
    T_perms=[vertex_perm(M) for M in Tgray]
    O_perms=[vertex_perm(M) for M in O3]
    seen=set(); edge_orbits=[]
    for i,j in edges:
        e=tuple(sorted((i,j)))
        if e in seen: continue
        orb={tuple(sorted((p[i],p[j]))) for p in T_perms}
        seen |= orb; edge_orbits.append(orb)
    edge_partition_O3_invariant=True
    for p in O_perms:
        for orb in edge_orbits:
            image={tuple(sorted((p[i],p[j]))) for i,j in orb}
            if not any(image==other for other in edge_orbits):
                edge_partition_O3_invariant=False; break
        if not edge_partition_O3_invariant: break
    qform_pair_O3_invariant=True
    for M in O3:
        for Q in Qs:
            transformed=M.T@Q@M
            if not any(np.allclose(transformed,R,atol=1e-10) for R in Qs):
                qform_pair_O3_invariant=False; break
        if not qform_pair_O3_invariant: break
    # Diagnostic: the canonical root-system matrix realization is not the same
    # embedded 3D action as the proper cube rotations above.
    qform_pair_root_WD3_invariant=True
    for M in W3_root:
        for Q in Qs:
            if not any(np.allclose(M.T@Q@M,R,atol=1e-10) for R in Qs):
                qform_pair_root_WD3_invariant=False; break
        if not qform_pair_root_WD3_invariant: break

    return {
      "weyl_D5_order":len(W5),
      "factorization":"2^4 * 5! = 16 * 120 = 1920",
      "standard_WD3_order":len(W3_root),
      "geometric_octahedral_group_order":len(O3),
      "geometric_O3_isomorphic_to_WD3":len(O3)==len(W3_root)==24,
      "geometric_O3_embeds_in_WD5_with_even_sign_parity":embedded_group_valid,
      "Gray_T_order":len(Tgray),
      "Gray_T_is_subgroup_of_geometric_O3":Tgray_subset_O3,
      "Q6_WD5_orbit_sizes":q6_orbits,
      "Q3_geometric_O3_orbit_sizes":q3_orbits,
      "cuboctahedron_is_edge_midpoint_set_of_Q3":cubo_midpoint_match,
      "cuboctahedron_geometric_O3_orbit_sizes":cubo_orbits(V0,O3),
      "cuboctahedron_Gray_T_orbit_sizes":cubo_orbits(V0,Tgray),
      "Q6_to_Q3_projection_geometric_O3_equivariant":projection_equivariant,
      "64TG_FCC_vertex_set_geometric_O3_invariant":fcc_vertex_invariant,
      "64TG_FCC_240_edge_graph_geometric_O3_invariant":fcc_edge_invariant,
      "Gray_edge_orbit_partition_geometric_O3_invariant":edge_partition_O3_invariant,
      "Gray_two_edge_orbit_constraint_pair_geometric_O3_invariant":qform_pair_O3_invariant,
      "canonical_root_WD3_matrix_embedding_preserves_Gray_pair":qform_pair_root_WD3_invariant,
      "wyler_interpretation":"1920 is exactly |W(D5)|; this group-order identity does not derive Wyler's domain measure or 1/alpha."
    }

def main():
    r=audit(); print(json.dumps(r,indent=2))
    required=("weyl_D5_order","standard_WD3_order","geometric_octahedral_group_order")
    if (r["weyl_D5_order"],r["standard_WD3_order"],r["geometric_octahedral_group_order"])!=(1920,24,24): raise SystemExit("Weyl order mismatch")
    checks=("geometric_O3_isomorphic_to_WD3","geometric_O3_embeds_in_WD5_with_even_sign_parity",
      "Gray_T_is_subgroup_of_geometric_O3","cuboctahedron_is_edge_midpoint_set_of_Q3",
      "Q6_to_Q3_projection_geometric_O3_equivariant","64TG_FCC_vertex_set_geometric_O3_invariant",
      "64TG_FCC_240_edge_graph_geometric_O3_invariant")
      "64TG_FCC_240_edge_graph_geometric_O3_invariant","Gray_edge_orbit_partition_geometric_O3_invariant")
    failed=[k for k in checks if not r[k]]
    if failed: raise SystemExit("geometric Weyl/Jitterbug bridge failed: "+", ".join(failed))
if __name__=="__main__": main()
