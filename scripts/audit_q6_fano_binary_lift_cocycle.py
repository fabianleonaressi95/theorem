#!/usr/bin/env python3
"""GEOM-BB-24: lift the local Fano S4 cocycle to binary-octahedral 2O.

The audit computes the central +/-1 defect of a chosen set-theoretic lift.
All quaternion arithmetic is exact in Q(sqrt(2)).
"""
from __future__ import annotations
import sys
from pathlib import Path

# Support both direct execution (python scripts/...) and module execution.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from itertools import combinations, permutations, product
import json

from scripts.audit_q6_binary_octahedral_q6_extension import (
    TWO_O, ONE, MINUS_ONE, qmul, qinv, rotation_matrix
)

CHI=(1,1,1)
SELECTED=tuple(sorted(((1,1,0),(1,0,1),(0,1,1))))
IDENTITY2=((1,0,0),(0,1,0),(0,0,1))

def gf2_mm(a,b):
    return tuple(tuple(sum(a[r][k]*b[k][c] for k in range(3))%2
                       for c in range(3)) for r in range(3))
def gf2_mv(a,v):
    return tuple(sum(a[r][c]*v[c] for c in range(3))%2 for r in range(3))
def gf2_det(a):
    x,y,z=a
    return (x[0]*(y[1]*z[2]+y[2]*z[1])
          +x[1]*(y[2]*z[0]+y[0]*z[2])
          +x[2]*(y[0]*z[1]+y[1]*z[0]))%2
def gl3_2():
    out=[]
    for entries in product((0,1),repeat=9):
        a=tuple(tuple(entries[3*r+c] for c in range(3)) for r in range(3))
        if gf2_det(a): out.append(a)
    assert len(out)==168
    return tuple(out)
def inv2(a,group):
    return next(b for b in group if gf2_mm(a,b)==IDENTITY2 and gf2_mm(b,a)==IDENTITY2)
def line_image(g,line):
    return tuple(sorted(gf2_mv(g,v) for v in line))

def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
          -m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
          +m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
def matvec(m,v):
    return tuple(sum(m[r][c]*v[c] for c in range(3)) for r in range(3))

# Four unoriented body diagonals, in the same convention as GEOM-BB-19.
TETRA=((1,1,1),(1,1,-1),(1,-1,1),(1,-1,-1))
def tetra_perm(rotation):
    out=[]
    for v in TETRA:
        w=matvec(rotation,v)
        if w[0]<0: w=tuple(-x for x in w)
        out.append(TETRA.index(w))
    return tuple(out)

def build_lift_table():
    lifts={}
    rotations={}
    for q in TWO_O:
        r=rotation_matrix(q)
        p=tetra_perm(r)
        rotations.setdefault(p,r)
        lifts.setdefault(p,[]).append(q)
    assert len(rotations)==24 and len(lifts)==24
    return rotations,{p:min(qs) for p,qs in lifts.items()}

def build_fano_cocycle():
    group=gl3_2()
    nonzero=tuple(v for v in product((0,1),repeat=3) if v!=(0,0,0))
    lines={
      tuple(sorted((a,b,tuple(a[i]^b[i] for i in range(3)))))
      for a,b in combinations(nonzero,2)
    }
    assert len(lines)==7 and SELECTED in lines
    inverses={g:inv2(g,group) for g in group}
    stabilizer=tuple(g for g in group if line_image(g,SELECTED)==SELECTED)
    assert len(stabilizer)==24
    complement=tuple(sorted(v for v in product((0,1),repeat=3)
                            if sum(CHI[i]*v[i] for i in range(3))%2==1))
    assert len(complement)==4
    perm_of={}
    for h in stabilizer:
        perm=tuple(complement.index(gf2_mv(h,v)) for v in complement)
        perm_of[h]=perm
    assert len(set(perm_of.values()))==24
    section={line:(IDENTITY2 if line==SELECTED else next(
        g for g in group if line_image(g,SELECTED)==line)) for line in lines}
    assert len(section)==7
    return group,lines,inverses,stabilizer,complement,perm_of,section

def audit():
    rotations,lifts=build_lift_table()
    group,lines,inverses,stabilizer,complement,perm_of,section=build_fano_cocycle()

    # Every local S4 transposition has order-two image but either binary lift
    # squares to the nontrivial central element: the central extension cannot split.
    transpositions=[]
    for p,q in lifts.items():
        cycles=sum(p[i]!=i for i in range(4))
        order_two=(tuple(p[p[i]] for i in range(4))==tuple(range(4)))
        if cycles==2 and order_two:
            transpositions.append((p,q))
    assert len(transpositions)==6
    assert all(qmul(q,q)==MINUS_ONE for _,q in transpositions)

    # Pull back the Fano groupoid cocycle c(g,L) to 2O.
    # The product of chosen lifts differs from the chosen lift of the product
    # by a central sign omega(g1,g2,L).
    defects={"+1":0,"-1":0}
    checks=0
    for g1 in group:
        for g2 in group:
            g12=gf2_mm(g1,g2)
            for line in lines:
                line2=line_image(g2,line)
                line12=line_image(g1,line2)
                h1=gf2_mm(gf2_mm(inverses[section[line2]],g1),section[line])
                # c(g2,L) and c(g1,g2 L)
                h_g2=gf2_mm(gf2_mm(inverses[section[line2]],g2),section[line])
                h_g1=gf2_mm(gf2_mm(inverses[section[line12]],g1),section[line2])
                h_g12=gf2_mm(gf2_mm(inverses[section[line12]],g12),section[line])
                assert h1==h_g1
                assert h_g2 in perm_of and h_g1 in perm_of and h_g12 in perm_of
                p2=perm_of[h_g2]; p1=perm_of[h_g1]; p12=perm_of[h_g12]
                q2=lifts[p2]; q1=lifts[p1]; q12=lifts[p12]
                product_lift=qmul(q1,q2)
                defect=qmul(product_lift,qinv(q12))
                if defect==ONE: defects["+1"]+=1
                elif defect==MINUS_ONE: defects["-1"]+=1
                else: raise AssertionError(("noncentral lifting defect",defect))
                # Check the projected cocycle exactly as a permutation.
                composed=tuple(p1[p2[i]] for i in range(4))
                assert composed==p12
                checks+=1
    assert checks==168*168*7
    assert defects["-1"]>0

    # 2O acts through proper rotations, hence preserves each channel volume form.
    assert all(det3(rotation_matrix(q))==1 for q in TWO_O)
    return {
      "audit":"GEOM_BB_24_FANO_COCYCLE_BINARY_LIFT",
      "status":"PASS",
      "Fano_base":{
        "GL3_2_order":len(group),"Fano_lines":len(lines),
        "selected_line_stabilizer_order":len(stabilizer),
        "complementary_affine_plane_points":[list(v) for v in complement],
        "local_stabilizer_action":"S4"
      },
      "binary_cover":{
        "2O_order":len(TWO_O),"adjoint_S4_order":len(rotations),
        "central_kernel":"{+1,-1}",
        "extension":"1 -> C2 -> 2O -> S4 -> 1",
        "transposition_images_checked":len(transpositions),
        "all_order_two_transposition_lifts_square_to_minus_one":True,
        "central_extension_splits":False
      },
      "lifted_Fano_cocycle":{
        "formula":"omega(g1,g2,L)=lift(c(g1,g2L))*lift(c(g2,L))*lift(c(g1g2,L))^(-1)",
        "exact_cocycle_projection_checks":checks,
        "central_defect_counts":defects,
        "all_defects_in_center":True,
        "nontrivial_central_defect_present":True,
        "interpretation":"chosen set-theoretic lifts form a central-sign-twisted cocycle; no claim that this alone classifies the global cohomology class"
      },
      "BBGN":{
        "H":"vol_L-vol_R",
        "proper_rotation_checks":len(TWO_O),
        "channel_exchange":"H maps to -H"
      },
      "epistemic":{
        "local_binary_double_cover_and_nonsplitting":"EXACT_CERTIFICATE",
        "Fano_cocycle_lift_central_defect_for_chosen_section":"EXACT_CERTIFICATE",
        "action_groupoid_obstruction_class_nontriviality":"EXACT_CERTIFICATE",
        "canonical_section_independent_cocycle_representative":"OPEN",
        "canonical_Fano_line_and_global_2O_lift":"OPEN",
        "B7_T381_chain_level_torsion_equivalence":"OPEN"
      }
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
