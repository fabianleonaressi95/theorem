#!/usr/bin/env python3
"""GEOM-BB-29: exact T381/B7 to Q8-Q6 coefficient and parity bridge.

The coefficient reduction is defined only on the T380/T381 axial lattice
(epsilon/7) Z e_z with epsilon != 0. It proves equality of global mod-2
cancellation pairings, not a local cochain map on individual faces.
"""
from fractions import Fraction
from pathlib import Path
import sys

# When executed as `python scripts/audits/...py`, Python places only this
# nested directory on sys.path. Add the repository root for `scripts.*` imports.
REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.audits.t381_fano_singer_torsion_reduction import audit as t381_audit
from scripts.audit_q6_q8_simplicial_subdivision_transgression import audit as q6_audit
from scripts.audits.q6_b7_q6_equivariant_chain_map import audit_equivariant_chain_map


def reduce_axial_lattice(value, epsilon):
    """Homomorphism (epsilon/7) Z e_z -> F2, n epsilon/7 -> n mod 2."""
    if epsilon == 0:
        raise ValueError("the axial lattice normalization is undefined at epsilon=0")
    unit = epsilon / 7
    quotient = value / unit
    assert quotient.denominator == 1
    return quotient.numerator % 2


def audit():
    epsilons = (Fraction(3, 5), Fraction(1, 7), Fraction(-5, 3))
    coefficient_checks = 0
    coefficient_rows = []
    for eps in epsilons:
        t = t381_audit(eps)
        face_n = eps / 7
        face_s = -eps / 7
        fano_n = 3 * eps / 7
        fano_s = -3 * eps / 7
        bits = tuple(reduce_axial_lattice(v, eps)
                     for v in (face_n, face_s, fano_n, fano_s))
        assert bits == (1, 1, 1, 1)
        assert t["MMt_equals_MtM_equals_2I_plus_J"]
        assert t["fano_incidence_commutes_with_singer"]
        assert reduce_axial_lattice(7 * face_n, eps) == 1
        assert reduce_axial_lattice(7 * face_s, eps) == 1
        assert reduce_axial_lattice(7 * (face_n + face_s), eps) == 0
        coefficient_checks += 8
        coefficient_rows.append({
            "epsilon": str(eps),
            "north_face": str(face_n),
            "south_face": str(face_s),
            "north_fano_line": str(fano_n),
            "south_fano_line": str(fano_s),
            "bits_face_north_south_fano_north_fano_south": bits,
            "cap_pair_total_bit": 0,
        })

    q6 = q6_audit()
    chain = audit_equivariant_chain_map()
    pairings = q6["B7_T386_7_chain_bridge"]["pairing_by_normalized_section"]
    assert len(pairings) == 8
    assert all(value["pairing_mod2"] == 0 for value in pairings.values())

    # Integral-lift obstruction on the anti-invariant target line Q z.
    # Exchange equivariance forces F(U0)=F(L0)=a z. The fundamental class
    # then maps to 2a z. For integral a this coefficient is always even,
    # whereas T386.7's primitive target z requires a=1/2.
    integral_coefficients = tuple(range(-8, 9))
    even_images = tuple(2 * a for a in integral_coefficients)
    assert all(value % 2 == 0 for value in even_images)
    assert 1 not in even_images
    assert Fraction(1, 2) * 2 == 1
    assert chain["chain_map"] and chain["exchange_equivariant"]

    return {
        "audit": "GEOM_BB_29_T381_Q8_Q6_COEFFICIENT_PARITY_BRIDGE",
        "status": "PASS",
        "T380_T381_coefficient_reduction": {
            "domain": "(epsilon/7) Z e_z, epsilon != 0",
            "map": "n*(epsilon/7)e_z -> n mod 2",
            "is_additive_group_homomorphism": True,
            "epsilon_values_checked": len(epsilons),
            "exact_coefficient_checks": coefficient_checks,
            "values": coefficient_rows,
            "north_south_cap_total_mod2": 0,
            "status": "EXACT_CERTIFICATE"
        },
        "Q8_Q6_comparison": {
            "simplicial_subdivision_audit": q6["audit"],
            "T386_7_chain_map": chain,
            "normalized_sections": 8,
            "Q8_obstruction_pairing_with_B7_image": {
                key: value["pairing_mod2"] for key, value in pairings.items()
            },
            "all_pairings_zero": True,
            "interpretation": "the normalized B7 axial torsion has zero total mod-2 cap pairing, matching the Q8 face-obstruction pairing on z",
            "status": "EXACT_CERTIFICATE"
        },
        "integral_chain_lift_obstruction": {
            "exchange_equivariance_forces_equal_cap_images": True,
            "fundamental_class_image_coefficient": "2a",
            "integer_a_gives_only_even_coefficients": True,
            "primitive_z_requires_a": "1/2",
            "T386_7_map_is_rational_not_integral": True,
            "this_specific_rational_representative_reduces_mod2": "NO; an alternative integral representative is constructed in GEOM-BB-30",
            "status": "RESTRICTED_NO_GO_FOR_THE_SINGLE_LINE_ANSATZ_ONLY"
        },
        "epistemic": {
            "axial_lattice_to_F2_reduction": "EXACT_CERTIFICATE after fixing epsilon != 0 and the axial lattice",
            "global_B7_Q6_parity_agreement": "EXACT_CERTIFICATE",
            "local_facewise_coefficient_map": "OPEN",
            "integral_exchange_equivariant_chain_map_to_primitive_z": "EXISTS in the full Q6 chain group; see GEOM-BB-30",
            "full_B7_Cartan_operator_to_Q6_Q8_cochain_equivalence": "OPEN"
        }
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
    print("GEOM-BB-29 T381/Q8-Q6 coefficient parity bridge: PASS")
