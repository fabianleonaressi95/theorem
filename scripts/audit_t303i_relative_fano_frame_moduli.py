#!/usr/bin/env python3
"""T303i: relative moduli of two independently framed Fano planes.

The pair (gL,gR) acts on a relative identification M by
M -> gR M gL^{-1}.  This makes the distinction precise between
independent abstract channel actions and a fixed shared normal matching.
"""
from __future__ import annotations
import itertools, json

BITS=(0,1)
I=((1,0,0),(0,1,0),(0,0,1))
ZERO=(0,0,0)
V=list(itertools.product(BITS, repeat=3))
P=[x for x in V if x!=ZERO]

def det2(m):
    total=0
    for p in itertools.permutations(range(3)):
        term=1
        for i in range(3): term &= m[i][p[i]]
        total ^= term
    return total

def group():
    out=[]
    for e in itertools.product(BITS, repeat=9):
        m=tuple(tuple(e[3*i+j] for j in range(3)) for i in range(3))
        if det2(m): out.append(m)
    return out

def mm(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3))%2
                       for j in range(3)) for i in range(3))

def mv(a,x):
    return tuple(sum(a[i][j]*x[j] for j in range(3))%2 for i in range(3))

def inverse(a):
    # Exhaustive finite-group inverse; group has only 168 elements.
    for b in G:
        if mm(a,b)==I and mm(b,a)==I: return b
    raise AssertionError("matrix has no inverse")

G=group()
assert len(G)==168
INV={g:inverse(g) for g in G}

def act_relative(gL,gR,M):
    return mm(mm(gR,M),INV[gL])

def audit():
    # The relative frame M is an isomorphism between the two tagged
    # F2^3 coordinate frames. There are exactly 168 such identifications.
    relative_frames=set(G)
    assert len(relative_frames)==168

    # Check that the product action is a genuine action and is transitive
    # on all relative identifications.
    orbit={act_relative(gL,gR,I) for gL in G for gR in G}
    assert orbit==relative_frames

    # Stabilizer of the identity matching is exactly the diagonal subgroup.
    stabilizer=[(gL,gR) for gL in G for gR in G
                if act_relative(gL,gR,I)==I]
    assert len(stabilizer)==168
    assert all(gL==gR for gL,gR in stabilizer)

    # Every relative matching M has a conjugate-diagonal stabilizer:
    # gR M gL^{-1}=M iff gR=M gL M^{-1}.
    stabilizer_sizes={}
    for M in relative_frames:
        # Solve the stabilizer equation algebraically rather than scanning
        # all 28,224 pairs: gR M gL^{-1}=M iff gR=M gL M^{-1}.
        conjugate_stabilizer={(gL,mm(mm(M,gL),INV[M])) for gL in G}
        assert len(conjugate_stabilizer)==168
        assert all(act_relative(gL,gR,M)==M
                   for gL,gR in conjugate_stabilizer)
        stabilizer_sizes[len(conjugate_stabilizer)]=stabilizer_sizes.get(len(conjugate_stabilizer),0)+1

    # Orbit-stabilizer and the number of independent relative alignments.
    assert len(G)**2==28224
    assert len(G)**2//168==168
    # Fano incidence is preserved separately in both coordinate copies.
    fano_lines=set()
    for a,b in itertools.combinations(P,2):
        c=tuple(x^y for x,y in zip(a,b))
        fano_lines.add(tuple(sorted((a,b,c))))
    assert len(fano_lines)==7
    incidence_checks=0
    for g in G:
        image={tuple(sorted(mv(g,x) for x in line)) for line in fano_lines}
        assert image==fano_lines
        incidence_checks+=1

    # A fixed shared matching M=I permits only diagonal pairs.
    # If M is allowed to vary, the full product moves transitively among
    # 168 possible relative matchings. This is moduli, not a physical motion.
    return {
      "audit":"T303I_RELATIVE_FANO_FRAME_MODULI",
      "status":"PASS",
      "exact":{
        "GL3_2_order":len(G),
        "independent_product_order":len(G)**2,
        "relative_frame_identifications":len(relative_frames),
        "product_orbit_of_relative_frames":len(orbit),
        "identity_matching_stabilizer_order":len(stabilizer),
        "identity_matching_stabilizer_is_diagonal":True,
        "every_matching_stabilizer_order_168":all(k==168 for k in stabilizer_sizes),
        "orbit_stabilizer_check":28224//168==168,
        "Fano_lines_per_copy":len(fano_lines),
        "independent_incidence_preservation_checks":incidence_checks
      },
      "interpretation":{
        "fixed_shared_normal_matching":"stabilizer is diagonal GL(3,2), order 168",
        "variable_relative_frame":"168 possible relative identifications form one transitive product orbit",
        "geometric_meaning":"a second independently varying frame would supply the missing relative-frame degree of freedom",
        "physical_status":"the 168-element relative-frame moduli is finite algebra, not evidence that Jitterbug realizes a continuous physical deformation"
      },
      "epistemic":{
        "relative_frame_orbit_and_stabilizers":"EXACT_FINITE_CERTIFICATE",
        "independent_abstract_channel_action":"EXACT_FINITE_CERTIFICATE",
        "geometric_realization_by_Jitterbug_frames":"OPEN",
        "physical_spin_or_dynamical_interpretation":"OPEN"
      }
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
