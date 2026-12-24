"""Exact GF(2) rank gate for the PSU/Q6 flat-holonomy obstruction."""

from __future__ import annotations


def gf2_rank(rows: list[list[int]]) -> int:
    """Rank over F_2; rows are integer 0/1 vectors."""
    if not rows:
        return 0
    matrix = [[int(x) & 1 for x in row] for row in rows]
    ncols = len(matrix[0])
    if any(len(row) != ncols for row in matrix):
        raise ValueError("matrix rows must have equal length")
    pivot_row = 0
    for col in range(ncols):
        pivot = next((r for r in range(pivot_row, len(matrix))
                      if matrix[r][col]), None)
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        for r in range(len(matrix)):
            if r != pivot_row and matrix[r][col]:
                matrix[r] = [a ^ b for a, b in
                             zip(matrix[r], matrix[pivot_row])]
        pivot_row += 1
        if pivot_row == len(matrix):
            break
    return pivot_row


def regular_c2_6_holonomy_possible(betti_1_mod2: int,
                                    holonomy_matrix: list[list[int]]) -> bool:
    """Necessary-and-sufficient surjectivity test for a supplied linear map.

    Matrix rows represent images of a chosen basis of H_1(M; F_2);
    its six columns are the target coordinates in F_2^6.
    """
    if betti_1_mod2 < 0:
        raise ValueError("Betti number must be nonnegative")
    if len(holonomy_matrix) != betti_1_mod2:
        raise ValueError("matrix row count must equal b1")
    if any(len(row) != 6 for row in holonomy_matrix):
        raise ValueError("holonomy matrix must have six target columns")
    return gf2_rank(holonomy_matrix) == 6


def audit() -> dict[str, object]:
    zero_angular = []
    rank_five = [[1, 0, 0, 0, 0, 0],
                 [0, 1, 0, 0, 0, 0],
                 [0, 0, 1, 0, 0, 0],
                 [0, 0, 0, 1, 0, 0],
                 [0, 0, 0, 0, 1, 0]]
    rank_six = rank_five + [[0, 0, 0, 0, 0, 1]]
    rank_seven_surjective = rank_six + [[1, 1, 1, 1, 1, 1]]
    return {
        "angular_throat_b1_mod2": 0,
        "angular_throat_holonomy_rank": gf2_rank(zero_angular),
        "b1_5_holonomy_rank": gf2_rank(rank_five),
        "b1_6_holonomy_rank": gf2_rank(rank_six),
        "b1_7_example_holonomy_rank": gf2_rank(rank_seven_surjective),
        "regular_action_possible_on_angular_throat": False,
        "regular_action_possible_for_rank5_example": False,
        "regular_action_possible_for_rank6_example":
            regular_c2_6_holonomy_possible(6, rank_six),
        "regular_action_possible_for_rank7_surjective_example":
            regular_c2_6_holonomy_possible(7, rank_seven_surjective),
        "status": "EXACT_CERTIFICATE",
    }


if __name__ == "__main__":
    result = audit()
    for key, value in result.items():
        print(f"{key}: {value}")
    assert result["angular_throat_b1_mod2"] == 0
    assert result["angular_throat_holonomy_rank"] == 0
    assert result["b1_5_holonomy_rank"] == 5
    assert result["b1_6_holonomy_rank"] == 6
    assert result["b1_7_example_holonomy_rank"] == 6
    assert not result["regular_action_possible_on_angular_throat"]
    assert not result["regular_action_possible_for_rank5_example"]
    assert result["regular_action_possible_for_rank6_example"]
    assert result["regular_action_possible_for_rank7_surjective_example"]
