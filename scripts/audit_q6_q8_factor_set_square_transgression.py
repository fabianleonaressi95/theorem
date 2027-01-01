#!/usr/bin/env python3
"""GEOM-BB-27: exact factor-set decomposition of Q8 face discrepancies.

The Q8 -> V4 extension factor set is evaluated along the four oriented
edges of every Q6 square. This is a local bar-resolution/2-group formula;
it is not presented as an ordinary pullback along a flat V4 cocycle.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_quaternion_q8_central_bianchi import (
    I, NEG_I, Q_I, Q_J, Q_K, FACES, CUBES, link, plaquette, central_2cochain, bianchi, mul, inv,
)
from scripts.audit_q6_extension_cubical_transgression import (
    project_q8, face_channel,
)

S0 = {0: I, 1: Q_I, 2: Q_J, 3: Q_K}
CHANNEL_AXES = {"L": (0, 1, 2), "R": (3, 4, 5)}


def factor_set(a: int, b: int, section=S0):
    """alpha_s(a,b)=s(a)s(b)s(a+b)^(-1), with V4 encoded by XOR."""
    return mul(mul(section[a], section[b]), inv(section[a ^ b]))


def section_from_mask(mask: int):
    """All normalized sections, independently sign-flipping i,j,k."""
    signs = {
        1: NEG_I if mask & 1 else I,
        2: NEG_I if mask & 2 else I,
        3: NEG_I if mask & 4 else I,
    }
    return {
        0: I,
        1: mul(signs[1], S0[1]),
        2: mul(signs[2], S0[2]),
        3: mul(signs[3], S0[3]),
    }


def square_edge_word(channel, base, a, b):
    """Return Q8 edge lifts and projected V4 labels in boundary order."""
    if channel is None:
        return ((I, 0, False), (I, 0, False), (I, 0, True), (I, 0, True))
    xa = base | (1 << a)
    xb = base | (1 << b)
    return (
        (link(channel, a, base), project_q8(link(channel, a, base)), False),
        (link(channel, b, xa), project_q8(link(channel, b, xa)), False),
        (inv(link(channel, a, xb)), project_q8(link(channel, a, xb)), True),
        (inv(link(channel, b, base)), project_q8(link(channel, b, base)), True),
    )


def factor_set_square(channel, base, a, b):
    """Multiply edge-level factor-set terms to recover eta for section S0."""
    central = I
    accumulated = 0
    word = square_edge_word(channel, base, a, b)
    for q_edge, edge_label, reversed_edge in word:
        # Since V4 has exponent two, the reverse edge has the same V4 label.
        # s(g)^(-1) = alpha(g,g)^(-1) s(g) for normalized S0.
        inverse_correction = inv(factor_set(edge_label, edge_label)) if reversed_edge else I
        assert q_edge == mul(inverse_correction, S0[edge_label])
        central = mul(central, inverse_correction)
        central = mul(central, factor_set(accumulated, edge_label))
        accumulated ^= edge_label

    holonomy = I if channel is None else plaquette(channel, base, a, b)
    eta = mul(holonomy, inv(S0[accumulated]))
    assert project_q8(holonomy) == accumulated
    assert central in (I, NEG_I)
    assert central == eta
    return eta, accumulated, len(word)



def eta_for_section(mask, base, a, b):
    channel = face_channel(a, b)
    holonomy = I if channel is None else plaquette(channel, base, a, b)
    projected = project_q8(holonomy)
    return mul(holonomy, inv(section_from_mask(mask)[projected]))


def b_face(base, a, b):
    channel = face_channel(a, b)
    return I if channel is None else central_2cochain(channel, base, a, b)


def cubical_d2(face_cochain, base, axes):
    """Multiplicative cubical coboundary of a central face cochain."""
    out = I
    for position, missing in enumerate(axes):
        a, b = tuple(d for d in axes if d != missing)
        for upper in (False, True):
            face_base = base | ((1 << missing) if upper else 0)
            value = face_cochain(face_base, a, b)
            sign = ((-1) ** position) if upper else -((-1) ** position)
            out = mul(out, value if sign == 1 else inv(value))
    return out


def audit():
    # The central extension factor set is normalized and satisfies the
    # 2-cocycle identity on every triple of V4 elements.
    cocycle_checks = 0
    for a in range(4):
        for b in range(4):
            for c in range(4):
                lhs = mul(factor_set(a, b), factor_set(a ^ b, c))
                rhs = mul(factor_set(b, c), factor_set(a, b ^ c))
                assert lhs == rhs
                cocycle_checks += 1

    # Every normalized section is a 1-cochain change of S0; verify the
    # standard coboundary law for the factor set on all 8 x 16 pairs.
    section_cocycle_checks = 0
    for mask in range(8):
        section = section_from_mask(mask)
        lam = {0: I}
        for g in (1, 2, 3):
            lam[g] = mul(section[g], inv(S0[g]))
        for a in range(4):
            for b in range(4):
                expected = mul(
                    mul(mul(lam[a], lam[b]), inv(lam[a ^ b])),
                    factor_set(a, b),
                )
                assert factor_set(a, b, section) == expected
                section_cocycle_checks += 1

    projected_counts = {0: 0, 1: 0, 2: 0, 3: 0}
    eta_nontrivial = 0
    decomposition_checks = section_checks = section_discrepancies = 0
    for base, axes in FACES:
        a, b = axes
        channel = face_channel(a, b)
        holonomy = I if channel is None else plaquette(channel, base, a, b)
        projected = project_q8(holonomy)
        projected_counts[projected] += 1

        eta0, word_product, edge_count = factor_set_square(channel, base, a, b)
        eta_direct = mul(holonomy, inv(S0[projected]))
        assert eta0 == eta_direct
        assert edge_count == 4
        decomposition_checks += 1
        eta_nontrivial += eta0 == NEG_I

        for mask in range(8):
            section = section_from_mask(mask)
            eta_variant = mul(holonomy, inv(section[projected]))
            lam = mul(section[projected], inv(S0[projected]))
            expected = mul(eta0, inv(lam))
            assert eta_variant == expected
            section_checks += 1
            section_discrepancies += eta_variant != eta0

    # The section-dependent face cochain has a section-independent cubical
    # coboundary. Verify d eta_s = dB and the raw channel Bianchi obstruction
    # for every normalized section and every geometric cube.
    cubical_checks = section_coboundary_checks = raw_bianchi_checks = 0
    canonical_deta = {}
    for base, axes in CUBES:
        canonical_deta[(base, axes)] = cubical_d2(
            lambda x, a, b: eta_for_section(0, x, a, b), base, axes
        )
    for mask in range(8):
        for base, axes in CUBES:
            deta = cubical_d2(
                lambda x, a, b, m=mask: eta_for_section(m, x, a, b),
                base, axes
            )
            db = cubical_d2(b_face, base, axes)
            assert deta == db
            assert deta == canonical_deta[(base, axes)]
            cubical_checks += 1
            section_coboundary_checks += 1
            for channel in ("L", "R"):
                raw = bianchi(channel, base, axes)
                if axes == CHANNEL_AXES[channel]:
                    assert deta == raw
                else:
                    assert raw == I
                raw_bianchi_checks += 1

    assert len(FACES) == 240
    assert len(CUBES) == 160
    assert projected_counts == {0: 144, 1: 32, 2: 32, 3: 32}
    assert decomposition_checks == 240
    assert section_checks == 1920
    assert section_discrepancies == 384
    assert cubical_checks == 1280
    assert section_coboundary_checks == 1280
    assert raw_bianchi_checks == 2560

    return {
        "audit": "GEOM_BB_27_Q8_FACTOR_SET_SQUARE_TRANSGRESSION",
        "status": "PASS",
        "extension": {
            "group_extension": "1 -> C2 -> Q8 -> V4 -> 1",
            "factor_set": "alpha_s(a,b)=s(a)s(b)s(a+b)^(-1)",
            "normalized_factor_set_cocycle_checks": cocycle_checks,
            "section_coboundary_checks": section_cocycle_checks,
            "negative_factor_set_pairs_for_S0": sum(
                factor_set(a, b) == NEG_I for a in range(4) for b in range(4)
            ),
        },
        "Q6_square_transgression": {
            "oriented_edge_word": "(a at x)(b at x+a)(a at x+b)^(-1)(b at x)^(-1)",
            "factor_set_product_equals_eta_on_faces": decomposition_checks,
            "projected_face_holonomies": {
                "identity": projected_counts[0],
                "i": projected_counts[1],
                "j": projected_counts[2],
                "k": projected_counts[3],
            },
            "nontrivial_eta_faces_for_S0": eta_nontrivial,
        },
        "cubical_transgression": {
            "sections_checked": 8,
            "geometric_cubes": 160,
            "d_eta_equals_dB_checks": cubical_checks,
            "d_eta_section_independence_checks": section_coboundary_checks,
            "raw_channel_bianchi_checks": raw_bianchi_checks,
            "status": "EXACT_CERTIFICATE",
        },
        "section_change": {
            "normalized_sections": 8,
            "face_section_evaluations": section_checks,
            "section_dependent_face_values": section_discrepancies,
            "law": "eta_s'(square)=eta_s(square)*lambda(projected_holonomy(square))^(-1)",
            "status": "EXACT_CERTIFICATE",
        },
        "interpretation": {
            "proved": "The Q8 extension factor set, evaluated along the ordered projected edge word with inverse-edge corrections, reproduces the central face discrepancy eta.",
            "not_claimed": "No ordinary cohomology pullback along a flat V4 1-cocycle is asserted; the projected Q6 edge field is generally curved.",
            "next": "Promote the verified section-independent cubical 3-defect to a full simplicial/2-group cochain map and compare with B7 T381.",
        },
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
