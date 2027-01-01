#!/usr/bin/env python3
"""Constructive 64D joint model: six Majoranas, five sector bits, one logical qubit.

This is an existence model, not yet the canonical Q6/CSS identification.
The six Clifford generators act on the first three qubits and are diagonally
dressed on qubits 4 and 5. The sixth qubit is an untouched logical factor.
"""
from itertools import product
from scripts.audit_q6_majorana_clifford import (
    I2, X, Y, Z, kron, mm, add, sc, dag, err, eye, zero, make_gammas,
)

def tensor6(a, b, c, d, e, f):
    out=a
    for m in (b,c,d,e,f):
        out=kron(out,m)
    return [[complex(x) for x in row] for row in out]

def audit_joint_model():
    base=make_gammas()  # six 8x8 irreducible Cl_6 generators
    # Pairwise commuting diagonal dressings on sector qubits 4 and 5.
    dressings=[(I2,I2),(Z,I2),(I2,Z),(Z,Z),(Z,I2),(I2,Z)]
    gammas=[tensor6(base[i],d[0],d[1],I2,I2,I2) for i,d in enumerate(dressings)]
    I=eye(64)
    cliff_errors=[]
    for i in range(6):
        for j in range(6):
            target=sc(2 if i==j else 0,I)
            cliff_errors.append(err(add(mm(gammas[i],gammas[j]),
                                         mm(gammas[j],gammas[i])),target))
    # Five independent commuting binary sector observables on qubits 1..5.
    syndromes=[tensor6(I2 if k!=q else Z,
                       I2 if k!=q else Z,
                       I2 if k!=q else Z,
                       I2 if k!=q else Z,
                       I2 if k!=q else Z,
                       I2)
               for q in [] for k in []]  # overwritten explicitly below
    paulis=[Z,I2,I2,I2,I2,I2]
    syndromes=[]
    for q in range(5):
        factors=[I2]*6
        factors[q]=Z
        syndromes.append(tensor6(*factors))
    comm_errors=[]
    for i in range(5):
        for j in range(5):
            comm_errors.append(err(add(mm(syndromes[i],syndromes[j]),
                                       sc(-1,mm(syndromes[j],syndromes[i]))),zero(64)))
        assert err(mm(syndromes[i],syndromes[i]),I)<1e-12
    # Their 32 joint eigenspaces each have dimension exactly 2.
    sector_dims={}
    for bits in product((-1,1), repeat=5):
        count=0
        for state in product((0,1), repeat=6):
            if all((1 if state[q]==0 else -1)==bits[q] for q in range(5)):
                count+=1
        sector_dims["".join("+" if b==1 else "-" for b in bits)]=count
    # Logical Pauli pair lives on qubit 6 and commutes with all sector bits
    # and all six dressed Majoranas (which act trivially on qubit 6).
    lf=[I2]*6; lf[5]=X
    logical_x=tensor6(*lf)
    lf=[I2]*6; lf[5]=Z
    logical_z=tensor6(*lf)
    logical_comm=max(
        [err(mm(logical_x,g),mm(g,logical_x)) for g in gammas] +
        [err(mm(logical_z,g),mm(g,logical_z)) for g in gammas] +
        [err(mm(logical_x,s),mm(s,logical_x)) for s in syndromes] +
        [err(mm(logical_z,s),mm(s,logical_z)) for s in syndromes]
    )
    # At least one Majorana fails to commute with a sector observable:
    # this is precisely how the model escapes the commutant-only no-go.
    sector_gamma_comm=max(
        err(add(mm(g,s),sc(-1,mm(s,g))),zero(64))
        for g in gammas for s in syndromes
    )
    assert max(cliff_errors)<1e-12
    assert max(comm_errors)<1e-12
    assert set(sector_dims.values())=={2} and len(sector_dims)==32
    assert logical_comm<1e-12
    assert sector_gamma_comm>1e-12
    return {
      "dimension":64,
      "majorana_generators":6,
      "clifford_relations":"PASS",
      "sector_observables":5,
      "sector_count":len(sector_dims),
      "sector_dimension_distribution":{"2":len(sector_dims)},
      "logical_qubit":"sixth tensor factor",
      "logical_X_Z_commute_with_majoranas_and_sectors":True,
      "majoranas_commute_with_all_sector_observables":False,
      "commutant_only_no_go_evaded":"YES, because syndrome observables are not in the full Cl6 commutant",
      "max_clifford_error":max(cliff_errors),
      "max_sector_commutator_error":max(comm_errors),
      "max_logical_commutator_error":logical_comm,
      "max_majorana_sector_commutator_error":sector_gamma_comm,
      "status":"EXACT_CONSTRUCTIVE_MODEL_NOT_CANONICAL_Q6_CSS_MAP"
    }

if __name__=="__main__":
    import json
    print(json.dumps(audit_joint_model(),indent=2,sort_keys=True))
