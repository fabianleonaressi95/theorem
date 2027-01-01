#!/usr/bin/env python3
"""GEOM-BB-25: compare the Fano binary extension with the Q8 cubical B correction.

Exact arithmetic only. The key distinction is between:
(1) the H^2(V4,C2) class of Q8 -> V4, obtained by restricting 2O -> S4;
(2) the Q6 cubical 2-cochain B whose coboundary cancels the Q8 Bianchi 3-defect.
They share the same central kernel and quaternionic lift, but are not identified
as cochains in the same complex by this audit.
"""
from __future__ import annotations
import sys
from pathlib import Path

# Support both direct execution (python scripts/...) and module execution.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import json

from scripts.audit_q6_binary_octahedral_q6_extension import (
    TWO_O, Q8 as TWO_O_Q8, ONE, MINUS_ONE, qmul, qinv,
    rotation_matrix, line_permutation, lift_q8
)
from scripts.audit_q6_quaternion_q8_central_bianchi import (
    Q8 as HAMILTON_Q8, I as QI, NEG_I as QNEG_I, central_2cochain, bianchi, prod as prodq,
    inv as q8_inv, CUBES
)

PERM_ID=(0,1,2,3)

def compose(p,q):
    """Permutation product p*q: apply q, then p."""
    return tuple(p[q[i]] for i in range(4))

def audit():
    # The normal Klein four in S4 consists of identity and the three
    # double transpositions. This is the image of the Fano V4.
    s4=set(line_permutation(rotation_matrix(q)) for q in TWO_O)
    assert len(s4)==24
    v4={PERM_ID}
    for p in s4:
        if p!=PERM_ID and compose(p,p)==PERM_ID and sum(p[i]!=i for i in range(4))==4:
            v4.add(p)
    assert len(v4)==4
    assert {compose(a,b) for a in v4 for b in v4}==v4

    fibres={p:{q for q in TWO_O if line_permutation(rotation_matrix(q))==p}
            for p in v4}
    assert all(len(fibres[p])==2 for p in v4)
    preimage=set().union(*fibres.values())
    assert len(preimage)==8 and preimage==TWO_O_Q8

    # Identify the Q8 preimage with Hamilton's {+/-1,+/-i,+/-j,+/-k}.
    hamilton_lift={lift_q8(q) for q in HAMILTON_Q8}
    assert hamilton_lift==TWO_O_Q8

    # A set-theoretic section of Q8 -> V4 gives its exact factor set.
    section={p:min(fibres[p]) for p in v4}
    factor={}
    for a in v4:
        for b in v4:
            ab=compose(a,b)
            value=qmul(qmul(section[a],section[b]),qinv(section[ab]))
            assert value in (ONE,MINUS_ONE)
            factor[(a,b)]=value

    # Exhaustive 2-cocycle identity on V4^3.
    cocycle_checks=0
    for a in v4:
        for b in v4:
            for c in v4:
                ab=compose(a,b); bc=compose(b,c)
                lhs=qmul(factor[(a,b)],factor[(ab,c)])
                rhs=qmul(factor[(b,c)],factor[(a,bc)])
                assert lhs==rhs
                cocycle_checks+=1
    assert cocycle_checks==64

    # The commutator pairing is nontrivial: distinct nonidentity V4
    # elements have anticommuting Q8 lifts.
    commutator_counts={"+1":0,"-1":0}
    nontrivial_pairs=0
    for a in v4:
        for b in v4:
            comm=qmul(qmul(qmul(section[a],section[b]),qinv(section[a])),qinv(section[b]))
            assert comm in (ONE,MINUS_ONE)
            commutator_counts["+1" if comm==ONE else "-1"]+=1
            if a!=PERM_ID and b!=PERM_ID and a!=b:
                assert comm==MINUS_ONE
                nontrivial_pairs+=1
    assert nontrivial_pairs==6 and commutator_counts["-1"]==6

    # Now audit the cubical B correction in its own cochain complex.
    raw_defects=corrected_defects=b_coboundary_minus=checks=0
    defect_support=[]
    for base,axes in CUBES:
        for channel in ("L","R"):
            raw=bianchi(channel,base,axes,corrected=False)
            corrected=bianchi(channel,base,axes,corrected=True)
            bfaces=[]
            for position,missing in enumerate(axes):
                a,b=tuple(d for d in axes if d!=missing)
                for upper in (False,True):
                    face_base=base|((1<<missing) if upper else 0)
                    sign=((-1)**position) if upper else -((-1)**position)
                    bv=central_2cochain(channel,face_base,a,b)
                    bfaces.append(bv if sign==1 else q8_inv(bv))
            db=prodq(bfaces)
            assert db in (QI,QNEG_I)
            # Central B correction multiplies the raw cube product by dB.
            assert corrected==prodq((raw,db))
            if raw==QNEG_I:
                raw_defects+=1
                defect_support.append((channel,base,axes))
            if corrected==QNEG_I: corrected_defects+=1
            if db==QNEG_I: b_coboundary_minus+=1
            checks+=1
    assert checks==320 and raw_defects==16
    assert corrected_defects==0 and b_coboundary_minus==16

    # The B cochain is not literally the V4 factor set: the former lives
    # on Q6 plaquettes and kills a cubical 3-defect; the latter lives on
    # pairs of V4 elements and represents the central group extension.
    return {
      "audit":"GEOM_BB_25_FANO_Q8_OBSTRUCTION_COMPARISON",
      "status":"PASS",
      "Fano_local_extension":{
        "S4_order":24,"normal_V4_order":4,
        "preimage_in_2O_order":len(preimage),
        "preimage_equals_binary_Q8":True,
        "Hamilton_Q8_identification_exact":True,
        "extension":"1 -> C2 -> Q8 -> V4 -> 1",
        "factor_set_values":{"+1":sum(x==ONE for x in factor.values()),
                             "-1":sum(x==MINUS_ONE for x in factor.values())},
        "factor_set_cocycle_checks":cocycle_checks,
        "commutator_pairing":commutator_counts,
        "distinct_nonidentity_pairs_anticommute":nontrivial_pairs,
        "H2_V4_C2_class":"NONTRIVIAL",
        "status":"EXACT_CERTIFICATE"
      },
      "Q6_cubical_B":{
        "channel_cube_checks":checks,
        "uncorrected_central_defects":raw_defects,
        "central_B_coboundary_minus_one_cells":b_coboundary_minus,
        "corrected_defects":corrected_defects,
        "B_left":"B_01(x)=(-1)^(x_2)",
        "B_right":"B_34(x)=(-1)^(x_5)",
        "status":"EXACT_CERTIFICATE"
      },
      "comparison":{
        "same_central_kernel":"{+1,-1}",
        "same_binary_Q8_preimage":"EXACT",
        "extension_class_restricts_to_Q8_to_V4":"EXACT",
        "cubical_B_is_factor_set_as_same_cochain":"NOT_CLAIMED",
        "proven_bridge":"the Fano local binary extension restricts to the very Q8 lift used by the Q6 connection; the Q6 plaquette B is a separate cubical trivialization of its Bianchi defect",
        "remaining_open":"construct a chain map identifying the pulled-back group-extension cocycle with the Q6 cubical obstruction cochain"
      },
      "epistemic":{
        "restriction_of_binary_octahedral_extension_to_Fano_V4":"EXACT_CERTIFICATE",
        "nontrivial_Q8_to_V4_extension_class":"EXACT_CERTIFICATE",
        "Q6_cubical_Bianchi_correction":"EXACT_CERTIFICATE",
        "chain_level_identification_of_the_two_cohomology_models":"OPEN",
        "B7_T381_chain_level_torsion_equivalence":"OPEN"
      }
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
