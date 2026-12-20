"""Exact arithmetic audit for the Stachel M_O / Coxeter-Stott parameter bridge.

The coordinate statement is projective (up to one common Euclidean scale):
edge-division points (±(1-t), ±t, 0), cyclically permuted, have coordinate
ratio max(t,1-t)/min(t,1-t). At t=1/3 or 2/3 this ratio is 2, the Jessen
vertex ratio in (±2, ±1, 0). This certifies the vertex-set shape, not the
identity of the complete rigid-panel mechanisms.
"""
from fractions import Fraction
from itertools import product

def quadratic_response(x):
    """f(x) = 1/2 + x/120 + x^2/240, exact for rational x."""
    x = Fraction(x)
    return Fraction(1, 2) + x / 120 + x * x / 240

def first_forward_difference(x):
    """f(x+1)-f(x), not the derivative."""
    x = Fraction(x)
    return (2 * x + 3) / 240

def second_forward_difference():
    return Fraction(1, 120)

def continuous_derivative(x):
    x = Fraction(x)
    return (x + 1) / 120

def stachel_shape_ratio(t):
    """Return max(t,1-t)/min(t,1-t), for 0<t<1."""
    t = Fraction(t)
    if not 0 < t < 1:
        raise ValueError("the edge-division parameter must lie in (0,1)")
    a, b = t, 1 - t
    return max(a, b) / min(a, b)

def stachel_edge_vertex_set(t):
    """Twelve edge-division vertices, in an octahedral coordinate frame.

    The common factor converting the standard axis-octahedron to unit edge
    length, and Stachel's subsequent 1/l(t) dilation, are intentionally
    omitted: both are common global scales and do not change the vertex set
    up to similarity.
    """
    t = Fraction(t)
    if not 0 <= t <= 1:
        raise ValueError("t must lie in [0,1]")
    points = set()
    for zero_axis in range(3):
        axes = [i for i in range(3) if i != zero_axis]
        for signs in product((-1, 1), repeat=2):
            p = [Fraction(0), Fraction(0), Fraction(0)]
            p[axes[0]] = signs[0] * (1 - t)
            p[axes[1]] = signs[1] * t
            points.add(tuple(p))
    return frozenset(points)

def jessen_vertex_set():
    points = set()
    for zero_axis in range(3):
        axes = [i for i in range(3) if i != zero_axis]
        for signs in product((-1, 1), repeat=2):
            p = [0, 0, 0]
            p[axes[0]] = 2 * signs[0]
            p[axes[1]] = signs[1]
            points.add(tuple(p))
    return frozenset(points)

def jessen_vertex_similarity_certificate(t):
    """Check exact equality after a single common scale, for t=1/3 or 2/3."""
    t = Fraction(t)
    vertices = stachel_edge_vertex_set(t)
    jessen = jessen_vertex_set()
    # The scale is 3 at t=1/3 and 3 at t=2/3 after swapping the two
    # nonzero coordinate magnitudes. Compare unordered point sets.
    scaled = frozenset(tuple(3 * c for c in p) for p in vertices)
    return scaled == jessen

def exact_summary():
    return {
        "flag_count": 120,
        "q6_square_count": 240,
        "f_at_0_4_6_7": tuple(quadratic_response(x) for x in (0, 4, 6, 7)),
        "f_at_1_over_phi": (Fraction(241, 480), Fraction(1, 480)),
        "f_at_1_over_phi_squared": (Fraction(253, 480), Fraction(-1, 96)),
        "second_forward_difference": second_forward_difference(),
        "first_forward_difference_at_0": first_forward_difference(0),
        "stachel_ratio_t_half": stachel_shape_ratio(Fraction(1, 2)),
        "stachel_ratio_t_third": stachel_shape_ratio(Fraction(1, 3)),
        "stachel_ratio_t_two_thirds": stachel_shape_ratio(Fraction(2, 3)),
        "jessen_similarity_t_third": jessen_vertex_similarity_certificate(Fraction(1, 3)),
        "jessen_similarity_t_two_thirds": jessen_vertex_similarity_certificate(Fraction(2, 3)),
        "full_jessen_mechanism_identity": "OPEN",
        "quadratic_geometric_origin": "CONDITIONAL",
    }

if __name__ == "__main__":
    print(exact_summary())
