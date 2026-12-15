#!/usr/bin/env python3
"""Exact C3-equivariant chain-level map from the 49 mixed Q6 states to H_3.

The map is built from boundaries of 4-cells in the full 6-cube. It avoids
choosing an RREF basis of ker(partial_3) and avoids a Reynolds-averaged dense
seed. A deterministic greedy rule selects 16 free C3-orbits of 4-cells plus
one orbit-sum for the fixed mixed state.

Standard library only. Run from repository root:
    python scripts/audit_q6_c3_orbit_chain_map.py
"""
from __future__ import annotations

import json

from audit_q6_cubical_hodge import (
    N,
    cells_of_dimension,
    boundary_matrix,
    exact_rank,
    permute_cubical_cell,
)

COORDINATE_CYCLE = (1, 2, 0, 4, 5, 3)


def rotate_vector(v: int) -> int:
    return sum(((v >> i) & 1) << ((i + 1) % 3) for i in range(3))


def mixed_state_orbits():
    states = [(left, right) for left in range(1, 8) for right in range(1, 8)]
    unseen = set(states)
    orbits = []
    while unseen:
        start = min(unseen)
        orbit = []
        current = start
        for _ in range(3):
            orbit.append(current)
            current = (rotate_vector(current[0]), rotate_vector(current[1]))
        if current != start or len(set(orbit)) not in (1, 3):
            raise AssertionError("Invalid C3 orbit on mixed states")
        unique_orbit = list(dict.fromkeys(orbit))
        if len(unique_orbit) == 1:
            if start != (7, 7):
                raise AssertionError("Unexpected fixed mixed state")
            unseen.remove(start)
        else:
            unseen.difference_update(unique_orbit)
        orbits.append(unique_orbit)
    return states, orbits


def oriented_cell_orbits(cells, dimension):
    """C3-orbits with orientation signs transported along the orbit."""
    unseen = set(cells)
    index = {cell: i for i, cell in enumerate(cells)}
    orbits = []
    while unseen:
        start = min(unseen)
        current = start
        sign_total = 1
        orbit = []
        for _ in range(3):
            orbit.append((current, sign_total))
            image, sign = permute_cubical_cell(current, COORDINATE_CYCLE)
            current = image
            sign_total *= sign
        if current != start or sign_total != 1:
            raise AssertionError("The induced oriented C3 action does not have order 3")
        if len({cell for cell, _ in orbit}) != 3:
            raise AssertionError("A 4-cell unexpectedly has a nontrivial stabilizer")
        for cell, _ in orbit:
            unseen.discard(cell)
        orbits.append(orbit)
    return orbits, index


def oriented_boundary_vector(orbit_entry, cell_index, boundary_columns):
    cell, orientation_sign = orbit_entry
    column = boundary_columns[cell_index[cell]]
    return {row: orientation_sign * value for row, value in column.items()}


def add_vectors(vectors):
    result = {}
    for vector in vectors:
        for row, value in vector.items():
            result[row] = result.get(row, 0) + value
    return {row: value for row, value in result.items() if value}


def apply_c3_to_chain(vector, cells_3, cell_index):
    result = {}
    for source, coefficient in vector.items():
        image, sign = permute_cubical_cell(cells_3[source], COORDINATE_CYCLE)
        target = cell_index[image]
        result[target] = result.get(target, 0) + sign * coefficient
    return {row: value for row, value in result.items() if value}


def multiply_boundary(boundary_columns, chain):
    result = {}
    for column, coefficient in chain.items():
        for row, value in boundary_columns[column].items():
            result[row] = result.get(row, 0) + coefficient * value
    return {row: value for row, value in result.items() if value}


def main():
    cells_2 = cells_of_dimension(2)
    cells_3 = cells_of_dimension(3)
    cells_4 = cells_of_dimension(4)
    boundary_3 = boundary_matrix(cells_3, cells_2)
    boundary_4 = boundary_matrix(cells_4, cells_3)

    states, state_orbits = mixed_state_orbits()
    fixed_orbits = [orbit for orbit in state_orbits if len(orbit) == 1]
    free_state_orbits = [orbit for orbit in state_orbits if len(orbit) == 3]
    if len(states) != 49 or len(fixed_orbits) != 1 or len(free_state_orbits) != 16:
        raise AssertionError("Unexpected C3 orbit decomposition of the 49 mixed states")
    fixed_state = fixed_orbits[0][0]

    cell_orbits, cell_index = oriented_cell_orbits(cells_4, 4)
    if len(cells_4) != 60 or len(cell_orbits) != 20:
        raise AssertionError("Unexpected C3 orbit decomposition of 4-cells")

    orbit_vectors = [
        [
            oriented_boundary_vector(entry, cell_index, boundary_4)
            for entry in orbit
        ]
        for orbit in cell_orbits
    ]

    # The first lexicographic 4-cell orbit supplies an invariant cycle for
    # the unique fixed mixed state.
    fixed_cycle = add_vectors(orbit_vectors[0])
    selected = []
    columns = [fixed_cycle]
    current_rank = exact_rank(columns)

    # Deterministic greedy selection: accept an orbit only when all three
    # oriented boundary vectors increase the exact rank by three.
    for orbit_index in range(1, len(cell_orbits)):
        candidate = columns + orbit_vectors[orbit_index]
        candidate_rank = exact_rank(candidate)
        if candidate_rank == current_rank + 3:
            selected.append(orbit_index)
            columns.extend(orbit_vectors[orbit_index])
            current_rank = candidate_rank
        if len(selected) == 16:
            break

    if len(selected) != 16 or current_rank != 49:
        raise AssertionError(
            f"Could not construct a 49-basis: selected={len(selected)}, rank={current_rank}"
        )

    # Assign the 16 selected target orbits to the 16 domain orbits in
    # lexicographic order. Each assignment is C3-equivariant by orbit transport.
    state_map = {fixed_state: fixed_cycle}
    for domain_orbit, target_orbit_index in zip(free_state_orbits, selected):
        target_vectors = orbit_vectors[target_orbit_index]
        for state, chain in zip(domain_orbit, target_vectors):
            state_map[state] = chain

    if set(state_map) != set(states):
        raise AssertionError("The map is not defined on all 49 mixed states")

    map_columns = [state_map[state] for state in states]
    map_rank = exact_rank(map_columns)
    if map_rank != 49:
        raise AssertionError(f"Mixed-to-H3 map is not injective: rank={map_rank}")

    # Every image is a 3-cycle: partial_3 * T(state) = 0.
    for state, chain in state_map.items():
        if multiply_boundary(boundary_3, chain):
            raise AssertionError(f"Image of state {state} is not a 3-cycle")

    # Exact equivariance: T(g state) = g T(state).
    for state, chain in state_map.items():
        rotated_state = (rotate_vector(state[0]), rotate_vector(state[1]))
        if state_map[rotated_state] != apply_c3_to_chain(
            chain, cells_3, {cell: i for i, cell in enumerate(cells_3)}
        ):
            raise AssertionError("C3 intertwining identity failed on a mixed state")

    # The fixed-state image is itself fixed under the oriented chain action.
    cell_3_index = {cell: i for i, cell in enumerate(cells_3)}
    if apply_c3_to_chain(fixed_cycle, cells_3, cell_3_index) != fixed_cycle:
        raise AssertionError("The image of the fixed mixed state is not C3-invariant")

    report = {
        "status": "PASS",
        "arithmetic": "exact_Q",
        "domain": "49 mixed states (F_2^3 nonzero) x (F_2^3 nonzero)",
        "target": "ker(partial_3) in the 3-skeleton of the 6-cube",
        "coordinate_action": "(0 1 2)(3 4 5)",
        "domain_orbits": {"fixed": len(fixed_orbits), "free_orbits_of_size_3": len(free_state_orbits)},
        "target_4_cells": len(cells_4),
        "target_4_cell_orbits": len(cell_orbits),
        "fixed_state_image": "sum of the three oriented boundaries in the first lexicographic 4-cell orbit",
        "selected_free_4_cell_orbit_indices_zero_based": selected,
        "map_rank_over_Q": map_rank,
        "all_49_images_are_cycles": True,
        "C3_equivariance": "verified exactly state-by-state",
        "construction": "deterministic lexicographic greedy selection of 16 free 4-cell orbits plus one invariant orbit-sum",
        "canonicality_limit": "C3-equivariant and deterministic for the declared coordinate/cell order; not claimed invariant under larger relabeling groups",
        "fano_incidence_role": "not used to identify points with lines or to define the chain map; no polarity is silently assumed",
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
