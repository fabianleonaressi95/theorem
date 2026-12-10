#!/usr/bin/env python3
"""Explicit rational lifts of a basis of H1(lk_Gamma(32)) to H2(Gamma).

The republic is the square-centre fan subdivision of the cubical 2-skeleton.
A link cycle first prescribes coefficients on the 15 square faces through
the terminal vertex. We solve exactly for a 2-cycle on all 240 cube squares
with those prescribed coefficients. Replacing each square by its four
oriented fan triangles gives the required simplicial 2-cycle in Gamma.
"""
from itertools import combinations
import json
from pathlib import Path
import sys

from sympy import Matrix, Rational

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from q6_face_centre_hereditary_republic import (
    CORE_EDGES, SQUARES, build_republic
)


def square_boundary(cycle):
    """Integer coefficients on increasing-oriented cube edges."""
    out = {}
    for a, b in zip(cycle, cycle[1:] + cycle[:1]):
        edge = tuple(sorted((a, b)))
        out[edge] = out.get(edge, 0) + (1 if a < b else -1)
    return {e: c for e, c in out.items() if c}


def terminal_link_cycle_basis(terminal):
    """Ten fundamental cycles of K6, transferred to incident square faces."""
    directions = range(6)
    incident = {}
    for sid, cycle in enumerate(SQUARES):
        if terminal in cycle:
            free = [i for i in directions
                    if any((cycle[q] ^ terminal) == (1 << i) for q in range(4))]
            assert len(free) == 2
            incident[tuple(sorted(free))] = sid
    assert len(incident) == 15

    basis = []
    # Fundamental cycles for the star spanning tree at direction 0.
    for i, j in combinations(range(1, 6), 2):
        graph_cycle = {(0, i): 1, (i, j): 1, (0, j): -1}
        coeffs = {}
        for (a, b), coefficient in graph_cycle.items():
            # The square orientation contributes (-1)^terminal_b on the
            # edge in direction a. This sign converts the graph cycle into
            # the cubical boundary-cancellation convention at terminal.
            coeffs[incident[(a, b)]] = coefficient * (-1 if (terminal >> b) & 1 else 1)
        basis.append({"pair": [i, j], "square_coefficients": coeffs})
    return incident, basis


def build_boundary_matrix():
    edge_index = {e: q for q, e in enumerate(CORE_EDGES)}
    rows = len(CORE_EDGES)
    cols = len(SQUARES)
    D = [[0] * cols for _ in range(rows)]
    for sid, cycle in enumerate(SQUARES):
        for edge, coefficient in square_boundary(cycle).items():
            D[edge_index[edge]][sid] = coefficient
    return Matrix(D)


def main():
    terminal = 32
    order, global_rank, republic_edges, triangles, centre_data = build_republic()
    assert order[-1] == terminal
    D = build_boundary_matrix()
    assert D.shape == (192, 240)

    incident, basis = terminal_link_cycle_basis(terminal)
    incident_ids = sorted(incident.values())
    nonincident_ids = [sid for sid in range(240) if sid not in incident_ids]
    D_inc = D[:, incident_ids]
    D_non = D[:, nonincident_ids]

    # The prescribed terminal coefficients must already cancel all cube
    # edges incident to the terminal vertex. The remaining boundary is
    # filled by squares avoiding the terminal vertex.
    lifted = []
    centre_by_square = {data["square_id"]: centre
                        for centre, data in centre_data.items()}
    for item in basis:
        prescribed = item["square_coefficients"]
        c = Matrix([prescribed.get(sid, 0) for sid in incident_ids])
        rhs = -D_inc * c
        assert all(rhs[q] == 0 for q, edge in enumerate(CORE_EDGES)
                   if terminal in edge), "link cycle did not cancel at terminal"

        solution, parameters = D_non.gauss_jordan_solve(rhs)
        if parameters.rows:
            solution = solution.subs({p: 0 for p in parameters})
        assert D_non * solution == rhs

        square_coefficients = {sid: c[q] for q, sid in enumerate(incident_ids) if c[q]}
        square_coefficients.update({
            sid: solution[q] for q, sid in enumerate(nonincident_ids)
            if solution[q] != 0
        })
        x = Matrix([square_coefficients.get(sid, 0) for sid in range(240)])
        assert D * x == Matrix.zeros(192, 1)

        # Each cubical square is replaced by its four-triangle fan. The
        # oriented fan boundary is exactly the oriented square boundary.
        fan_coefficients = {
            str(centre_by_square[sid]): str(value)
            for sid, value in square_coefficients.items()
            if value != 0
        }
        projection = [str(prescribed.get(sid, 0)) for sid in incident_ids]
        lifted.append({
            "K6_fundamental_cycle": item["pair"],
            "nonzero_square_count": len(square_coefficients),
            "terminal_incident_square_coefficients": projection,
            "fan_chain_by_centre_vertex": fan_coefficients,
            "boundary_zero_over_Q": True,
        })

    assert len(lifted) == 10
    assert all(row["boundary_zero_over_Q"] for row in lifted)
    cert = {
        "status": "PASS_EXPLICIT_RATIONAL_TERMINAL_CYCLE_LIFTS",
        "terminal_vertex": terminal,
        "terminal_link": "sd(K6)",
        "link_cycle_basis_dimension": 10,
        "cubical_boundary_matrix_shape": [192, 240],
        "incident_square_count": 15,
        "nonincident_square_count": 225,
        "lifts": lifted,
        "interpretation": (
            "Ten explicit rational 2-cycles of Gamma project to a basis "
            "of H1(lk_Gamma(32)); the fan subdivision sends each cubical "
            "square coefficient to its four triangles."
        ),
        "scope": (
            "This is a chain-level lift certificate for the terminal "
            "relative homology map. It does not construct the common "
            "codimension-zero railway triangulation or prove Conditions "
            "(1)-(6) of the railway/métro."
        ),
    }
    Path("q6_terminal_link_explicit_cycle_lifts.json").write_text(
        json.dumps(cert, indent=2) + "\n", encoding="utf-8"
    )
    print("Q6 TERMINAL LINK EXPLICIT CYCLE LIFTS: PASS")
    print("10 fundamental cycles of K6 lifted to rational 2-cycles of Gamma")
    print("cubical boundary matrix: 192 x 240; every lifted boundary is zero")
    print("each cubical square lifted through its four-triangle fan")
    print("OPEN: common relative triangulation and global railway star identities")


if __name__ == "__main__":
    main()
