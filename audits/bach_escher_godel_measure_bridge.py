"""Finite, exact audit for selector obstructions on the six-cube.

This module deliberately makes no claim that a finite Q6 computation resolves
Lebesgue non-measurability or Banach--Tarski in a continuum limit.
"""
from __future__ import annotations

from itertools import product


def q6_vertices() -> tuple[tuple[int, ...], ...]:
    return tuple(product((0, 1), repeat=6))


def xor_action(vertex: tuple[int, ...], group_element: tuple[int, ...]):
    """Regular translation action of (Z/2Z)^6 on Q6."""
    return tuple(a ^ b for a, b in zip(vertex, group_element))


def orbit(vertex, group):
    return frozenset(xor_action(vertex, g) for g in group)


def fixed_points_of_orbit_action(orbit_set, group):
    """Points fixed by every element of the acting group."""
    return frozenset(
        x for x in orbit_set
        if all(xor_action(x, g) == x for g in group)
    )


def equivariant_section_exists_on_transitive_orbit(orbit_set, group):
    """For trivial action on the orbit space, an equivariant section
    must select a point fixed by the whole group.
    """
    return bool(fixed_points_of_orbit_action(orbit_set, group))


def exact_q6_selector_audit():
    vertices = q6_vertices()
    group = vertices  # (Z/2Z)^6, acting by XOR translations
    whole_orbit = orbit(vertices[0], group)
    fixed = fixed_points_of_orbit_action(whole_orbit, group)
    return {
        "vertices": len(vertices),
        "group_order": len(group),
        "orbit_size": len(whole_orbit),
        "global_fixed_points": len(fixed),
        "equivariant_section_exists": bool(fixed),
        "status": "EXACT_CERTIFICATE",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(exact_q6_selector_audit(), sort_keys=True, indent=2))
