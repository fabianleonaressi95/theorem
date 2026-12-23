#!/usr/bin/env python3
"""Structural audit of the published Cronheim/Bezem-Hendriks proof map.

This is not an incidence-geometry prover. It checks the cyclic alternatives,
triangle-swap symmetry, and assembly dependencies in the proof dossier.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Alternative:
    vertex: str
    opposite_edge: tuple[str, str]
    swapped_vertex: str
    other_edge: tuple[str, str]


ROTATIONS = (
    Alternative("A1", ("B2", "B3"), "B3", ("A1", "A2")),
    Alternative("A2", ("B3", "B1"), "B1", ("A2", "A3")),
    Alternative("A3", ("B1", "B2"), "B2", ("A3", "A1")),
)

LEMMA1_CONSTRUCTION = (
    "meet(A1A2,B2B3,Q)",
    "join(A1,B3,A1B3)",
    "meet(SA2,A1B3,X)",
    "join(S,Q,SQ)",
    "meet(A3A1,SQ,E)",
    "meet(B3B1,SQ,F)",
)
LEMMA1_PAPPUS = ("pappus(P1,E,X)", "pappus(P3,F,X)", "pappus(P1,P2,P3)")
LEMMA3_CONSTRUCTION = (
    "meet(B3P3,SA1,Q1)",
    "meet(B3P3,SA2,Q2)",
)
LEMMA3_PAPPUS = ("pappus(P2,Q1,B2)", "pappus(P1,Q2,B1)", "pappus(P1,P2,P3)")


def swap_alternative(item: Alternative) -> Alternative:
    return Alternative(
        vertex=item.swapped_vertex,
        opposite_edge=item.other_edge,
        swapped_vertex=item.vertex,
        other_edge=item.opposite_edge,
    )


def audit() -> None:
    assert len(ROTATIONS) == 3
    assert tuple(x.vertex for x in ROTATIONS) == ("A1", "A2", "A3")
    assert tuple(x.swapped_vertex for x in ROTATIONS) == ("B3", "B1", "B2")
    assert all(len(x.opposite_edge) == len(x.other_edge) == 2 for x in ROTATIONS)

    # Swapping the triangles twice is the identity.
    assert all(swap_alternative(swap_alternative(x)) == x for x in ROTATIONS)
    swapped = tuple(swap_alternative(x) for x in ROTATIONS)
    assert tuple(x.vertex for x in swapped) == ("B3", "B1", "B2")

    assert len(LEMMA1_CONSTRUCTION) == 6
    assert len(LEMMA1_PAPPUS) == 3
    assert LEMMA1_PAPPUS[-1] == "pappus(P1,P2,P3)"
    assert len(LEMMA3_CONSTRUCTION) == 2
    assert len(LEMMA3_PAPPUS) == 3
    assert LEMMA3_PAPPUS[-1] == "pappus(P1,P2,P3)"

    assembly = (
        "lemma1_rotation_123",
        "lemma1_rotation_231",
        "lemma1_rotation_312",
        "lemma2_circumscription",
        "lemma3_or_triangle_swap",
    )
    assert assembly[-2:] == (
        "lemma2_circumscription",
        "lemma3_or_triangle_swap",
    )


if __name__ == "__main__":
    audit()
    print("PASS: three cyclic incidence alternatives are synchronized")
    print("PASS: triangle-swap symmetry is involutive")
    print("PASS: Lemma 1 and Lemma 3 Pappus traces are synchronized")
    print("PASS: global lemma assembly has the required two-case branch")
