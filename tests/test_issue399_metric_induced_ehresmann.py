import sympy as sp


def _curvature(A, x, y):
    """Coordinate-frame Ehresmann curvature for two base directions."""
    result = []
    for m in range(2):
        value = sp.diff(A[1][m], x[0]) - sp.diff(A[0][m], x[1])
        for n in range(2):
            value += A[0][n] * sp.diff(A[1][m], y[n])
            value -= A[1][n] * sp.diff(A[0][m], y[n])
        result.append(sp.simplify(value))
    return result


def test_fibre_coordinate_change_has_affine_A_and_tensorial_F():
    x1, x2, y1, y2, yp1, yp2, a, c = sp.symbols("x1 x2 y1 y2 yp1 yp2 a c")
    x = (x1, x2)
    y = (y1, y2)
    # A_1=(0,0), A_2=(-a*x1,0): F_12=(-a,0).
    A = ((0, 0), (-a * x1, 0))
    f = (y1 + c * x1 * y2, y2)
    jac_y = sp.Matrix([[sp.diff(fr, ym) for ym in y] for fr in f])
    transformed = []
    for mu in range(2):
        transformed.append(tuple(
            sp.diff(f[r], x[mu]) + sum(A[mu][m] * sp.diff(f[r], y[m]) for m in range(2))
            for r in range(2)
        ))
    # Express the transformed coefficients in (x,y') coordinates.
    inverse = {y1: yp1 - c * x1 * yp2, y2: yp2}
    A_prime = tuple(tuple(sp.simplify(value.subs(inverse)) for value in row) for row in transformed)
    F_prime = _curvature(A_prime, x, (yp1, yp2))
    F_old = _curvature(A, x, y)
    expected = []
    for r in range(2):
        expected.append(sp.simplify(sum(F_old[m] * jac_y[r, m] for m in range(2)).subs(inverse)))
    assert all(sp.simplify(F_prime[r] - expected[r]) == 0 for r in range(2))
    assert sp.simplify(F_prime[0] + a) == 0
    assert sp.simplify(F_prime[1] + a * c * x1) == 0


def test_metric_orthogonal_selector_gives_flat_and_nonflat_examples():
    x1, x2, y1, y2, a = sp.symbols("x1 x2 y1 y2 a", nonzero=True)
    # G=(dx1)^2+(dx2)^2+(dy1+a*x1*dx2)^2+(dy2)^2.
    g_mixed = sp.Matrix([[0, 0], [a * x1, 0]])
    g_vertical = sp.eye(2)
    A = -g_mixed * g_vertical.inv()
    assert A == sp.Matrix([[0, 0], [-a * x1, 0]])
    H1 = sp.Matrix([1, 0, A[0, 0], A[0, 1]])
    H2 = sp.Matrix([0, 1, A[1, 0], A[1, 1]])
    # Their bracket has vertical component (-a,0).
    bracket_vertical = sp.Matrix([sp.diff(H2[2], x1) - sp.diff(H1[2], x2),
                                   sp.diff(H2[3], x1) - sp.diff(H1[3], x2)])
    assert bracket_vertical == sp.Matrix([-a, 0])
    # Product metric has zero mixed block, hence A=0 and F=0.
    A_flat = -sp.zeros(2, 2) * sp.eye(2)
    assert A_flat == sp.zeros(2, 2)
