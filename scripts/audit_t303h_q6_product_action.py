#!/usr/bin/env python3
"""T303h: explicit GL(3,2)_L x GL(3,2)_R action on Q6 = F2^3 x F2^3.

This is an exact finite audit of the abstract 64-state action and channel
exchange. It deliberately does not claim that every abstract automorphism is
realized by a continuous Jitterbug panel-frame deformation.
"""
from __future__ import annotations
import itertools
import json

BITS=(0,1)
V3=list(itertools.product(BITS, repeat=3))
ZERO=(0,0,0)
NONZERO=[v for v in V3 if v!=ZERO]
Q6=list(itertools.product(V3,V3))
ZERO6=(ZERO,ZERO)

def det2(m):
    total=0
    for p in itertools.permutations(range(3)):
        term=1
        for i in range(3):
            term &= m[i][p[i]]
        total ^= term
    return total

def all_gl32():
    out=[]
    for entries in itertools.product(BITS, repeat=9):
        m=tuple(tuple(entries[3*i+j] for j in range(3)) for i in range(3))
        if det2(m):
            out.append(m)
    return out

def mat_vec(m,v):
    return tuple(sum(m[i][j]*v[j] for j in range(3))%2 for i in range(3))

def act(gL,gR,state):
    u,v=state
    return (mat_vec(gL,u),mat_vec(gR,v))

def exchange(state):
    u,v=state
    return (v,u)

def fano_lines():
    # Each projective line is {u,v,u+v}, for distinct nonzero u,v.
    lines=set()
    for u,v in itertools.combinations(NONZERO,2):
        w=tuple(a^b for a,b in zip(u,v))
        lines.add(tuple(sorted((u,v,w))))
    return lines

def orbit_partition(G):
    strata={
      "origin":{ZERO6},
      "left_only":{(u,ZERO) for u in NONZERO},
      "right_only":{(ZERO,v) for v in NONZERO},
      "mixed":{(u,v) for u in NONZERO for v in NONZERO}
    }
    assert set().union(*strata.values())==set(Q6)
    assert sum(map(len,strata.values()))==64
    return {k:len(v) for k,v in strata.items()},strata

def audit():
    G=all_gl32()
    assert len(G)==168
    lines=fano_lines()
    assert len(lines)==7
    # Every GL(3,2) matrix preserves the Fano incidence lines.
    line_checks=0
    for g in G:
        image={tuple(sorted(mat_vec(g,x) for x in line)) for line in lines}
        assert image==lines
        line_checks+=1

    sizes,strata=orbit_partition(G)
    assert sizes=={"origin":1,"left_only":7,"right_only":7,"mixed":49}

    # The independent product acts on all 64 states. Check bijectivity and
    # preservation of the four orbit strata for every one of 168^2 pairs.
    pair_count=0
    state_action_checks=0
    for gL in G:
        for gR in G:
            image={act(gL,gR,x) for x in Q6}
            assert image==set(Q6) and len(image)==64
            for name,subset in strata.items():
                assert {act(gL,gR,x) for x in subset}==subset
                state_action_checks+=len(subset)
            pair_count+=1
    assert pair_count==168**2==28224
    assert state_action_checks==pair_count*64

    # Channel exchange tau is an involution and conjugates the factors:
    # tau rho(gL,gR) tau = rho(gR,gL), checked pointwise on Q6.
    exchange_state_checks=0
    for gL in G:
        for gR in G:
            for x in Q6:
                lhs=exchange(act(gL,gR,exchange(x)))
                rhs=act(gR,gL,x)
                assert lhs==rhs
                exchange_state_checks+=1
    assert exchange_state_checks==28224*64
    assert all(exchange(exchange(x))==x for x in Q6)

    # The product subgroup has order 168^2. Adjoining the nontrivial swap
    # gives a semidirect product with twice that order.
    product_order=len(G)**2
    extended_order=2*product_order
    assert product_order==28224 and extended_order==56448

    # The action has precisely the four orbits 1+7+7+49.
    # Prove transitivity in each stratum by finding a group element carrying
    # a chosen representative to each point.
    representatives={
      "origin":ZERO6,
      "left_only":(NONZERO[0],ZERO),
      "right_only":(ZERO,NONZERO[0]),
      "mixed":(NONZERO[0],NONZERO[0])
    }
    transitivity={}
    for name,subset in strata.items():
        rep=representatives[name]
        reached=set()
        for gL in G:
            for gR in G:
                reached.add(act(gL,gR,rep))
        assert reached==subset
        transitivity[name]=len(reached)

    return {
      "audit":"T303H_EXPLICIT_Q6_PRODUCT_ACTION_AND_CHANNEL_EXCHANGE",
      "status":"PASS",
      "exact":{
        "Q6_states":len(Q6),
        "F2_3_vectors_per_channel":len(V3),
        "GL3_2_order_per_channel":len(G),
        "Fano_lines_per_channel":len(lines),
        "Fano_line_preservation_checks":line_checks,
        "independent_product_order":product_order,
        "independent_product_pairs_checked":pair_count,
        "state_action_checks":state_action_checks,
        "orbit_sizes":sizes,
        "transitivity_reached":transitivity,
        "channel_exchange_is_involution":True,
        "exchange_conjugation_checks":exchange_state_checks,
        "semidirect_extension_order":extended_order,
        "semidirect_structure":"(GL(3,2)_L x GL(3,2)_R) semidirect C2"
      },
      "interpretation":{
        "Q6_action":"(u,v) maps to (g_L u,g_R v)",
        "orbit_decomposition":"1 + 7_L + 7_R + 49_mixed",
        "channel_exchange":"tau(u,v)=(v,u)",
        "exchange_relation":"tau rho(g_L,g_R) tau = rho(g_R,g_L)",
        "geometric_boundary":"abstract finite action is certified; continuous Jitterbug-frame realization of arbitrary independent factor elements remains OPEN"
      },
      "epistemic":{
        "64_state_product_action":"EXACT_FINITE_CERTIFICATE",
        "orbit_decomposition":"EXACT_ORBIT_CERTIFICATE",
        "Fano_incidence_preservation":"EXACT_FINITE_CERTIFICATE",
        "channel_exchange_semidirect_relation":"EXACT_FINITE_CERTIFICATE",
        "realization_by_continuous_Jitterbug_panel_frames":"OPEN",
        "physical_spin_interpretation":"OPEN"
      }
    }

if __name__=="__main__":
    print(json.dumps(audit(),indent=2,sort_keys=True))
