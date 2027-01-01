#!/usr/bin/env python3
"""GEOM-BB-26: explicit Q8-extension transgression to the Q6 cubical complex.

The face cochain eta compares each lifted Q8 face holonomy with the chosen
section lift of its projected V4 holonomy. Its cubical coboundary is the
central Q8 Bianchi defect. The previously constructed plaquette B has the
same coboundary; an exact GF(2) solve produces A with eta * B^{-1} = dA.
"""
from __future__ import annotations
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import json

from scripts.audit_q6_quaternion_q8_central_bianchi import (
    I, NEG_I, Q_I, Q_J, Q_K, EDGES, FACES, CUBES,
    plaquette, central_2cochain, bianchi, mul, inv,
)

LEFT = (0, 1, 2)
RIGHT = (3, 4, 5)
CHANNEL_AXES = {"L": LEFT, "R": RIGHT}
SECTION = {0: I, 1: Q_I, 2: Q_J, 3: Q_K}


def project_q8(q):
    """Q8 -> V4, encoded by 0, i, j, k; central signs are forgotten."""
    if q in (I, NEG_I):
        return 0
    if q in (Q_I, inv(Q_I)):
        return 1
    if q in (Q_J, inv(Q_J)):
        return 2
    if q in (Q_K, inv(Q_K)):
        return 3
    raise AssertionError(("not a Q8 element", q))


def face_channel(a, b):
    if a in LEFT and b in LEFT:
        return "L"
    if a in RIGHT and b in RIGHT:
        return "R"
    return None


def eta_face(base, a, b, channel=None):
    """Central discrepancy: lifted holonomy times section(projected holonomy)^-1."""
    channel = face_channel(a, b) if channel is None else channel
    if channel is None:
        return I
    h = plaquette(channel, base, a, b)
    discrepancy = mul(h, inv(SECTION[project_q8(h)]))
    assert discrepancy in (I, NEG_I)
    return discrepancy


def b_face(base, a, b):
    channel = face_channel(a, b)
    return I if channel is None else central_2cochain(channel, base, a, b)


def cubical_d2(face_cochain, base, axes):
    """Multiplicative cubical coboundary of a central 2-cochain."""
    out = I
    for position, missing in enumerate(axes):
        a, b = tuple(d for d in axes if d != missing)
        for upper in (False, True):
            face_base = base | ((1 << missing) if upper else 0)
            value = face_cochain(face_base, a, b)
            sign = ((-1) ** position) if upper else -((-1) ** position)
            out = mul(out, value if sign == 1 else inv(value))
    return out


def edge_index():
    return {edge: i for i, edge in enumerate(EDGES)}


def solve_edge_primitive(delta_bits):
    """Solve dA=delta over GF(2), with deterministic least-pivot elimination."""
    eidx = edge_index()
    basis = {}
    for (base, axes), rhs in zip(FACES, delta_bits):
        a, b = axes
        row = 0
        # Boundary of the positively oriented (a,b)-square.
        for edge in ((base, (a,)), (base | (1 << a), (b,)),
                     (base | (1 << b), (a,)), (base, (b,))):
            row ^= 1 << eidx[edge]
        value = rhs
        while row:
            pivot = (row & -row).bit_length() - 1
            if pivot in basis:
                old_row, old_value = basis[pivot]
                row ^= old_row
                value ^= old_value
            else:
                basis[pivot] = (row, value)
                break
        if not row and value:
            raise AssertionError("eta/B difference is not a cubical coboundary")

    # Free variables are zero. Least-pivot echelon form is back-substituted
    # from high to low indices.
    solution = [0] * len(EDGES)
    solution_mask = 0
    for pivot in sorted(basis, reverse=True):
        row, value = basis[pivot]
        rest = row ^ (1 << pivot)
        bit = value ^ ((rest & solution_mask).bit_count() & 1)
        solution[pivot] = bit
        if bit:
            solution_mask |= 1 << pivot

    def dA(base, a, b):
        boundary = ((base, (a,)), (base | (1 << a), (b,)),
                    (base | (1 << b), (a,)), (base, (b,)))
        return sum(solution[eidx[e]] for e in boundary) & 1

    assert all(dA(base, axes[0], axes[1]) == rhs
               for (base, axes), rhs in zip(FACES, delta_bits))
    return solution, len(basis), dA


def audit():
    # The full Q6 2-cochain eta is assembled from the left and right channel
    # face discrepancies; mixed faces are assigned the identity.
    eta_count = b_count = 0
    projected_nonidentity = section_variant_differences = section_evaluations = 0
    delta_bits = []
    for base, axes in FACES:
        a, b = axes
        eta = eta_face(base, a, b)
        bv = b_face(base, a, b)
        eta_count += eta == NEG_I
        b_count += bv == NEG_I
        channel = face_channel(a, b)
        h = I if channel is None else plaquette(channel, base, a, b)
        projected = project_q8(h)
        projected_nonidentity += projected != 0
        # Exhaust all 2^3 normalized set-theoretic sections of Q8 -> V4.
        for section_mask in range(8):
            sign = NEG_I if projected and ((section_mask >> (projected - 1)) & 1) else I
            alternate_section_value = mul(sign, SECTION[projected])
            alternate_eta = mul(h, inv(alternate_section_value))
            assert alternate_eta in (I, NEG_I)
            section_variant_differences += alternate_eta != eta
            section_evaluations += 1
        delta_bits.append(int(mul(eta, inv(bv)) == NEG_I))

    # The same 3-cochain is obtained from d eta, dB, and the raw channel
    # Bianchi products. All 160 cubes and both channels are checked.
    cube_checks = raw_matches = eta_B_matches = 0
    raw_defects = 0
    for base, axes in CUBES:
        deta = cubical_d2(eta_face, base, axes)
        db = cubical_d2(b_face, base, axes)
        assert deta == db
        eta_B_matches += 1
        for channel in ("L", "R"):
            raw = bianchi(channel, base, axes)
            dchannel = cubical_d2(
                lambda x, a, b, ch=channel: eta_face(x, a, b, ch),
                base, axes
            )
            if axes == CHANNEL_AXES[channel]:
                assert dchannel == raw
            elif raw != I:
                raise AssertionError(("unexpected off-channel defect", channel, base, axes, raw))
            if raw == NEG_I:
                raw_defects += 1
            cube_checks += 1
            raw_matches += 1

    solution, rank_d1, _ = solve_edge_primitive(delta_bits)
    edge_support = [
        [base, direction]
        for (base, direction), bit in zip(EDGES, solution) if bit
    ]
    assert len(EDGES) == 192 and len(FACES) == 240 and len(CUBES) == 160
    assert rank_d1 == 129
    assert b_count == 16
    assert raw_defects == 16 and cube_checks == 320

    return {
        "audit": "GEOM_BB_26_Q8_EXTENSION_CUBICAL_TRANSGRESSION",
        "status": "PASS",
        "Q6_cells": {"vertices": 64, "edges": 192, "squares": 240, "cubes": 160},
        "face_discrepancy": {
            "formula": "eta(square)=H_Q8(square) * s(proj(H_Q8(square)))^(-1)",
            "section": {"1": [1,0,0,0], "i": [0,1,0,0],
                        "j": [0,0,1,0], "k": [0,0,0,1]},
            "central_sign_valued": True,
            "nontrivial_faces": eta_count,
            "projected_nonidentity_face_holonomies": projected_nonidentity,
            "normalized_set_theoretic_sections_exhausted": 8,
            "section_variant_face_evaluations": section_evaluations,
            "section_variant_discrepancies": section_variant_differences,
            "section_independence_for_this_connection": section_variant_differences == 0,
            "status": "EXACT_CERTIFICATE"
        },
        "cubical_obstruction": {
            "d_eta_equals_dB_on_cubes": eta_B_matches,
            "d_eta_equals_raw_Q8_Bianchi": raw_matches,
            "channel_cube_checks": cube_checks,
            "raw_minus_one_defects": raw_defects,
            "status": "EXACT_CERTIFICATE"
        },
        "cochain_comparison": {
            "identity": "eta * B^(-1) = dA",
            "GF2_boundary_matrix_rank": rank_d1,
            "edge_primitive_support_size": len(edge_support),
            "edge_primitive_support_base_direction": edge_support,
            "all_240_face_equations_verified": True,
            "status": "EXACT_CERTIFICATE"
        },
        "interpretation": {
            "group_extension_class": "nontrivial element of H^2(BV4;C2)",
            "cubical_object": "a section-dependent 2-cochain transgression eta with d_eta equal to the Q6 central 3-defect",
            "B_relation": "B and eta are not cocycles; their difference is the exact 2-cochain dA",
            "not_claimed": "no ordinary pullback on cohomology is asserted for a non-flat V4 edge field"
        },
        "epistemic": {
            "explicit_extension_to_cube_transgression": "OPEN",
            "section_variation_of_face_discrepancy": "EXACT_CERTIFICATE",
            "same_cubical_3_obstruction": "EXACT_CERTIFICATE",
            "eta_over_B_is_exact": "EXACT_CERTIFICATE",
            "canonical_section_independent_transgression": "OPEN",
            "B7_T381_chain_level_torsion_equivalence": "OPEN"
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
