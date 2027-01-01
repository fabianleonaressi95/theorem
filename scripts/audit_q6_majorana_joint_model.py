#!/usr/bin/env python3
"""Constructive 64D joint model: six Majoranas, five sector bits, one logical qubit.

Existence model only; it is not yet the canonical Q6/CSS identification.
Cl_6 acts on a three-qubit spinor factor, is diagonally dressed on two
additional sector qubits, and acts trivially on the sixth logical qubit.
"""
from itertools import product
try:
    from scripts.audit_q6_majorana_clifford import (
        I2, X, Z, kron, mm, add, sc, err, eye, zero, make_gammas,
    )
except ModuleNotFoundError:  # direct execution: python scripts/audit_q6_majorana_joint_model.py
    from audit_q6_majorana_clifford import (
        I2, X, Z, kron, mm, add, sc, err, eye, zero, make_gammas,
    )

def tensor4(a,b,c,d):
    out=kron(kron(kron(a,b),c),d)
    return [[complex(x) for x in row] for row in out]

def audit_joint_model():
    base=make_gammas()  # six 8x8 irreducible Cl_6 generators
    dressings=[(I2,I2),(Z,I2),(I2,Z),(Z,Z),(Z,I2),(I2,Z)]
    gammas=[tensor4(base[i],d[0],d[1],I2) for i,d in enumerate(dressings)]
    I=eye(64)
    cliff_errors=[]
    for i in range(6):
        for j in range(6):
            target=sc(2 if i==j else 0,I)
            cliff_errors.append(err(add(mm(gammas[i],gammas[j]),
                                         mm(gammas[j],gammas[i])),target))
    # Three sector bits act on the 8D spinor factor; two on dressing factors.
    syndromes=[]
    for q in range(5):
        if q<3:
            factors=[I2]*3
            factors[q]=Z
            s=tensor4(kron(kron(factors[0],factors[1]),factors[2]),I2,I2,I2)
        elif q==3:
            s=tensor4(eye(8),Z,I2,I2)
        else:
            s=tensor4(eye(8),I2,Z,I2)
        syndromes.append(s)
    comm_errors=[]
    for i in range(5):
        for j in range(5):
            comm_errors.append(err(add(mm(syndromes[i],syndromes[j]),
                                       sc(-1,mm(syndromes[j],syndromes[i]))),zero(64)))
        assert err(mm(syndromes[i],syndromes[i]),I)<1e-12
    # Exact joint projectors for Q6 transverse coordinates x1,...,x5.
    # Tensor order is (x1,x2,x3,x4,x5,x0); x0 is the logical coordinate.
    sector_dims={}
    projector_errors=[]
    for bits in product((0,1), repeat=5):
        P=I
        for q,bit in enumerate(bits):
            sign=1 if bit==0 else -1
            P=mm(P,sc(0.5,add(I,sc(sign,syndromes[q]))))
        sector_dims["".join(map(str,bits))]=round(sum(P[i][i].real for i in range(64)))
        projector_errors.append(err(mm(P,P),P))
    # Logical Pauli pair acts on the untouched sixth qubit.
    logical_x=tensor4(eye(8),I2,I2,X)
    logical_z=tensor4(eye(8),I2,I2,Z)
    logical_comm=max(
        [err(mm(logical_x,g),mm(g,logical_x)) for g in gammas] +
        [err(mm(logical_z,g),mm(g,logical_z)) for g in gammas] +
        [err(mm(logical_x,s),mm(s,logical_x)) for s in syndromes] +
        [err(mm(logical_z,s),mm(s,logical_z)) for s in syndromes]
    )
    # Fermion parity for three complex modes: P_f=(i gamma_1 gamma_2)(i gamma_3 gamma_4)(i gamma_5 gamma_6)=i^3 gamma_1...gamma_6.
    fermion_parity=sc((1j)**3,I)
    for g in gammas:
        fermion_parity=mm(fermion_parity,g)
    sector_parity=sc(-1,I)
    for s in syndromes:
        sector_parity=mm(sector_parity,s)
    parity_error=err(fermion_parity,sector_parity)
    parity_plus_projector=sc(0.5,add(I,fermion_parity))
    parity_minus_projector=sc(0.5,add(I,sc(-1,fermion_parity)))
    parity_plus_rank=round(sum(parity_plus_projector[i][i].real for i in range(64)))
    parity_minus_rank=round(sum(parity_minus_projector[i][i].real for i in range(64)))
    fixed_parity_sector_count=sum(1 for bits in product((0,1), repeat=5) if ((sum(bits)+1) % 2)==0)
    sector_gamma_comm=max(
        err(add(mm(g,s),sc(-1,mm(s,g))),zero(64))
        for g in gammas for s in syndromes
    )
    assert max(cliff_errors)<1e-12
    assert max(comm_errors)<1e-12
    assert len(sector_dims)==32
    assert set(sector_dims.values())=={2}
    assert max(projector_errors)<1e-12
    assert logical_comm<1e-12
    assert parity_error<1e-12
    assert (parity_plus_rank,parity_minus_rank)==(32,32)
    assert sector_gamma_comm>1e-12
    return {
      "dimension":64,"majorana_generators":6,
      "Q6_coordinate_order":["x1","x2","x3","x4","x5","x0"],
      "source_factorization":"C[Q6] = C^32_(x1..x5) tensor C^2_(x0), using v=e0 and chi(x)=x0",
      "five_sector_observables":"Z on x1,x2,x3,x4,x5",
      "clifford_relations":"PASS","sector_observables":5,
      "sector_count":len(sector_dims),
      "sector_dimension_distribution":{"2":len(sector_dims)},
      "logical_qubit":"sixth tensor factor",
      "fermion_parity_operator":"i^3 gamma_1 gamma_2 gamma_3 gamma_4 gamma_5 gamma_6 = -S_1 S_2 S_3 S_4 S_5",
      "fermion_parity_identity_error":parity_error,
      "fixed_parity_subspace_dimensions":{"even":parity_plus_rank,"odd":parity_minus_rank},
      "sectors_per_fixed_parity":fixed_parity_sector_count,
      "logical_qubit_dimension_per_sector":2,
      "logical_X_Z_commute_with_majoranas_and_sectors":True,
      "majoranas_commute_with_all_sector_observables":False,
      "commutant_only_no_go_evaded":"YES: sector observables are not all in the full Cl6 commutant",
      "max_clifford_error":max(cliff_errors),
      "max_sector_commutator_error":max(comm_errors),
      "max_sector_projector_idempotence_error":max(projector_errors),
      "max_logical_commutator_error":logical_comm,
      "max_majorana_sector_commutator_error":sector_gamma_comm,
      "status":"EXACT_CONSTRUCTIVE_MODEL_NOT_CANONICAL_Q6_CSS_MAP"
    }

if __name__=="__main__":
    import json
    print(json.dumps(audit_joint_model(),indent=2,sort_keys=True))
