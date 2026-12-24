"""T358 exact Schur complement after eliminating Q6 vertices off y=0."""
from fractions import Fraction
from itertools import product
from math import comb

VERTICES = tuple(product((0, 1), repeat=3))
ALL_VERTICES = tuple(product((0, 1), repeat=6))
INDEX = {v: i for i, v in enumerate(ALL_VERTICES)}
RETAINED = tuple(INDEX[x + (0, 0, 0)] for x in VERTICES)
ELIMINATED = tuple(i for i, v in enumerate(ALL_VERTICES)
                   if v[3:] != (0, 0, 0))

def q6_laplacian():
    n = 64
    matrix = [[0] * n for _ in range(n)]
    for i, vertex in enumerate(ALL_VERTICES):
        matrix[i][i] = 6
        for coordinate in range(6):
            neighbour = list(vertex)
            neighbour[coordinate] ^= 1
            matrix[i][INDEX[tuple(neighbour)]] = -1
    return matrix

def solve_fraction_system(matrix, rhs):
    """Exact Gauss-Jordan solve; matrix is nonsingular."""
    n = len(matrix)
    width = len(rhs[0])
    aug = [[Fraction(x) for x in matrix[i]]
           + [Fraction(x) for x in rhs[i]] for i in range(n)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if aug[r][col]), None)
        if pivot is None:
            raise ValueError("eliminated principal block is singular")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        p = aug[col][col]
        aug[col] = [x / p for x in aug[col]]
        for row in range(n):
            if row != col and aug[row][col]:
                factor = aug[row][col]
                aug[row] = [a - factor*b
                            for a, b in zip(aug[row], aug[col])]
    return [row[n:n+width] for row in aug]

def schur_complement():
    lap = q6_laplacian()
    r, e = RETAINED, ELIMINATED
    a = [[Fraction(lap[i][j]) for j in r] for i in r]
    b = [[Fraction(lap[i][j]) for j in e] for i in r]
    c = [[Fraction(lap[i][j]) for j in e] for i in e]
    bt = [[Fraction(lap[i][j]) for j in r] for i in e]
    c_inv_bt = solve_fraction_system(c, bt)
    return [[a[i][j] - sum(b[i][k]*c_inv_bt[k][j]
                           for k in range(len(e)))
             for j in range(len(r))] for i in range(len(r))]

def hamming(x, y):
    return sum(a != b for a, b in zip(x, y))

def walsh_eigenvalues(matrix):
    """Eigenvalues on characters, grouped by character weight."""
    values = {}
    for k in range(4):
        character = tuple(1 if i < k else 0 for i in range(3))
        eigenvalue = sum(
            matrix[0][j] * (1 - (-1)**sum(a*b for a, b in
                                          zip(character, VERTICES[j])))
            for j in range(8)
        )
        values[k] = eigenvalue
    return values

def audit_schur_complement():
    s = schur_complement()
    by_distance = {}
    for i, x in enumerate(VERTICES):
        for j, y in enumerate(VERTICES):
            by_distance.setdefault(hamming(x, y), set()).add(s[i][j])
    eigenvalues = walsh_eigenvalues(s)
    expected_weights = {
        0: Fraction(46504, 9065),
        1: Fraction(-37096, 27195),
        2: Fraction(-7304, 27195),
        3: Fraction(-2104, 9065),
    }
    expected_eigenvalues = {
        0: Fraction(0),
        1: Fraction(64, 15),
        2: Fraction(320, 49),
        3: Fraction(320, 37),
    }
    distance_uniform = all(len(by_distance[d]) == 1 for d in range(4))
    weights_match = all(by_distance[d] == {v}
                        for d, v in expected_weights.items())
    symmetric = all(s[i][j] == s[j][i] for i in range(8) for j in range(8))
    zero_rows = all(sum(row) == 0 for row in s)
    laplacian_signs = all(s[i][j] < 0 for i in range(8)
                          for j in range(8) if i != j)
    full_support = all(any(s[i][j] != 0 and hamming(VERTICES[i], VERTICES[j]) == d
                           for i in range(8) for j in range(8))
                       for d in (1, 2, 3))
    eigenvalues_match = eigenvalues == expected_eigenvalues
    positive_nonconstant = all(eigenvalues[k] > 0 for k in (1, 2, 3))
    return {
        "retained_vertices": len(RETAINED),
        "eliminated_vertices": len(ELIMINATED),
        "schur_matrix": [[str(x) for x in row] for row in s],
        "entries_by_hamming_distance": {
            d: sorted(str(x) for x in vals) for d, vals in by_distance.items()
        },
        "walsh_eigenvalues_by_character_weight": {
            k: str(v) for k, v in eigenvalues.items()
        },
        "multiplicities": {k: comb(3, k) for k in range(4)},
        "symmetric": symmetric,
        "zero_row_sums": zero_rows,
        "strictly_negative_off_diagonal": laplacian_signs,
        "nonzero_couplings_at_distances_1_2_3": full_support,
        "distance_regular_entries": distance_uniform and weights_match,
        "exact_walsh_spectrum": eigenvalues_match,
        "positive_on_nonconstant_modes": positive_nonconstant,
        "is_scalar_multiple_of_Q3_laplacian": False,
        "all_exact_checks_pass": (
            symmetric and zero_rows and laplacian_signs and full_support
            and distance_uniform and weights_match and eigenvalues_match
            and positive_nonconstant
        ),
    }

if __name__ == "__main__":
    from pprint import pprint
    pprint(audit_schur_complement())
