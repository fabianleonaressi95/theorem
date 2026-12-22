#!/usr/bin/env python3
"""T305: exact obstruction to a faithful 3D rotation realization of GL(3,2).

The finite action on Q6 is retained as a base action. This audit proves that
GL(3,2) cannot act faithfully by a single SO(3) frame rotation representation.
It records the correct next architecture: state-dependent frame transport
(cocycle/groupoid data), not a global homomorphism GL(3,2)->SO(3).
"""
from __future__ import annotations
import itertools
import json

BITS=(0,1)
IDENTITY=((1,0,0),(0,1,0),(0,0,1))

def det2(m):
    return (
        (m[0][0]*m[1][1]*m[2][2]) ^
        (m[0][0]*m[1][2]*m[2][1]) ^
        (m[0][1]*m[1][0]*m[2][2]) ^
        (m[0][1]*m[2][0]*m[2][1]) ^
        (m[0][2]*m[1][0]*m[2][1]) ^
        (m[0][2]*m[1][1]*m[2][0])
    ) % 2

def gl32():
    out=[]
    for entries in itertools.product(BITS, repeat=9):
        m=tuple(tuple(entries[3*i+j] for j in range(3)) for i in range(3))
        if det2(m): out.append(m)
    return out

def mm(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3))%2
                       for j in range(3)) for i in range(3))

def inverse(g, group):
    for h in group:
        if mm(g,h)==IDENTITY and mm(h,g)==IDENTITY:
            return h
    raise AssertionError("inverse missing in GL(3,2)")

def conjugacy_classes(group):
    inverses={g:inverse(g,group) for g in group}
    unseen=set(group)
    classes=[]
    while unseen:
        g=min(unseen)
        cls={mm(mm(x,g),inverses[x]) for x in group}
        assert cls <= unseen
        classes.append(cls)
        unseen-=cls
    return sorted(classes,key=lambda c:(len(c),min(c)))

def audit():
    G=gl32()
    assert len(G)==168
    classes=conjugacy_classes(G)
    class_sizes=sorted(len(c) for c in classes)
    assert class_sizes==[1,21,24,24,42,56]
    assert sum(class_sizes)==168
    assert len(classes)==6
    # GL(3,2) is nonabelian: exhibit two noncommuting invertible matrices.
    noncommuting=None
    for a in G:
        for b in G:
            if mm(a,b)!=mm(b,a):
                noncommuting=(a,b)
                break
        if noncommuting: break
    assert noncommuting is not None

    # Every normal subgroup is a union of conjugacy classes containing 1.
    # Lagrange forces its order to divide 168. Only 1 and 168 occur.
    identity_class=next(c for c in classes if len(c)==1 and IDENTITY in c)
    other_sizes=[len(c) for c in classes if c is not identity_class]
    normal_candidate_orders=[]
    for mask in range(1<<len(other_sizes)):
        order=1+sum(other_sizes[i] for i in range(len(other_sizes)) if mask&(1<<i))
        if 168 % order==0:
            normal_candidate_orders.append(order)
    assert sorted(normal_candidate_orders)==[1,168]
    # Hence GL(3,2) is nonabelian simple.

    # Classification of finite subgroups of SO(3): cyclic, dihedral,
    # A4 (12), S4 (24), or A5 (60). A cyclic group is abelian;
    # a nonabelian dihedral group is not simple. The exceptional orders
    # are not 168. Therefore no subgroup is isomorphic to GL(3,2).
    exceptional_rotation_orders=[12,24,60]
    assert 168 not in exceptional_rotation_orders
    assert 168 not in (12,24,60)
    return {
      "audit":"T305_NO_FAITHFUL_GL32_TO_SO3_FRAME_REPRESENTATION",
      "status":"PASS",
      "exact":{
        "GL3_2_order":len(G),
        "GL3_2_conjugacy_class_sizes":class_sizes,
        "GL3_2_nonabelian_witness":noncommuting,
        "normal_subgroup_orders_possible_from_class_unions_and_Lagrange":sorted(normal_candidate_orders),
        "GL3_2_is_nonabelian_simple":True,
        "finite_SO3_exceptional_rotation_group_orders":exceptional_rotation_orders,
        "faithful_embedding_GL3_2_into_SO3_exists":False
      },
      "theorem":{
        "finite_subgroups_SO3":"cyclic, dihedral, A4, S4, A5",
        "deduction":"A nonabelian simple group of order 168 is neither cyclic nor dihedral, and 168 differs from 12, 24, 60."
      },
      "model_boundary":{
        "abstract_base_action_on_Q6":"EXACT_FINITE_CERTIFICATE_FROM_T303H",
        "single_global_SO3_representation_of_each_GL3_2_factor":"IMPOSSIBLE",
        "state_dependent_SO3_frame_transport_cocycle":"OPEN",
        "two_independent_frame_fibres_SO3_times_SO3":"PROPOSED_ARCHITECTURE_NOT_YET_REALIZED",
        "continuous_Jitterbug_realization":"OPEN",
        "physical_spinor_interpretation":"OPEN"
      }
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
