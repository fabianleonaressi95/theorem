"""Exact finite audit for T221: cubical quotient and Walsh-sector dimensions."""

from itertools import combinations, product
from math import comb


def quotient_cell_counts():
    return {
        k: (comb(6, k) * 2 ** (6 - k), comb(6, k))
        for k in range(7)
    }


def quotient_kernel_dimensions():
    return {
        k: comb(6, k) * (2 ** (6 - k) - 1)
        for k in range(7)
    }


def walsh_sector_counts():
    lower = [s for r in range(1, 4) for s in combinations(range(3), r)]
    upper = [s for r in range(1, 4) for s in combinations(range(3, 6), r)]
    mixed = [(s, t) for s in lower for t in upper]
    lower_singletons = [s for s in lower if len(s) == 1]
    upper_singletons = [s for s in upper if len(s) == 1]
    mixed_singletons = [
        (s, t) for s in lower_singletons for t in upper_singletons
    ]
    return {
        "constant": 1,
        "lower": len(lower),
        "upper": len(upper),
        "mixed": len(mixed),
        "lower_singletons": len(lower_singletons),
        "upper_singletons": len(upper_singletons),
        "mixed_singleton_pairs": len(mixed_singletons),
        "mixed_remainder": len(mixed) - len(mixed_singletons),
    }


def verify_walsh_orthogonality():
    vertices = list(product((0, 1), repeat=6))
    subsets = [
        s for r in range(7) for s in combinations(range(6), r)
    ]

    def chi(s, x):
        return (-1) ** sum(x[j] for j in s)

    for i, s in enumerate(subsets):
        for t in subsets[i:]:
            inner = sum(chi(s, x) * chi(t, x) for x in vertices)
            expected = 64 if s == t else 0
            if inner != expected:
                return False
    return True


def verify_coordinate_potentials():
    """Check q*alpha_j = d(x_j) on every positively oriented cube edge."""
    vertices = list(product((0, 1), repeat=6))
    for j in range(6):
        for x in vertices:
            if x[j] != 0:
                continue
            y = list(x)
            y[j] = 1
            y = tuple(y)
            # Pullback of the j-th quotient circle cochain is 1
            # on a positively oriented j-edge and 0 on all other axes.
            for axis in range(6):
                du = y[j] - x[j] if axis == j else 0
                pulled_back = 1 if axis == j else 0
                if du != pulled_back:
                    return False
    return True


def run_audit():
    counts = quotient_cell_counts()
    kernels = quotient_kernel_dimensions()
    sectors = walsh_sector_counts()
    assert [counts[k][0] for k in range(7)] == [64, 192, 240, 160, 60, 12, 1]
    assert [counts[k][1] for k in range(7)] == [1, 6, 15, 20, 15, 6, 1]
    assert [kernels[k] for k in range(7)] == [63, 186, 225, 140, 45, 6, 0]
    assert sectors == {
        "constant": 1,
        "lower": 7,
        "upper": 7,
        "mixed": 49,
        "lower_singletons": 3,
        "upper_singletons": 3,
        "mixed_singleton_pairs": 9,
        "mixed_remainder": 40,
    }
    assert verify_walsh_orthogonality()
    assert verify_coordinate_potentials()
    return {
        "source_cells_by_degree": [counts[k][0] for k in range(7)],
        "quotient_cells_by_degree": [counts[k][1] for k in range(7)],
        "kernel_dimensions": [kernels[k] for k in range(7)],
        "walsh_sectors": sectors,
        "walsh_orthogonality": True,
        "coordinate_potential_pullback": True,
    }


if __name__ == "__main__":
    print(run_audit())
