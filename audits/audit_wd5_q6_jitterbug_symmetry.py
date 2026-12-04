"""Exact Weyl-group bridge Q6 -> W(D5) -> W(D3) -> Gray's Jitterbug symmetry."""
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
    """W(D_n): signed permutations with an even number of sign changes."""
    out=[]
    for p in itertools.permutations(range(n)):
        for signs in itertools.product((1,-1),repeat=n):
            if int(np.prod(signs))!=1: continue
            M=np.zeros((n,n),dtype=int)
            for i in range(n): M[i,p[i]]=signs[i]
            out.append(M)
    return out

def key(x): return tuple(int(v) for v in x)

def orbit_sizes(points, group, action):
    unseen={key(p) for p in points}; sizes=[]
    while unseen:
        p=np.array(next(iter(unseen)),dtype=int)
        orb={key(action(M,p)) for M in group}
        if not orb.issubset({key(q) for q in points}):
            raise AssertionError("group action left the tested vertex set")
        sizes.append(len(orb)); unseen-=orb
    return sorted(sizes)

def audit():
    W5=weyl_D(5)
    W3=weyl_D(3)
    W3_in_5=[]
    for M in W3:
        B=np.eye(5,dtype=int); B[:3,:3]=M
        W3_in_5.append(B)
    W3_det_plus=[M for M in W3 if round(np.linalg.det(M))==1]
    Tgray=tetrahedral_group()

    q6=np.array(list(itertools.product((1,-1),repeat=6)),dtype=int)
    def act5(M,x):
        y=x.copy(); y[:5]=M@x[:5]; return y
    q6_orbits=orbit_sizes(q6,W5,act5)

    q3=np.array(list(itertools.product((1,-1),repeat=3)),dtype=int)
    q3_orbits=orbit_sizes(q3,W3,lambda M,x:M@x)

    V0=cuboctahedron()
    # Cube Q3 has vertices +/-1/sqrt(2); its 12 edge midpoints are the cuboctahedron.
    cube=np.array(list(itertools.product((1,-1),repeat=3)),dtype=float)/np.sqrt(2)
    midpoints=set()
    for i in range(8):
        for j in range(i+1,8):
            if np.sum(np.abs(cube[i]-cube[j])>1e-10)==1:
                midpoints.add(tuple(np.round((cube[i]+cube[j])/2,12)))
    cubo_set={tuple(np.round(v,12)) for v in V0}
    cubo_midpoint_match=midpoints==cubo_set

    def orbit_cubo(group):
        unseen={tuple(np.round(v,12)) for v in V0}; sizes=[]
        while unseen:
            p=np.array(next(iter(unseen)))
            orb={tuple(np.round(M@p,12)) for M in group}
            sizes.append(len(orb)); unseen-=orb
        return sorted(sizes)
    cubo_orbits_W3=orbit_cubo(W3)
    cubo_orbits_T=orbit_cubo(Tgray)

    gray_keys={tuple(np.rint(M).astype(int).flatten()) for M in Tgray}
    wd3_rot_keys={tuple(M.astype(int).flatten()) for M in W3_det_plus}
    gray_T_equals_WD3_det_plus=gray_keys==wd3_rot_keys

    # Q6 -> Q3 projection is equivariant for the embedded W(D3) subgroup.
    projection_equivariant=all(
        np.array_equal((B@x[:5])[:3], M@x[:3])
        for M,B in zip(W3,W3_in_5) for x in q6
    )

    # The 63-vertex FCC graph used by 64-TG is invariant under this W(D3) action.
    data=json.loads((ROOT/"data"/"64tg_fcc_coordinates.json").read_text(encoding="utf-8"))
    vertices=[tuple(p) for p in data["vertices_n"]]
    vset=set(vertices); edge_set={tuple(sorted((tuple(a),tuple(b)))) for a,b in data["edges"]}
    fcc_vertex_invariant=True; fcc_edge_invariant=True
    for M in W3:
        for p in vertices:
            if key(M@np.array(p,dtype=int)) not in vset:
                fcc_vertex_invariant=False; break
        for a,b in edge_set:
            aa=key(M@np.array(a,dtype=int)); bb=key(M@np.array(b,dtype=int))
            if tuple(sorted((aa,bb))) not in edge_set:
                fcc_edge_invariant=False; break

    # The two T-edge-orbit quadratic forms are preserved as an unordered pair by W(D3).
    A,Qs=orbit_data(V0,Tgray)
    qform_pair_invariant=True
    for M in W3:
        transformed=[M.T@Q@M for Q in Qs]
        matched=[]
        for Q in transformed:
            matched.append(any(np.allclose(Q,R,atol=1e-10) for R in Qs))
        if not all(matched): qform_pair_invariant=False; break

    result={
      "weyl_D5_order":len(W5),
      "factorization":"2^4 * 5! = 16 * 120 = 1920",
      "weyl_D3_order":len(W3),
      "embedded_WD3_is_subgroup_of_WD5":len(W3_in_5)==24 and all(any(np.array_equal(B,C) for C in [np.block([[M,np.zeros((3,2),dtype=int)],[np.zeros((2,3),dtype=int),np.eye(2,dtype=int)]]) for M in W3]) for B in W3_in_5),
      "tetrahedral_rotation_subgroup_order":len(W3_det_plus),
      "Gray_T_equals_det_plus_WD3":gray_T_equals_WD3_det_plus,
      "Q6_WD5_orbit_sizes":q6_orbits,
      "Q3_WD3_orbit_sizes":q3_orbits,
      "cuboctahedron_is_edge_midpoint_set_of_Q3":cubo_midpoint_match,
      "cuboctahedron_WD3_orbit_sizes":cubo_orbits_W3,
      "cuboctahedron_Gray_T_orbit_sizes":cubo_orbits_T,
      "Q6_to_Q3_projection_WD3_equivariant":projection_equivariant,
      "64TG_FCC_vertex_set_WD3_invariant":fcc_vertex_invariant,
      "64TG_FCC_240_edge_graph_WD3_invariant":fcc_edge_invariant,
      "Gray_two_edge_orbit_constraint_pair_WD3_invariant":qform_pair_invariant,
      "wyler_interpretation":"1920 is exactly |W(D5)|; identifying this group order does not derive Wyler's domain measure or 1/alpha."
    }
    return result

def main():
    report=audit(); print(json.dumps(report,indent=2))
    if report["weyl_D5_order"]!=1920 or report["weyl_D3_order"]!=24: raise SystemExit("Weyl group order mismatch")
    if report["tetrahedral_rotation_subgroup_order"]!=12 or not report["Gray_T_equals_det_plus_WD3"]: raise SystemExit("Gray tetrahedral subgroup mismatch")
    if not report["cuboctahedron_is_edge_midpoint_set_of_Q3"] or report["cuboctahedron_WD3_orbit_sizes"]!=[12]: raise SystemExit("Q3/cuboctahedron orbit bridge failed")
    if not report["Q6_to_Q3_projection_WD3_equivariant"]: raise SystemExit("projection equivariance failed")
    if not report["64TG_FCC_vertex_set_WD3_invariant"] or not report["64TG_FCC_240_edge_graph_WD3_invariant"]: raise SystemExit("FCC graph symmetry failed")
    if not report["Gray_two_edge_orbit_constraint_pair_WD3_invariant"]: raise SystemExit("Gray constraint-pair symmetry failed")
if __name__=="__main__": main()
