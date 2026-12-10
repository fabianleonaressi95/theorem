#!/usr/bin/env python3
"""Exact cellular-rank certificate for the standard cubical 3-torus C4^3.

Uses integer/rational row reduction on the cellular boundary matrices.
The resulting 2-skeleton has b2=66, whereas the Q6 candidate 2-skeleton
has b2=111. This is a countermodel to deriving b2=111 from the 64-vertex
and 192-edge graph data alone.
"""
from fractions import Fraction
from itertools import combinations, product


def cells(dimension: int):
    """Cells encoded by (active_axes, coordinate_indices)."""
    for active in combinations(range(3), dimension):
        active = set(active)
        for indices in product(range(4), repeat=3):
            yield (tuple(sorted(active)), indices)


def boundary_of_cell(cell):
    active_tuple, indices = cell
    active = set(active_tuple)
    result = {}
    for axis in active_tuple:
        position = sum(1 for a in active_tuple if a < axis)
        sign = -1 if position % 2 else 1
        lower_active = tuple(a for a in active_tuple if a != axis)
        i = indices[axis]
        # d(e_i) = v_(i+1) - v_i
        for vertex_index, coefficient in (((i + 1) % 4, sign), (i, -sign)):
            target_indices = list(indices)
            target_indices[axis] = vertex_index
            target = (lower_active, tuple(target_indices))
            result[target] = result.get(target, 0) + coefficient
    return {cell: coeff for cell, coeff in result.items() if coeff}


def rank_over_q(matrix):
    """Exact Gaussian elimination over Q; matrix is a list of row lists."""
    if not matrix:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    nrows, ncols = len(a), len(a[0])
    rank = 0
    for col in range(ncols):
        pivot = next((r for r in range(rank, nrows) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        pivot_value = a[rank][col]
        a[rank] = [x / pivot_value for x in a[rank]]
        for r in range(nrows):
            if r != rank and a[r][col]:
                factor = a[r][col]
                a[r] = [x - factor * y for x, y in zip(a[r], a[rank])]
        rank += 1
        if rank == nrows:
            break
    return rank


def boundary_matrix(k: int):
    domain = list(cells(k))
    codomain = list(cells(k - 1))
    row_index = {cell: i for i, cell in enumerate(codomain)}
    matrix = [[0] * len(domain) for _ in codomain]
    for j, cell in enumerate(domain):
        for face, coefficient in boundary_of_cell(cell).items():
            matrix[row_index[face]][j] = coefficient
    return matrix


def compose_is_zero(left, right):
    """Check left @ right = 0 for rectangular integer matrices."""
    if not left or not right:
        return True
    inner = len(right)
    assert len(left[0]) == inner
    for row in left:
        for j in range(len(right[0])):
            if sum(row[k] * right[k][j] for k in range(inner)) != 0:
                return False
    return True



def add_chains(*chains):
    """Add sparse cellular chains, dropping zero coefficients."""
    result = {}
    for chain in chains:
        for cell, coefficient in chain.items():
            result[cell] = result.get(cell, 0) + coefficient
    return {cell: coefficient for cell, coefficient in result.items() if coefficient}


def boundary_chain(chain):
    """Apply the cellular boundary to a sparse chain."""
    result = {}
    for cell, coefficient in chain.items():
        for face, face_coefficient in boundary_of_cell(cell).items():
            result[face] = result.get(face, 0) + coefficient * face_coefficient
    return {cell: coefficient for cell, coefficient in result.items() if coefficient}


def coordinate_loop(axis: int, fixed: tuple[int, int, int]):
    """Positive coordinate C4 loop, with the other two coordinates fixed."""
    assert 0 <= axis < 3 and len(fixed) == 3
    return {
        ((axis,), tuple((edge if coordinate == axis else fixed[coordinate])
                        for coordinate in range(3))): 1
        for edge in range(4)
    }


def cylinder_strip(axis: int, transverse: int, fixed: tuple[int, int, int],
                   transverse_start: int):
    """A product-square strip whose boundary is L_start - L_(start+1)."""
    assert axis != transverse
    squares = {}
    for edge in range(4):
        indices = [fixed[0], fixed[1], fixed[2]]
        indices[axis] = edge
        indices[transverse] = transverse_start
        square = (tuple(sorted((axis, transverse))), tuple(indices))
        # Correct the orientation when the varying axis is second in the
        # canonical sorted pair used by boundary_of_cell.
        squares[square] = 1 if axis < transverse else -1
    return squares


def verify_all_48_attaching_loops():
    """Verify every added face boundary and an explicit cylinder to its base loop."""
    verified = 0
    for axis in range(3):
        transverse_axes = [k for k in range(3) if k != axis]
        base_loop = coordinate_loop(axis, (0, 0, 0))
        assert not boundary_chain(base_loop)

        for first in range(4):
            for second in range(4):
                target_list = [0, 0, 0]
                target_list[transverse_axes[0]] = first
                target_list[transverse_axes[1]] = second
                target = tuple(target_list)
                loop = coordinate_loop(axis, target)
                assert not boundary_chain(loop)

                # Move one transverse coordinate at a time. A positively
                # oriented square strip has boundary L_q - L_(q+1), so
                # negate it to obtain L_(q+1) - L_q.
                homology_cylinder = {}
                current = [0, 0, 0]
                for transverse, destination in (
                    (transverse_axes[0], first),
                    (transverse_axes[1], second),
                ):
                    for q in range(destination):
                        strip = cylinder_strip(axis, transverse, tuple(current), q)
                        homology_cylinder = add_chains(
                            homology_cylinder,
                            {cell: -coefficient for cell, coefficient in strip.items()},
                        )
                        current[transverse] = q + 1

                difference = add_chains(loop, {c: -v for c, v in base_loop.items()})
                assert boundary_chain(homology_cylinder) == difference
                verified += 1
    assert verified == 48
    return verified



def main():
    d1, d2, d3 = (boundary_matrix(k) for k in (1, 2, 3))
    assert compose_is_zero(d1, d2)
    assert compose_is_zero(d2, d3)
    ranks = {1: rank_over_q(d1), 2: rank_over_q(d2), 3: rank_over_q(d3)}
    chain_ranks = {k: len(list(cells(k))) for k in range(4)}
    assert chain_ranks == {0: 64, 1: 192, 2: 192, 3: 64}
    assert ranks == {1: 63, 2: 126, 3: 63}

    b0 = chain_ranks[0] - ranks[1]
    b1 = chain_ranks[1] - ranks[1] - ranks[2]
    b2_skeleton = chain_ranks[2] - ranks[2]
    b2_full = b2_skeleton - ranks[3]
    b3 = chain_ranks[3] - ranks[3]

    assert (b0, b1, b2_skeleton, b2_full, b3) == (1, 3, 66, 3, 1)

    # Construct and verify all 48 coordinate loops and explicit product-square
    # cylinders proving that each family represents one H1(T^3) generator.
    verified_loops = verify_all_48_attaching_loops()

    # The 48 within-pair Q6 faces attach along 16 parallel copies of
    # each of the three coordinate generators of H1(T^3).
    attaching = []
    for axis in range(3):
        for _ in range(16):
            row = [0, 0, 0]
            row[axis] = 1
            attaching.append(row)
    attaching_rank = rank_over_q(attaching)
    attaching_kernel_rank = 48 - attaching_rank
    q6_b1 = b1 - attaching_rank
    q6_b2 = b2_skeleton + attaching_kernel_rank
    assert (attaching_rank, attaching_kernel_rank, q6_b1, q6_b2) == (3, 45, 0, 111)

    print("EXACT_CERTIFICATE")
    print("chain_ranks =", chain_ranks)
    print("boundary_ranks =", ranks)
    print("2-skeleton Betti (b0,b1,b2) =", (b0, b1, b2_skeleton))
    print("full T3 Betti (b0,b1,b2,b3) =", (b0, b1, b2_full, b3))
    print("explicit attaching loops checked =", verified_loops)
    print("48-face attaching-map rank =", attaching_rank)
    print("kernel rank =", attaching_kernel_rank)
    print("Q6 2-skeleton Betti (b0,b1,b2) =", (b0, q6_b1, q6_b2))


if __name__ == "__main__":
    main()
