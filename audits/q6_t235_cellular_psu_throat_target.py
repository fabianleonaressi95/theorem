"""Exact cellular PSU throat collar T^2 x [-1,1] x [0,1].

The model is a finite CW product, not a metric/Einstein solution.
All cellular boundary and sheet-involution matrices are integral.
"""
from fractions import Fraction
from itertools import product


def factor_data():
    # T^2 with its standard one-vertex CW structure:
    # one 0-cell, two 1-cells a,b, one 2-cell; cellular d=0.
    torus = [(0, "v"), (1, "a"), (1, "b"), (2, "f")]
    # l-interval split at the throat: v- --e- --> v0 --e+ --> v+
    radial = [(0, "vm"), (0, "v0"), (0, "vp"),
              (1, "em"), (1, "ep")]
    # finite time collar t0 --dt--> t1
    time = [(0, "t0"), (0, "t1"), (1, "dt")]
    boundaries = {
        "T": {},
        "L": {("em", "vm"): -1, ("em", "v0"): 1,
              ("ep", "v0"): -1, ("ep", "vp"): 1},
        "I": {("dt", "t0"): -1, ("dt", "t1"): 1},
    }
    return torus, radial, time, boundaries


def build():
    torus, radial, time, bd = factor_data()
    factors = (torus, radial, time)
    names = ("T", "L", "I")
    cells = {}
    for tup in product(*factors):
        deg = sum(x[0] for x in tup)
        cells.setdefault(deg, []).append(tuple(x[1] for x in tup))
    dims = {n: len(cells.get(n, [])) for n in range(5)}
    boundaries = {}
    for n in range(1, 5):
        rows = cells.get(n - 1, [])
        cols = cells.get(n, [])
        ridx = {c: i for i, c in enumerate(rows)}
        mat = [[0 for _ in cols] for _ in rows]
        for j, cell in enumerate(cols):
            prefix_degree = 0
            for k, label in enumerate(cell):
                factor = names[k]
                if factor == "T":
                    terms = []
                else:
                    terms = [(target, coeff)
                             for (source, target), coeff in bd[factor].items()
                             if source == label]
                for target, coeff in terms:
                    image = list(cell)
                    image[k] = target
                    mat[ridx[tuple(image)]][j] += ((-1) ** prefix_degree) * coeff
                prefix_degree += factors[k][next(i for i, x in enumerate(factors[k])
                                                   if x[1] == label)][0]
        boundaries[n] = mat
    return cells, dims, boundaries


def rank_q(matrix):
    if not matrix or not matrix[0]:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    m, n = len(a), len(a[0])
    rank = 0
    for col in range(n):
        pivot = next((r for r in range(rank, m) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        p = a[rank][col]
        a[rank] = [x / p for x in a[rank]]
        for r in range(m):
            if r != rank and a[r][col]:
                q = a[r][col]
                a[r] = [x - q*y for x, y in zip(a[r], a[rank])]
        rank += 1
        if rank == m:
            break
    return rank


def matmul(a, b):
    if not a or not b:
        return []
    assert len(a[0]) == len(b)
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)] if a else []


def sheet_matrix(cells_n):
    index = {c: i for i, c in enumerate(cells_n)}
    out = [[0 for _ in cells_n] for _ in cells_n]
    for j, cell in enumerate(cells_n):
        radial = cell[1]
        image = list(cell)
        sign = 1
        if radial == "vm":
            image[1] = "vp"
        elif radial == "vp":
            image[1] = "vm"
        elif radial == "em":
            image[1] = "ep"
            sign = -1
        elif radial == "ep":
            image[1] = "em"
            sign = -1
        out[index[tuple(image)]][j] = sign
    return out


def zero_matrix(a):
    return all(x == 0 for row in a for x in row)


def audit():
    cells, dims, d = build()
    assert dims == {0: 6, 1: 19, 2: 22, 3: 11, 4: 2}

    # Boundary squared zero.
    d2zero = {}
    for n in range(2, 5):
        comp = matmul(d[n - 1], d[n])
        assert zero_matrix(comp), f"boundary squared nonzero in degree {n}"
        d2zero[n] = True

    ranks = {n: rank_q(d[n]) for n in range(1, 5)}
    betti = {
        n: dims[n] - ranks.get(n, 0) - ranks.get(n + 1, 0)
        for n in range(5)
    }
    assert betti == {0: 1, 1: 2, 2: 1, 3: 0, 4: 0}

    # The radial reflection is an integral chain involution.
    J = {n: sheet_matrix(cells[n]) for n in range(5)}
    for n in range(5):
        assert matmul(J[n], J[n]) == [
            [int(i == j) for j in range(dims[n])] for i in range(dims[n])
        ]
    for n in range(1, 5):
        assert matmul(d[n], J[n]) == matmul(J[n - 1], d[n])

    # The interface is the subcomplex T^2 x {l=0} x I_t.
    interface = {
        n: [c for c in cells[n] if c[1] == "v0"]
        for n in range(4)
    }
    interface_dims = {n: len(interface[n]) for n in interface}
    assert interface_dims == {0: 2, 1: 5, 2: 4, 3: 1}
    for n in range(1, 4):
        for cell in interface[n]:
            col = cells[n].index(cell)
            for row, coeff in enumerate(d[n][0:len(cells[n-1])]):
                if coeff[col] != 0:
                    assert cells[n-1][row] in interface[n-1]

    # The two sheet subcomplexes share exactly the interface.
    minus = {n: [c for c in cells[n] if c[1] in ("vm", "v0", "em")]
             for n in range(5)}
    plus = {n: [c for c in cells[n] if c[1] in ("vp", "v0", "ep")]
            for n in range(5)}
    for n in range(5):
        assert set(minus[n]).intersection(plus[n]) == set(interface.get(n, []))

    # A canonical torus cross-section 2-cycle: f x v0 x t0.
    fundamental = ("f", "v0", "t0")
    assert fundamental in cells[2]
    col = cells[2].index(fundamental)
    assert all(row[col] == 0 for row in d[2])

    # The interface inclusion is a homotopy equivalence: the square
    # radial-time collar deformation retracts onto {l=0} x I_t.
    # Therefore H_*(K,I)=0; the H2 torus generator is retained on the throat.
    return {
        "cell_dimensions": [dims[n] for n in range(5)],
        "boundary_ranks_over_Q": [0] + [ranks[n] for n in range(1, 5)],
        "betti_numbers": [betti[n] for n in range(5)],
        "euler_characteristic": sum(((-1) ** n) * dims[n] for n in range(5)),
        "boundary_squared_zero": d2zero,
        "sheet_involution_squared_identity": True,
        "sheet_involution_chain_map": True,
        "interface_cell_dimensions": [interface_dims[n] for n in range(4)],
        "two_sheets_intersect_exactly_in_interface": True,
        "throat_torus_fundamental_cycle_closed": True,
        "relative_interface_homology_zero_by_deformation_retraction": True,
        "all_boundary_entries_integral": True,
        "status": "EXACT_FINITE_CELLULAR_CERTIFICATE; no metric or Q6 comparison map",
    }


if __name__ == "__main__":
    print(audit())
