#!/usr/bin/env python3
"""Exact S4-equivariant chain map from the oriented tetrahedral boundary S^2
into the standard Q6 cubical 2-skeleton, over Z.

The six Q6 coordinate axes are labelled by the 2-subsets of {0,1,2,3}.
The map is zero in degrees 0 and 1. In degree 2 it sends the oriented
face opposite vertex 3 to the boundary of the 3-cube whose free coordinates
are {03,13,23}, then extends by S4-equivariance.

The face stabilizer S3 acts on that cube boundary by its sign character.
The image of the tetrahedral fundamental cycle is a nonzero 2-cycle. Since
the target is the 2-skeleton (with no 3-cells), this gives a nonzero H2 class.
Only the Python standard library is used; all incidence calculations are
integral and exact.
"""
from itertools import combinations, permutations, product

N = 6
PAIRS = tuple(combinations(range(4), 2))
PAIR_INDEX = {p: i for i, p in enumerate(PAIRS)}


def sign(p):
    return -1 if sum(p[i] > p[j] for i in range(len(p))
                     for j in range(i + 1, len(p))) % 2 else 1


def add_chains(left, right, scale=1):
    out = dict(left)
    for key, value in right.items():
        out[key] = out.get(key, 0) + scale * value
        if out[key] == 0:
            del out[key]
    return out


def cells(n, k):
    out = []
    for free in combinations(range(n), k):
        fixed = [i for i in range(n) if i not in free]
        for bits in product((0, 1), repeat=n-k):
            base = [0] * n
            for i, bit in zip(fixed, bits):
                base[i] = bit
            out.append((free, tuple(base)))
    return tuple(sorted(out))


def cubical_boundary(n, k):
    lower = cells(n, k - 1)
    index = {cell: i for i, cell in enumerate(lower)}
    columns = []
    for free, base in cells(n, k):
        column = {}
        for position, coordinate in enumerate(free):
            reduced = tuple(i for i in free if i != coordinate)
            base0, base1 = list(base), list(base)
            base0[coordinate], base1[coordinate] = 0, 1
            coefficient = 1 if position % 2 == 0 else -1
            column[index[(reduced, tuple(base1))]] = coefficient
            column[index[(reduced, tuple(base0))]] = -coefficient
        columns.append(column)
    return tuple(columns)


def pair_permutation(g):
    return tuple(PAIR_INDEX[tuple(sorted((g[a], g[b])))] for a, b in PAIRS)


def act_cell(cell, coordinate_permutation):
    free, base = cell
    new_free = tuple(sorted(coordinate_permutation[i] for i in free))
    new_base = [0] * N
    for i, bit in enumerate(base):
        new_base[coordinate_permutation[i]] = bit
    return new_free, tuple(new_base)


def act_square_chain(chain, g, square_index):
    pp = pair_permutation(g)
    squares = cells(N, 2)
    result = {}
    for old_index, coefficient in chain.items():
        free = squares[old_index][0]
        mapped_order = [pp[i] for i in free]
        sorted_order = sorted(mapped_order)
        position_permutation = tuple(sorted_order.index(x) for x in mapped_order)
        orientation = sign(position_permutation)
        new_cell = act_cell(squares[old_index], pp)
        new_index = square_index[new_cell]
        result[new_index] = result.get(new_index, 0) + coefficient * orientation
        if result[new_index] == 0:
            del result[new_index]
    return result


def boundary_of_chain(chain, boundary_columns):
    result = {}
    for cell_index, coefficient in chain.items():
        for row, value in boundary_columns[cell_index].items():
            result[row] = result.get(row, 0) + coefficient * value
            if result[row] == 0:
                del result[row]
    return result


def build_map():
    square_cells = cells(N, 2)
    square_index = {cell: i for i, cell in enumerate(square_cells)}
    d2 = cubical_boundary(N, 2)
    cube_cells = cells(N, 3)
    cube_index = {cell: i for i, cell in enumerate(cube_cells)}
    d3 = cubical_boundary(N, 3)

    # Lexicographic PAIRS order: 01, 02, 03, 12, 13, 23.
    free = tuple(sorted(PAIR_INDEX[p] for p in ((0, 3), (1, 3), (2, 3))))
    reference_cube = (free, (0, 0, 0, 0, 0, 0))
    z = d3[cube_index[reference_cube]]
    assert len(z) == 6 and z
    assert not boundary_of_chain(z, d2)

    # e_m = (-1)^m [0,...,omit m,...,3] is the oriented boundary-face basis.
    # e_3 maps to z. For m < 3, (3 m) sends e_3 to -e_m.
    face_images = []
    for omitted in range(4):
        if omitted == 3:
            face_images.append(z)
        else:
            transposition = list(range(4))
            transposition[3], transposition[omitted] = (
                transposition[omitted], transposition[3]
            )
            moved = act_square_chain(z, tuple(transposition), square_index)
            face_images.append({i: -v for i, v in moved.items()})

    for image in face_images:
        assert not boundary_of_chain(image, d2)

    # S4 sends e_m to sign(g) e_{g(m)}. Verify equivariance for all 24 g.
    for g in permutations(range(4)):
        sg = sign(g)
        for omitted in range(4):
            lhs = {i: sg * v for i, v in face_images[g[omitted]].items()}
            rhs = act_square_chain(face_images[omitted], g, square_index)
            assert lhs == rhs, ("equivariance failure", g, omitted)

    # The fundamental cycle of the tetrahedral boundary is sum_m e_m.
    fundamental_image = {}
    for image in face_images:
        fundamental_image = add_chains(fundamental_image, image)
    assert fundamental_image
    assert not boundary_of_chain(fundamental_image, d2)

    return {
        "group": "S4",
        "group_order": 24,
        "coordinate_axes": [list(pair) for pair in PAIRS],
        "reference_free_coordinates": [list(PAIRS[i]) for i in free],
        "source_cells_by_degree": [4, 6, 4],
        "target_cells_by_degree": [64, 192, 240],
        "F0_zero": True,
        "F1_zero": True,
        "F2_face_support_sizes": [len(x) for x in face_images],
        "all_four_face_images_are_2_cycles": True,
        "equivariance_checked_for_all_24_group_elements": True,
        "chain_map_checked_over": "Z",
        "fundamental_cycle_image_support_size": len(fundamental_image),
        "fundamental_cycle_image_l1_norm": sum(abs(x) for x in fundamental_image.values()),
        "fundamental_cycle_image_nonzero": True,
        "induced_H2_map_nonzero": True,
        "extends_over_filled_3_simplex": False,
        "status": "EXACT_CERTIFICATE: nonzero S4-equivariant chain map from tetrahedral boundary S2 to Q6 2-skeleton",
    }


def main():
    result = build_map()
    print("T316 tetrahedral-boundary -> Q6 equivariant chain map: PASS")
    for key, value in result.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
