#!/usr/bin/env python3
"""Four-Majorana logical qubit inside the parity-fixed Q6 source/CSS image.

Tensor order is (x1,x2,x3,x4,x5,x0). Six standard Jordan-Wigner Majoranas
act on (x4,x5,x0). Fixing total fermion parity leaves 16 sectors labelled
by (x1,x2,x3,x4), each with a two-dimensional fiber. The logical Pauli pair
is formed by even Majorana bilinears and maps explicitly through PR #1522.
"""
import json
from itertools import product
try:
    from scripts.audit_q6_majorana_clifford import I2,X,Y,Z,tensor,mm,add,sc,err,eye,dag,zero
    from scripts.audit_q6_antipodal_isometry import (
        build_isometry_data, edge_incidence_rows, RELATIVE_VERTICES,
        logical_operators, parity,
    )
except ModuleNotFoundError:
    from audit_q6_majorana_clifford import I2,X,Y,Z,tensor,mm,add,sc,err,eye,dag,zero
    from audit_q6_antipodal_isometry import (
        build_isometry_data, edge_incidence_rows, RELATIVE_VERTICES,
        logical_operators, parity,
    )

def audit_encoded_logical():
    I=eye(64)
    gammas=[]
    # Standard six-generator JW frame on qubits x4,x5,x0 (indices 3,4,5).
    for k in range(3):
        for mid in (X,Y):
            factors=[I2]*6
            for j in range(k):
                factors[3+j]=Z
            factors[3+k]=mid
            gammas.append(tensor(factors))
    cliff=[]
    for i in range(6):
        for j in range(6):
            target=sc(2 if i==j else 0,I)
            cliff.append(err(add(mm(gammas[i],gammas[j]),
                                 mm(gammas[j],gammas[i])),target))
    parity_op=sc((1j)**3,I)
    for g in gammas:
        parity_op=mm(parity_op,g)
    expected_parity=sc(-1,tensor([I2,I2,I2,Z,Z,Z]))
    parity_error=err(parity_op,expected_parity)
    block_parity=mm(sc(1j,mm(gammas[2],gammas[3])),sc(1j,mm(gammas[4],gammas[5])))
    expected_block_parity=tensor([I2,I2,I2,I2,Z,Z])
    block_parity_error=err(block_parity,expected_block_parity)
    hermiticity_error=max(err(dag(g),g) for g in gammas)
    parity_anticommutator_error=max(err(add(mm(g,parity_op),mm(parity_op,g)),zero(64)) for g in gammas)

    # Four sector labels x1,x2,x3,x4; x5 is parity-correlated with x0,x4.
    sector_ops=[]
    for q in range(4):
        factors=[I2]*6
        factors[q]=Z
        sector_ops.append(tensor(factors))
    parity_projector=sc(0.5,add(I,parity_op))
    sector_ranks={}
    projector_errors=[]
    for bits in product((0,1),repeat=4):
        P=parity_projector
        for q,bit in enumerate(bits):
            sign=1 if bit==0 else -1
            P=mm(P,sc(0.5,add(I,sc(sign,sector_ops[q]))))
        sector_ranks["".join(map(str,bits))]=round(sum(P[i][i].real for i in range(64)))
        projector_errors.append(err(mm(P,P),P))

    # Encoded logical Paulis are even bilinears:
    # X_M = i gamma_4 gamma_5 = -X_(x5) X_(x0)
    # Z_M = i gamma_5 gamma_6 = -Z_(x0).
    logical_x=sc(1j,mm(gammas[3],gammas[4]))
    logical_z=sc(1j,mm(gammas[4],gammas[5]))
    logical_anti=err(add(mm(logical_x,logical_z),mm(logical_z,logical_x)),
                     [[0j]*64 for _ in range(64)])
    logical_x_square=err(mm(logical_x,logical_x),I)
    logical_z_square=err(mm(logical_z,logical_z),I)
    logical_comm=max(
        [err(mm(logical_x,p),mm(p,logical_x)) for p in sector_ops+[parity_op]]+
        [err(mm(logical_z,p),mm(p,logical_z)) for p in sector_ops+[parity_op]]
    )
    assert max(cliff)<1e-12
    assert parity_error<1e-12 and block_parity_error<1e-12
    assert hermiticity_error<1e-12 and parity_anticommutator_error<1e-12
    assert len(sector_ranks)==16 and set(sector_ranks.values())=={2}
    assert max(projector_errors)<1e-12
    assert max(logical_anti,logical_x_square,logical_z_square,logical_comm)<1e-12

    # Transport through the certified Q6 -> CSS isometry.
    cert=build_isometry_data()
    data=cert["syndrome_sector_data"]
    edge_errors=data["Z_error_representative_supports"]
    errors=[sum(1<<i for i in support) for support in edge_errors]
    e5=errors[4]
    lx,lz=logical_operators()
    hx=edge_incidence_rows()
    selected=[tuple(v) for v in data["selected_X_check_vertex_labels"]]
    check_masks=[hx[RELATIVE_VERTICES.index(v)] for v in selected]
    s4=check_masks[3]
    s5=check_masks[4]
    # X_M = -E_5 X_L, Z_M = -Z_L, P_f = -S_4 S_5 Z_L.
    def image_pauli(label,q):
        if q<5:
            E=errors[q]; S=check_masks[q]
            if label=="I": return (0,0),0
            if label=="X": return (0,E),0
            if label=="Z": return (S,0),0
            if label=="Y": return (S,E),3
        else:
            if label=="I": return (0,0),0
            if label=="X": return (lx,0),0
            if label=="Z": return (0,lz),0
            if label=="Y": return (lx,lz),1
        raise ValueError(label)
    words=[]
    for k in range(3,6):
        for active in ("X","Y"):
            row=["I"]*6
            for j in range(3,k): row[j]="Z"
            row[k]=active
            words.append(row)
    transported=[]
    for row in words:
        xmask=zmask=phase=0
        for q,label in enumerate(row):
            (x,z),pwr=image_pauli(label,q)
            xmask ^= x; zmask ^= z; phase=(phase+pwr)%4
        assert phase%2==parity(xmask&zmask)
        transported.append({"source_word":"".join(row),"x":xmask,"z":zmask,"phase":phase})
    def sp(a,b):
        ax,az=a; bx,bz=b
        return parity((ax&bz)^(az&bx))
    anti=[sp((transported[i]["x"],transported[i]["z"]),
             (transported[j]["x"],transported[j]["z"]))
          for i in range(6) for j in range(i+1,6)]
    assert anti==[1]*15
    assert all(sp((t["x"],t["z"]),(s4^s5,lz))==1 for t in transported)
    def product_with_i(i,j):
        a=transported[i]; b=transported[j]
        phase=(a["phase"]+b["phase"]+2*parity(a["z"]&b["x"])+1)%4
        return (a["x"]^b["x"],a["z"]^b["z"]),phase
    xmaj_pair,xmaj_phase=product_with_i(3,4)
    zmaj_pair,zmaj_phase=product_with_i(4,5)
    assert xmaj_pair==(lx,e5) and xmaj_phase==2
    assert zmaj_pair==(0,lz) and zmaj_phase==2
    phys_x=(lx,e5)
    phys_z=(0,lz)
    phys_parity=(s4^s5,lz)
    # Four sector check operators S_1,...,S_4.
    assert sp(phys_x,phys_z)==1
    assert sp(phys_x,phys_parity)==0 and sp(phys_z,phys_parity)==0
    for v in selected[:4]:
        S=hx[RELATIVE_VERTICES.index(v)]
        assert sp(phys_x,(S,0))==0
        assert sp(phys_z,(S,0))==0
    return {
      "source_tensor_order":["x1","x2","x3","x4","x5","x0"],
      "majorana_support_coordinates":["x4","x5","x0"],
      "clifford_relations":"PASS",
      "fermion_parity_identity":"P_f = i^3 gamma_1...gamma_6 = -Z4 Z5 Z0",
      "four_majorana_block_parity":"(i gamma_3 gamma_4)(i gamma_5 gamma_6) = Z5 Z0; fixed total parity and Z4 fix this block parity in each sector",
      "four_majorana_block_parity_error":block_parity_error,
      "fermion_parity_identity_error":parity_error,
      "majorana_hermiticity_error":hermiticity_error,
      "majorana_parity_anticommutator_error":parity_anticommutator_error,
      "fixed_parity_dimension":32,
      "independent_sector_labels":["x1","x2","x3","x4"],
      "sector_count":16,
      "sector_dimension_distribution":{"2":16},
      "max_sector_projector_error":max(projector_errors),
      "encoded_logical_pair":{
        "X_M":"i gamma_4 gamma_5 = -X5 X0",
        "Z_M":"i gamma_5 gamma_6 = -Z0",
        "anticommutator_error":logical_anti,
        "X_square_error":logical_x_square,
        "Z_square_error":logical_z_square,
        "commutes_with_four_sector_observables_and_total_parity":logical_comm<1e-12
      },
      "transported_majorana_count":len(transported),
      "transported_majorana_words":[{"source_word":t["source_word"],"physical_X_support":[i for i in range(192) if (t["x"]>>i)&1],"physical_Z_support":[i for i in range(192) if (t["z"]>>i)&1],"X_weight":t["x"].bit_count(),"Z_weight":t["z"].bit_count(),"phase_i_power":t["phase"]} for t in transported],
      "transported_majoranas_anticommute":"PASS",
      "all_majoranas_flip_total_parity":"PASS",
      "css_transport":{
        "X_M":"-E5 X_L(CSS)",
        "Z_M":"-Z_L(CSS)",
        "total_parity":"-S4 S5 Z_L(CSS)",
        "logical_anticommutation":"PASS",
        "both_logicals_commute_with_total_parity":"PASS",
        "both_logicals_commute_with_sector_checks_1_to_4":"PASS"
      },
      "status":"EXACT_PARITY_FIXED_MAJORANA_LOGICAL_INTERTWINER_ON_Q6_CSS_IMAGE",
      "limitations":[
        "The source splitting and selected fifth syndrome representative remain those of PR #1522 and are noncanonical.",
        "The parity-fixed 32D subspace is inside the 64D syndrome-sector image, not the zero-syndrome CSS code space.",
        "Geometric locality and topological-superconductor realization are not established."
      ]
    }

if __name__=="__main__":
    print(json.dumps(audit_encoded_logical(),indent=2,sort_keys=True))
