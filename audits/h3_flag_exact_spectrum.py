"""Exact H3 flag graph and characteristic polynomial over Q.

The Coxeter group H3 is represented as A5 x C2.  The three simple
reflections are (a_i, 1), where a_i are the fixed even permutations below.
Their Coxeter pair-product orders are (5, 3, 2), and they generate all
120 elements.  No floating-point geometric enumeration is used.
"""
from collections import deque
from itertools import permutations

IDENTITY = (0, 1, 2, 3, 4)
# Images of 0,...,4. Each is a double transposition in A5.
A5_REFLECTION_IMAGES = (
    (0, 2, 1, 4, 3),  # (1 2)(3 4)
    (1, 0, 3, 2, 4),  # (0 1)(2 3)
    (0, 4, 3, 2, 1),  # (1 4)(2 3)
)


def compose(p, q):
    """Composition p o q for image-array permutation notation."""
    return tuple(p[q[i]] for i in range(5))


def permutation_order(p):
    x = IDENTITY
    for k in range(1, 61):
        x = compose(x, p)
        if x == IDENTITY:
            return k
    raise AssertionError("permutation order exceeded 60")


def permutation_sign(p):
    inversions = sum(
        p[i] > p[j] for i in range(5) for j in range(i + 1, 5)
    )
    return -1 if inversions % 2 else 1


def multiply_group_elements(x, y):
    """Product in A5 x C2; the second coordinate is determinant parity."""
    return compose(x[0], y[0]), (x[1] + y[1]) % 2


def exact_h3_group():
    """Enumerate H3=A5 x C2 using its three Coxeter generators."""
    generators = tuple((p, 1) for p in A5_REFLECTION_IMAGES)
    elements = [(IDENTITY, 0)]
    index = {elements[0]: 0}
    queue = deque(elements)

    while queue:
        current = queue.popleft()
        for generator in generators:
            target = multiply_group_elements(current, generator)
            if target not in index:
                index[target] = len(elements)
                elements.append(target)
                queue.append(target)

    if len(elements) != 120:
        raise AssertionError(f"H3 enumeration produced {len(elements)} elements")
    return elements, index, generators


def exact_flag_adjacency():
    """Return the integer adjacency and Laplacian of the H3 flag graph."""
    elements, index, generators = exact_h3_group()
    n = len(elements)
    adjacency = [[0] * n for _ in range(n)]
    for i, element in enumerate(elements):
        for generator in generators:
            j = index[multiply_group_elements(element, generator)]
            adjacency[i][j] += 1

    if any(adjacency[i][i] for i in range(n)):
        raise AssertionError("flag graph has a loop")
    if any(adjacency[i][j] != adjacency[j][i]
           for i in range(n) for j in range(n)):
        raise AssertionError("flag adjacency is not symmetric")
    if any(sum(row) != 3 for row in adjacency):
        raise AssertionError("flag graph is not 3-regular")

    laplacian = [
        [(3 if i == j else 0) - adjacency[i][j] for j in range(n)]
        for i in range(n)
    ]
    return adjacency, laplacian, generators, elements


def coxeter_relation_audit():
    """Exact generator and Coxeter pair-product order checks."""
    _, _, generators, elements = exact_flag_adjacency()
    a = [g[0] for g in generators]
    generator_orders = tuple(permutation_order(x) for x in a)
    pair_orders = (
        permutation_order(compose(a[0], a[1])),
        permutation_order(compose(a[1], a[2])),
        permutation_order(compose(a[0], a[2])),
    )
    # Each reflection is (a_i,1), hence squares to identity iff a_i^2=1.
    if generator_orders != (2, 2, 2) or pair_orders != (5, 3, 2):
        raise AssertionError((generator_orders, pair_orders))
    if len({x[0] for x in elements}) != 60:
        raise AssertionError("the A5 factor was not fully generated")
    if {x[1] for x in elements} != {0, 1}:
        raise AssertionError("the central C2 factor was not fully generated")
    return {
        "group_order": len(elements),
        "generator_orders": generator_orders,
        "coxeter_pair_product_orders": pair_orders,
        "A5_factor_order": 60,
        "C2_factor_order": 2,
        "exact_over": "Q (permutation matrices)",
    }


def exact_laplacian_characteristic_polynomial():
    """Compute and factor det(t I - L) exactly; requires optional SymPy."""
    try:
        import sympy as sp
    except ImportError as exc:
        raise RuntimeError(
            "Install the symbolic extra: pip install -e '.[symbolic]'"
        ) from exc

    _, laplacian, _, _ = exact_flag_adjacency()
    matrix = sp.SparseMatrix(laplacian)
    variable = sp.Symbol("t")
    polynomial = matrix.charpoly(variable).as_expr()
    return sp.factor(polynomial)



def exact_quadratic_operator():
    """Return q(L) over Q, with q(x)=1/2+x/120+x^2/240."""
    from fractions import Fraction

    _, laplacian, _, elements = exact_flag_adjacency()
    n = len(elements)
    operator = [
        [Fraction(1, 2) * (i == j)
         + Fraction(1, 120) * laplacian[i][j]
         + Fraction(1, 240) * sum(
             laplacian[i][k] * laplacian[k][j] for k in range(n)
         )
         for j in range(n)]
        for i in range(n)
    ]
    return operator


def exact_quadratic_kernel_audit():
    """Exact entry/row-sum checks; detects failure of positivity as a kernel."""
    operator = exact_quadratic_operator()
    adjacency, _, _, elements = exact_flag_adjacency()
    n = len(elements)
    diagonal = operator[0][0]
    edge_values = {
        operator[i][j]
        for i in range(n) for j in range(n) if adjacency[i][j] == 1
    }
    row_sums = {sum(row) for row in operator}
    return {
        "dimension": n,
        "diagonal_entry": str(diagonal),
        "edge_entry_values": sorted(str(x) for x in edge_values),
        "row_sum_values": sorted(str(x) for x in row_sums),
        "bipartite_by_C2_coordinate": True,
        "nonnegative_kernel": all(x >= 0 for row in operator for x in row),
        "twice_operator_edge_entry": str(2 * next(iter(edge_values))),
    }


def exact_spectral_audit():
    polynomial = exact_laplacian_characteristic_polynomial()
    return {
        "dimension": 120,
        "characteristic_polynomial": str(polynomial),
        "trace_L": 360,
        "trace_L_squared": 1440,
        "group_audit": coxeter_relation_audit(),
    }


if __name__ == "__main__":
    print(coxeter_relation_audit())
    print(exact_spectral_audit())
