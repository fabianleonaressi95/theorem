#!/usr/bin/env python3
"""Exact Pauli transport of the Q6-coordinate Majorana frame to the 192-edge CSS image.

Uses the already-certified PR #1522 isometry. Source tensor order:
(x1,x2,x3,x4,x5,x0). Source X_j maps to the j-th Z-error representative E_j;
source Z_j maps to the selected X-check S_j. The logical coordinate x0 maps
to the certified antipodal logical Pauli pair.
"""
import json
try:
    from scripts.audit_q6_antipodal_isometry import (
        RELATIVE_VERTICES, edge_incidence_rows,
        build_isometry_data, logical_operators, parity,
    )
except ModuleNotFoundError:  # direct execution from scripts/
    from audit_q6_antipodal_isometry import (
        RELATIVE_VERTICES, edge_incidence_rows,
        build_isometry_data, logical_operators, parity,
    )

def bitmask(indices):
    out=0
    for i in indices: out |= 1 << i
    return out

def symplectic(a,b):
    ax,az=a; bx,bz=b
    return parity((ax & bz) ^ (az & bx))

def xor_pairs(*pairs):
    x=z=0
    for a,b in pairs: x^=a; z^=b
    return x,z

def audit_transport():
    cert=build_isometry_data()
    data=cert["syndrome_sector_data"]
    errors=[bitmask(s) for s in data["Z_error_representative_supports"]]
    hx=edge_incidence_rows()
    check_labels=[tuple(v) for v in data["selected_X_check_vertex_labels"]]
    check_masks=[]
    for v in check_labels:
        idx=RELATIVE_VERTICES.index(v)
        check_masks.append(hx[idx])
    lx,lz=logical_operators()

    # Each source coordinate Pauli is transported through V.
    # X_j -> E_j (physical Z mask), Z_j -> S_j (physical X mask),
    # Y_j=i X_j Z_j -> i E_j S_j. The final source coordinate x0
    # maps to the already-certified logical X_L,Z_L pair.
    def image_pauli(label, q):
        if q<5:
            E=errors[q]; S=check_masks[q]
            if label=="I": return (0,0),0
            if label=="X": return (0,E),0
            if label=="Z": return (S,0),0
            if label=="Y": return (S,E),3  # i E S = -i S E in canonical X...Z order
        else:
            if label=="I": return (0,0),0
            if label=="X": return (lx,0),0
            if label=="Z": return (0,lz),0
            if label=="Y": return (lx,lz),1
        raise ValueError(label)

    # Six JW Majoranas on the first three sector coordinates, dressed by
    # the fourth/fifth sector-coordinate Z observables.
    labels=[]
    # Exact same dressing table as audit_q6_majorana_joint_model.py:
    # (I,I), (Z,I), (I,Z), (Z,Z), (Z,I), (I,Z).
    dressings=[(0,0),(1,0),(0,1),(1,1),(1,0),(0,1)]
    for k in range(3):
        for active in ("X","Y"):
            row=["I"]*6
            for j in range(k): row[j]="Z"
            row[k]=active
            d=dressings[2*k+(0 if active=="X" else 1)]
            if d[0]: row[3]="Z"
            if d[1]: row[4]="Z"
            labels.append(row)

    transported=[]
    for row in labels:
        xp=zp=phase_i=0
        for q,label in enumerate(row):
            (x,z),ph=image_pauli(label,q)
            xp ^= x; zp ^= z; phase_i=(phase_i+ph)%4
        assert (phase_i % 2)==parity(xp & zp)  # Hermitian Pauli; each gamma squares to +I
        transported.append({"source_pauli_word":"".join(row),
                            "physical_X_support":[i for i in range(192) if (xp>>i)&1],
                            "physical_Z_support":[i for i in range(192) if (zp>>i)&1],
                            "global_phase_i_power":phase_i,
                            "X_weight":xp.bit_count(),"Z_weight":zp.bit_count(),
                            "symplectic_pair":(xp,zp)})

    anti=[]
    for i in range(6):
        for j in range(i+1,6):
            anti.append(symplectic(transported[i]["symplectic_pair"],
                                   transported[j]["symplectic_pair"]))
    logical_x=(lx,0); logical_z=(0,lz)
    # Physical image of total fermion parity is minus the product of the
    # five selected X-checks. The scalar minus sign does not affect support.
    parity_x=0
    for s in check_masks: parity_x ^= s
    bivectors=[]
    for i in range(6):
        xi,zi=transported[i]["symplectic_pair"]
        pi=transported[i]["global_phase_i_power"]
        for j in range(i+1,6):
            xj,zj=transported[j]["symplectic_pair"]
            pj=transported[j]["global_phase_i_power"]
            phase=(pi+pj+2*parity(zi & xj))%4
            x=xi^xj; z=zi^zj
            assert (phase % 2)!=parity(x & z)  # gamma_i gamma_j is anti-Hermitian
            assert symplectic((x,z),(parity_x,0))==0
            bivectors.append({
                "pair":[i+1,j+1],
                "physical_X_support":[k for k in range(192) if (x>>k)&1],
                "physical_Z_support":[k for k in range(192) if (z>>k)&1],
                "global_phase_i_power":phase,
                "X_weight":x.bit_count(),"Z_weight":z.bit_count()
            })
    logical_comm=[symplectic(t["symplectic_pair"],logical_x) |
                  symplectic(t["symplectic_pair"],logical_z)
                  for t in transported]
    assert anti==[1]*15
    assert logical_comm==[0]*6
    assert all(t["X_weight"]+t["Z_weight"]>0 for t in transported)
    return {
      "source_factorization":"C[Q6] = C^32_(x1..x5) tensor C^2_(x0), same explicit (v=e0, chi=x0) as PR #1522",
      "physical_code":"antipodal relative CSS [[192,1,6]]",
      "clifford_frame_axis_labels":["x1","x2","x3","x4","x5","x0"],
      "bivector_orientation_count":15,
      "Q6_coordinate_plane_orientation_count":15,
      "bivector_to_plane_indexing":"frame-relative bijection by unordered pairs; not yet an incidence-preserving map to individual cubical faces",
      "source_to_physical_dictionary":{
        "X_j_for_j1_to5":"Z-error representative E_j",
        "Z_j_for_j1_to5":"selected X-check S_j",
        "X_0":"logical X_L",
        "Z_0":"logical Z_L",
        "Y":"i X Z with the same operator-order convention"
      },
      "majorana_source_words":["".join(r) for r in labels],
      "transported_majoranas": [{k:v for k,v in t.items() if k!="symplectic_pair"} for t in transported],
      "pairwise_anticommutators":"PASS: all 15 pairs anticommute",
      "so6_bivectors":bivectors,
      "so6_bivector_count":len(bivectors),
      "bivectors_commute_with_total_fermion_parity":"PASS",
      "commutes_with_both_CSS_logicals":"PASS",
      "exact_transport_status":"EXACT_PAULI_INTERTWINER_ON_64D_ISOMETRY_IMAGE",
      "limitations":[
        "The chosen (v,chi) splitting is explicit but noncanonical.",
        "The transported Pauli operators preserve the 64D isometry image; locality in the 192-edge geometry is not established.",
        "This is an algebraic Majorana/Clifford frame, not evidence for physical Majorana zero modes or topological protection."
      ]
    }

if __name__=="__main__":
    print(json.dumps(audit_transport(),indent=2,sort_keys=True))
