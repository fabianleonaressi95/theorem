"""T375: exact rational character decomposition of the 63-vertex Q6--Fano expansion."""
from collections import Counter
from fractions import Fraction
from itertools import product

POINTS = tuple(range(1, 8))
LINES = frozenset(tuple(sorted((a, b, a ^ b)))
                  for a in POINTS for b in POINTS if a < b)
IDENTITY = (1, 2, 4)


def apply_linear(columns, v):
    out = 0
    for i, col in enumerate(columns):
        if (v >> i) & 1:
            out ^= col
    return out


def rank_binary(columns):
    pivots = {}
    for value in columns:
        x = value
        while x:
            pivot = x.bit_length() - 1
            if pivot in pivots:
                x ^= pivots[pivot]
            else:
                pivots[pivot] = x
                break
    return len(pivots)


def gl32():
    return tuple(cols for cols in product(POINTS, repeat=3)
                 if rank_binary(cols) == 3)


def compose(g, h):
    """Columns of g after h."""
    return tuple(apply_linear(g, col) for col in h)


def element_order(g):
    power = IDENTITY
    for n in range(1, 9):
        power = compose(g, power)
        if power == IDENTITY:
            return n
    raise AssertionError("Unexpected element order in GL(3,2)")


def fixed_space_dimension(g):
    return sum(apply_linear(g, v) == v for v in range(8)).bit_length() - 1


def character_decomposition():
    group = gl32()
    order_counts = Counter(element_order(g) for g in group)
    fixed_dimensions = {
        n: sorted({fixed_space_dimension(g) for g in group
                   if element_order(g) == n})
        for n in (1, 2, 3, 4, 7)
    }

    # For W=(im J)^perp, each fixed Fano point contributes the
    # augmentation character of the eight-point fiber:
    # chi_aug(g)=|Fix_{F2^3}(g)|-1 = 2^k-1.
    # Number of fixed nonzero Fano points is 2^k-1 as well.
    w_character = {}
    for n in (1, 2, 3, 4, 7):
        sample = next(g for g in group if element_order(g) == n)
        k = fixed_space_dimension(sample)
        fixed_nonzero_points = (2 ** k) - 1
        fiber_augmentation_trace = (2 ** k) - 1
        w_character[n] = fixed_nonzero_points * fiber_augmentation_trace

    # Character table rows of PSL(2,7) in class order
    # 1A, 2A, 3A, 4A, 7A, 7B. The two degree-3 characters are
    # conjugate and have non-rational values on the 7-classes;
    # their inner products with chi_W vanish because chi_W(7A)=chi_W(7B)=0.
    # The rational irreducible rows are listed explicitly.
    class_sizes = (1, 21, 56, 42, 24, 24)
    w_values = (w_character[1], w_character[2], w_character[3],
                w_character[4], w_character[7], w_character[7])
    irreducibles = {
        "1": (1, 1, 1, 1, 1, 1),
        "6": (6, 2, 0, 0, -1, -1),
        "7": (7, -1, 1, -1, 0, 0),
        "8": (8, 0, -1, 0, 1, 1),
    }
    multiplicities = {
        name: sum(Fraction(size * w * chi, 168)
                  for size, w, chi in zip(class_sizes, w_values, row))
        for name, row in irreducibles.items()
    }

    # The 14-dimensional Heawood vertex permutation module is the
    # disjoint union of the point and line permutation modules.
    # Each is the 7-point action with character [7,3,1,1,0,0]=1+6.
    heawood_multiplicities = {"1": 2, "6": 2}
    full_multiplicities = {
        name: heawood_multiplicities.get(name, 0) + multiplicities[name]
        for name in irreducibles
    }

    return {
        "group_order": len(group),
        "element_order_counts": {str(k): order_counts[k] for k in (1, 2, 3, 4, 7)},
        "fixed_space_dimensions_by_order": {str(k): v for k, v in fixed_dimensions.items()},
        "fiber_complement_character_by_order": {str(k): w_character[k] for k in (1, 2, 3, 4, 7)},
        "class_sizes": list(class_sizes),
        "fiber_complement_character_by_class": list(w_values),
        "fiber_complement_irreducible_multiplicities": {
            name: int(value) for name, value in multiplicities.items()
        },
        "heawood_vertex_module_multiplicities": heawood_multiplicities,
        "full_63_vertex_module_multiplicities": full_multiplicities,
        "fiber_complement_dimension": sum(
            degree * int(multiplicities[str(degree)])
            for degree in (1, 6, 7, 8)
        ),
        "heawood_dimension": 2 * 1 + 2 * 6,
        "full_dimension": sum(
            degree * int(full_multiplicities[str(degree)])
            for degree in (1, 6, 7, 8)
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(character_decomposition(), indent=2))
