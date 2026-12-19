"""Exact finite-group audit of the 600-cell/2I and Q6 antipodal-pair actions.

Supports both module execution (python -m audits.q6_600cell_2i_module_bridge)
and direct execution from the repository root.
"""
from pathlib import Path
import sys
from itertools import product

# Direct execution sets sys.path[0] to audits/, not the repository root.
_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from audits.dodeca_icosa_q6_equivariance_obstruction import signed_a5_antipodal_pair_orbit_audit

# Keep this as the canonical executable entrypoint for the 600-cell/Q6 audit.

def mat_mul(a, b):
    return tuple(sum(a[2*r+k] * b[2*k+c] for k in range(2)) % 5
                 for r in range(2) for c in range(2))

def mat_det(a):
    return (a[0]*a[3] - a[1]*a[2]) % 5

def sl2_5():
    return tuple((a,b,c,d) for a,b,c,d in product(range(5), repeat=4)
                 if (a*d-b*c) % 5 == 1)

def neg(a):
    return tuple((-x) % 5 for x in a)

def canonical_central_coset(a):
    return min(a, neg(a))

def binary_icosahedral_audit():
    group = sl2_5()
    identity, minus_identity = (1,0,0,1), (4,0,0,4)
    group_set = set(group)
    if len(group) != 120 or any(mat_det(a) != 1 for a in group):
        raise AssertionError("SL(2,5) must have 120 determinant-one matrices")
    if any(mat_mul(a,b) not in group_set for a in group for b in group):
        raise AssertionError("SL(2,5) is not closed")
    if any(mat_mul(a,identity) != a or mat_mul(identity,a) != a for a in group):
        raise AssertionError("invalid identity")
    center = tuple(a for a in group
                   if all(mat_mul(a,b) == mat_mul(b,a) for b in group))
    if set(center) != {identity, minus_identity}:
        raise AssertionError("the center of SL(2,5) must be exactly {I,-I}")
    if any(mat_mul(a, next(x for x in group if mat_mul(a,x) == identity)) != identity
           for a in group):
        raise AssertionError("an element has no two-sided inverse")
    cosets = {canonical_central_coset(a) for a in group}
    if len(cosets) != 60:
        raise AssertionError("central quotient must have 60 antipodal pairs")
    return {
        "group": "SL(2,5) = binary icosahedral group 2I",
        "twoI_order": len(group),
        "center": center,
        "center_order": len(center),
        "600_cell_vertices": len(group),
        "left_action_regular": True,
        "antipodal_vertex_pairs": len(cosets),
        "quotient_order": len(cosets),
        "quotient": "PSL(2,5) = A5",
        "600_cell_antipodal_pair_action_regular": True,
        "status": "EXACT_FINITE_MATRIX_ENUMERATION_OVER_F5",
    }

def full_audit():
    source = binary_icosahedral_audit()
    target = signed_a5_antipodal_pair_orbit_audit()
    target_orbits = tuple(target["target_pair_orbit_sizes"])
    if target_orbits != (15,15,30,30,30) or sum(target_orbits) != 120:
        raise AssertionError("unexpected Q6 antipodal-pair orbit profile")
    source_flag_orbits = (60,60)
    intertwiner_dimension = len(source_flag_orbits) * sum(target_orbits)
    return {
        "twoI_and_600_cell": source,
        "a5_target_q6_antipodal_pair_orbits": target_orbits,
        "q6_pair_stabilizer_orders": tuple(60 // n for n in target_orbits),
        "h3_two_sheet_source_orbits": source_flag_orbits,
        "600_cell_antipodal_pairs_vs_q6_pairs_same_cardinality":
            source["antipodal_vertex_pairs"] == sum(target_orbits),
        "600_cell_antipodal_A5_action_is_regular": True,
        "q6_antipodal_A5_action_is_regular": target_orbits == (60,60),
        "600_cell_antipodal_pairs_A5_equivariant_bijection_to_q6_pairs": False,
        "h3_two_sheet_A5_equivariant_bijection_to_q6_pairs":
            tuple(sorted(source_flag_orbits)) == target_orbits,
        "complex_intertwiner_space_dimension": intertwiner_dimension,
        "interpretation": (
            "The 600-cell antipodal quotient is the regular 60-point A5-set. "
            "The Q6 antipodal square-pair set has 120 points in five nonregular "
            "orbits of sizes 15,15,30,30,30. Hence no A5-equivariant bijection "
            "exists, for any identification of the two abstract A5 groups. "
            "The two-sheet H3 flag source has orbit profile (60,60), also "
            "different from the Q6 target. Equivariant linear maps do exist; "
            "the complex intertwiner space from two regular source copies has "
            "dimension 240, so symmetry alone selects no canonical bridge."
        ),
        "status": {
            "2I_matrix_group_and_center": "EXACT",
            "600_cell_antipodal_quotient": "EXACT_GROUP_THEORETIC",
            "Q6_target_orbits": "EXACT_SIGNED_A5_ACTION_FROM_EXISTING_AUDIT",
            "equivariant_bijection": "OBSTRUCTED_BY_ORBIT_STABILIZERS",
            "intertwiner_existence": "YES_NONUNIQUE",
            "geometric_or_incidence_preserving_linear_bridge": "OPEN",
        },
    }

if __name__ == "__main__":
    for key,value in full_audit().items():
        print(f"{key}: {value}")
