#!/usr/bin/env python3
"""Exact CSS support of the Spin^c defect holonomy on the Q6 isometry image.

Imports the already-certified PR #1522 source-to-CSS dictionary. The Spin^c
spinor action U_Z is represented on the total-parity +1 source image by
Z_4 Z_0, hence by the selected fourth X-check S_4 times logical Z_L.
"""
from audit_q6_antipodal_isometry import (
    build_isometry_data, edge_incidence_rows, face_boundary_rows, RELATIVE_VERTICES,
    logical_operators, parity,
)

def audit():
    cert=build_isometry_data()
    data=cert["syndrome_sector_data"]
    hx=edge_incidence_rows()
    selected=[tuple(v) for v in data["selected_X_check_vertex_labels"]]
    check_masks=[hx[RELATIVE_VERTICES.index(v)] for v in selected]
    assert len(check_masks)==5
    lx,lz=logical_operators()
    s4=check_masks[3]

    # Canonical Pauli representation X^x Z^z on the 192 edge qubits.
    xmask=s4
    zmask=lz
    overlap=parity(xmask & zmask)
    assert overlap==0, "S4 and Z_L must commute for the Hermitian product"
    weight_x=xmask.bit_count()
    weight_z=zmask.bit_count()
    weight_y=(xmask & zmask).bit_count()
    support=[i for i in range(192) if ((xmask|zmask)>>i)&1]

    # U = S4 Z_L commutes with the selected X-check family and with logical Z;
    # it has the same logical anticommutation with X_L as Z_L.
    def symp(a,b):
        ax,az=a; bx,bz=b
        return parity((ax & bz) ^ (az & bx))
    logical_x=(lx,0)
    logical_z=(0,lz)
    assert symp((xmask,zmask),logical_x)==1
    assert symp((xmask,zmask),logical_z)==0
    assert all(symp((xmask,zmask),(s,0))==0 for s in check_masks)
    assert all(symp((xmask,zmask),(s,0))==0 for s in hx)
    # The X support also commutes with every relative Z-check (face boundary).
    assert all(parity(xmask & face)==0 for face in face_boundary_rows())

    # Source-level identity on total parity +1:
    # P_f=-Z4 Z5 Z0=+1, U=-Z5=Z4 Z0 -> S4 Z_L.
    # This operator is a sector-controlled logical-Z representative.
    return {
        "physical_qubits":192,
        "source_identity":"U_Z = Z4 Z0 on P_f=+1",
        "css_identity":"U_Z = S4 Z_L",
        "x_support_weight":weight_x,
        "z_support_weight":weight_z,
        "y_overlap_weight":weight_y,
        "union_support_weight":len(support),
        "x_support_indices_0_based":[i for i in range(192) if (xmask>>i)&1],
        "z_support_indices_0_based":[i for i in range(192) if (zmask>>i)&1],
        "union_support_indices_0_based":support,
        "logical_action":{
            "anticommutes_with_X_L":True,
            "commutes_with_Z_L":True,
            "commutes_with_all_five_selected_X_checks":True,\n            "commutes_with_all_62_relative_X_checks":True,\n            "commutes_with_all_relative_Z_checks":True
        },
        "status":"EXACT_PAULI_SUPPORT_FROM_EXISTING_Q6_CSS_ISOMETRY",
        "limitations":[
            "The source splitting and selected X-check family are the existing noncanonical PR #1522 choices.",
            "The 192-edge Pauli support is not yet a gate decomposition or a DQI resource map.",
            "No equality with the 900-qubit DQI circuit is claimed."
        ]
    }

if __name__=="__main__":
    import json
    print(json.dumps(audit(),indent=2,sort_keys=True))
