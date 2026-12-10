#!/usr/bin/env python3
"""H3: Leray-Serre spectral sequence for the canonical T6 Borel fibration.

For each of the two explicitly audited G-actions on T6, the map
  T6 -> EG x_G T6 -> BG
is the associated bundle of the universal principal G-bundle EG -> BG.
The H2 exact character audit computes every E2^{0,q}; finite-group
averaging over Q kills E2^{p,q} for p>0. Thus the whole E2 page is zero.

This is not a fibration supplied by Adiprasito's manifold metro data.
The script deliberately records that distinction and does not infer a
metro, a regular-neighbourhood fibration, or a Lefschetz map from Borel
cohomology.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_q6_h2_torus_borel_v6 import compute_certificate as h2_torus_certificate


def compute_certificate():
    h2 = h2_torus_certificate()
    conventions = h2["action_convention_audit"]
    rows = {}
    for name, data in conventions.items():
        numerators = data["invariant_character_inner_product_numerators"]
        denominator = data["denominator"]
        if denominator != 4608:
            raise AssertionError("unexpected group order in H2 character certificate")
        if numerators != [0] * 7:
            raise AssertionError("some E2^(0,q) invariant space is nonzero")
        rows[name] = {
            "fiber_cohomology_dimensions": data["exterior_dimensions"],
            "E2_p0_dimensions_q0_to_q6": [0] * 7,
            "E2_positive_p_columns": "0 for every p>0 and q",
            "differentials": "all zero; every E2 term is zero",
            "transgressions": "all zero; no source or target classes",
            "E_infinity": "zero in every bidegree",
            "associated_graded_total_cohomology": "zero in every total degree",
        }

    return {
        "status": "EXACT_CERTIFICATE",
        "fibration": {
            "fiber": "F=T6=(S1)^6",
            "base": "B=BG, the classifying space of the finite group G",
            "total_space": "E=EG x_G T6",
            "projection": "[e,x] -> [e]",
            "fiber_inclusion": "x -> [e0,x] over the chosen basepoint [e0]",
            "structure_group": "G=(B3 x B3) semidirect C2, order 4608",
            "construction": "associated bundle to the universal principal G-bundle EG -> BG",
            "is_fibration": True,
            "local_coefficients": "the rational G-module V6 from H1, pulled back from BG",
            "base_fundamental_group": "pi1(BG)=G; its action on H^q(T6;Q) tensor V6 is diagonal",
            "convergence": "first-quadrant Serre spectral sequence; fiber has finite CW type and each total degree has a finite filtration",
        },
        "spectral_sequence": {
            "E2": "E2^{p,q}=H^p(G; H^q(T6;Q) tensor V6), 0<=q<=6",
            "positive_group_cohomology": "H^p(G;M)=0 for p>0 for every rational G-module M, by averaging since |G|=4608 is invertible in Q",
            "p0_column": "E2^{0,q}=(Lambda^q H1(T6;Q) tensor V6)^G; all seven dimensions are exactly zero",
            "differentials": "d_r:E_r^{p,q}->E_r^{p+r,q-r+1}; all vanish because E2 is identically zero",
            "extensions": "none; every associated-graded term is zero",
            "abutment": "H_G^n(T6;V6)=0 for all n",
        },
        "action_conventions": rows,
        "relation_to_adiprasito_9_2": {
            "theorem_9_2_requires_this_fibration": False,
            "reason": "The cited manifold theorem is formulated through a PL manifold, a codimension-zero metro, regular-neighbourhood/star-union and link conditions, ambient homology injections, and Artinian/socle face-ring Lefschetz maps. It contains no fibration F->E->B hypothesis.",
            "track_A": "M3=D(H) and its genus-129 core; no fiber, total space, base, projection, or structure group for a metro fibration has been defined by the current certificates.",
            "track_B": "M6=D([0,1]^6)~=S6 with Delta=C^(2); no metro fibration has been defined. The canonical T6 Borel bundle is a separate construction.",
            "conclusion": "The Borel Serre calculation is exact but cannot certify metro conditions, the H0/H1 railway gates, Artinian reductions, or Lefschetz maps for either manifold target.",
        },
        "scope_warning": (
            "The exact spectral-sequence result is for the two explicit candidate "
            "G-actions on T6 tested in H2. T212's source convention must still be "
            "resolved. No fibration for the Adiprasito metro has been constructed "
            "or is asserted."
        ),
    }


def main():
    result = compute_certificate()
    output = Path(__file__).resolve().parents[2] / "audits" / "Q6_H3_BOREL_SERRE_V6.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
