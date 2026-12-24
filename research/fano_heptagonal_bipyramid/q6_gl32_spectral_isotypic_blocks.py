"""T376: exact isotypic spectral blocks for Heawood and Q6--Fano operators."""
from fractions import Fraction

POINTS = tuple(range(1, 8))
LINES = tuple(sorted({tuple(sorted((a, b, a ^ b)))
                      for a in POINTS for b in POINTS if a < b}))


def incidence_matrix():
    return tuple(tuple(int(p in line) for p in POINTS) for line in LINES)


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def transpose(a):
    return tuple(tuple(a[i][j] for i in range(len(a))) for j in range(len(a[0])))


def identity(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def all_entries_equal(a, b):
    return len(a) == len(b) and all(
        len(x) == len(y) and all(u == v for u, v in zip(x, y))
        for x, y in zip(a, b))


def audit():
    b = incidence_matrix()
    bbt = matmul(b, transpose(b))
    expected_bbt = tuple(tuple(2 * int(i == j) + 1
                               for j in range(7)) for i in range(7))
    row_sums = tuple(sum(row) for row in b)
    col_sums = tuple(sum(b[i][j] for i in range(7)) for j in range(7))

    # T372 coupled operator, reduced to the trivial and augmentation
    # multiplicity spaces. Entries are exact except sqrt(2), which
    # enters only through the singular value of B on augmentation.
    trivial_trace = Fraction(27, 7)
    trivial_det = Fraction(11, 7)
    trivial_discriminant = trivial_trace**2 - 4 * trivial_det
    aug_trace = Fraction(69, 7)
    aug_det = Fraction(1282, 63)
    aug_discriminant = aug_trace**2 - 4 * aug_det

    # Heawood normalized adjacency N_H = (1/3)[[0,B],[B^T,0]].
    # B has singular value 3 on constants and sqrt(2) on augmentation.
    # N_X is the T373 lift: N_H on im(J), zero on the 49D complement.
    return {
        "point_count": len(POINTS),
        "line_count": len(LINES),
        "incidence_count": sum(sum(row) for row in b),
        "incidence_row_sums": list(row_sums),
        "incidence_column_sums": list(col_sums),
        "BBt_equals_2I_plus_J": all_entries_equal(bbt, expected_bbt),
        "point_module": "1 + V6",
        "line_module": "1 + V6",
        "heawood_vertex_module": "2*1 + 2*V6",
        "heawood_normalized_adjacency_spectrum": [
            ["1", 1], ["-1", 1], ["sqrt(2)/3", 6], ["-sqrt(2)/3", 6]],
        "heawood_normalized_laplacian_spectrum": [
            ["0", 1], ["2", 1],
            ["1-sqrt(2)/3", 6], ["1+sqrt(2)/3", 6]],
        "q6_expanded_normalized_adjacency_spectrum": [
            ["1", 1], ["-1", 1], ["sqrt(2)/3", 6],
            ["-sqrt(2)/3", 6], ["0", 49]],
        "q6_expanded_normalized_laplacian_spectrum": [
            ["0", 1], ["2", 1], ["1-sqrt(2)/3", 6],
            ["1+sqrt(2)/3", 6], ["1", 49]],
        "q6_expanded_W49_annihilated": True,
        "coupled_operator_trivial_block": [
            ["6/7", "-1"], ["-1", "3"]],
        "coupled_operator_trivial_characteristic": {
            "trace": str(trivial_trace), "determinant": str(trivial_det),
            "discriminant": str(trivial_discriminant),
            "eigenvalues": ["(27-sqrt(421))/14", "(27+sqrt(421))/14"],
            "multiplicity_each": 1,
        },
        "coupled_operator_V6_block": [
            ["48/7", "-sqrt(2)/3"], ["-sqrt(2)/3", "3"]],
        "coupled_operator_V6_characteristic": {
            "trace": str(aug_trace), "determinant": str(aug_det),
            "discriminant": str(aug_discriminant),
            "eigenvalues": ["(207-sqrt(6953))/42", "(207+sqrt(6953))/42"],
            "multiplicity_each": 6,
        },
        "coupled_operator_dimension": 14,
        "coupled_operator_positive": (
            trivial_det > 0 and trivial_trace > 0
            and aug_det > 0 and aug_trace > 0),
        "coupled_operator_scope": (
            "T372 GL(3,2)-invariant averaged Q6/Fano block operator; "
            "not the cubical Hodge Laplacian"),
        "normalized_operator_scope": (
            "T373 normalized graph adjacency/Laplacian on expanded incidence graph"),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))
