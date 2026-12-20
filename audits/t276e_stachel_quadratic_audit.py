"""Exact arithmetic audit for the Stachel M_O / Coxeter-Stott parameter bridge.

The coordinate statement is projective (up to one common Euclidean scale):
edge-division points (±(1-t), ±t, 0), cyclically permuted, have coordinate
ratio max(t,1-t)/min(t,1-t). At t=1/3 the oriented vertex set is the Jessen
set (±2, ±1, 0) up to scale; t=2/3 gives its reflected orientation. This
certifies the vertex-set shape, not the complete rigid-panel mechanism.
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
    """Twelve cyclic edge-division vertices, up to common global scale.

    The common factor converting the standard axis-octahedron to unit edge
    length, and Stachel's subsequent 1/l(t) dilation, are intentionally
    omitted: both are common global scales and do not change similarity.
    """
    t = Fraction(t)
    if not 0 <= t <= 1:
        raise ValueError("t must lie in [0,1]")
    points = set()
    for first_axis in range(3):
        second_axis = (first_axis + 1) % 3
        for signs in product((-1, 1), repeat=2):
            p = [Fraction(0), Fraction(0), Fraction(0)]
            p[first_axis] = signs[0] * (1 - t)
            p[second_axis] = signs[1] * t
            points.add(tuple(p))
    return frozenset(points)


def jessen_vertex_set():
    """Jessen's oriented cyclic-permutation set (±2,±1,0)."""
    points = set()
    for first_axis in range(3):
        second_axis = (first_axis + 1) % 3
        for signs in product((-1, 1), repeat=2):
            p = [0, 0, 0]
            p[first_axis] = 2 * signs[0]
            p[second_axis] = signs[1]
            points.add(tuple(p))
    return frozenset(points)


def jessen_vertex_orientation_certificate(t):
    """Return direct/reflected after exact scale-3 comparison, else no_match."""
    t = Fraction(t)
    scaled = frozenset(
        tuple(3 * c for c in p) for p in stachel_edge_vertex_set(t)
    )
    jessen = jessen_vertex_set()
    if scaled == jessen:
        return "direct"
    reflected = frozenset((p[1], p[0], p[2]) for p in jessen)
    if scaled == reflected:
        return "reflected"
    return "no_match"


def jessen_vertex_similarity_certificate(t):
    return jessen_vertex_orientation_certificate(t) in ("direct", "reflected")



def stachel_tau_landmark(t):
    """Exact (sin(tau), cos(tau)) at the Jessen-ratio landmarks."""
    t = Fraction(t)
    if t == Fraction(1, 3):
        return ("1/2", "sqrt(3)/2", "pi/6")
    if t == Fraction(2, 3):
        return ("1", "0", "pi/2")
    raise ValueError("exact landmark currently implemented only for t=1/3,2/3")


def stachel_a13_landmark(t):
    """Exact Stachel trajectory point; not the full 12-point orbit."""
    t = Fraction(t)
    if t == Fraction(1, 3):
        return (("sqrt(3)/3", "2/3", "sqrt(2)/3"), Fraction(1))
    if t == Fraction(2, 3):
        return (("0", "-1/3", "2*sqrt(2)/3"), Fraction(1))
    raise ValueError("exact trajectory landmark currently implemented only for t=1/3,2/3")


def coxeter_stott_ratio_from_stachel_t(t):
    """Positive shape parameter s=max(t,1-t)/min(t,1-t)."""
    return stachel_shape_ratio(t)


def coxeter_stott_oriented_ratio_from_stachel_t(t):
    """Oriented ratio t/(1-t); reflection data must be tracked separately."""
    t = Fraction(t)
    if not 0 < t < 1:
        raise ValueError("t must lie in (0,1)")
    return t / (1 - t)


def exact_summary():
    return {
        "flag_count": 120,
        "q6_square_count": 240,
        "f_at_0_4_6_7": tuple(quadratic_response(x) for x in (0, 4, 6, 7)),
        # Exact values represented as a+b*sqrt(5).
        "f_at_1_over_phi": (Fraction(241, 480), Fraction(1, 480)),
        "f_at_1_over_phi_squared": (Fraction(253, 480), Fraction(-1, 96)),
        # Stachel's cos(tau) at the golden-section configurations.
        # The first pair encodes (7 - 3*sqrt(5))/16 = cos(tau)^2.
        "cos_tau_squared_at_1_over_phi": (Fraction(7, 16), Fraction(-3, 16)),
        "cos_tau_at_1_over_phi_squared": "sqrt(10)/4",
        "panel_dihedral_cosine": Fraction(-1, 3),
        "second_forward_difference": second_forward_difference(),
        "first_forward_difference_at_0": first_forward_difference(0),
        "stachel_ratio_t_half": stachel_shape_ratio(Fraction(1, 2)),
        "stachel_ratio_t_third": stachel_shape_ratio(Fraction(1, 3)),
        "stachel_ratio_t_two_thirds": stachel_shape_ratio(Fraction(2, 3)),
        "jessen_similarity_t_third": jessen_vertex_similarity_certificate(Fraction(1, 3)),
        "jessen_similarity_t_two_thirds": jessen_vertex_similarity_certificate(Fraction(2, 3)),
        "jessen_orientation_t_third": jessen_vertex_orientation_certificate(Fraction(1, 3)),
        "jessen_orientation_t_two_thirds": jessen_vertex_orientation_certificate(Fraction(2, 3)),
        "tau_t_third": stachel_tau_landmark(Fraction(1, 3)),
        "tau_t_two_thirds": stachel_tau_landmark(Fraction(2, 3)),
        "a13_t_third": stachel_a13_landmark(Fraction(1, 3)),
        "a13_t_two_thirds": stachel_a13_landmark(Fraction(2, 3)),
        "coxeter_stott_s_t_third": coxeter_stott_ratio_from_stachel_t(Fraction(1, 3)),
        "coxeter_stott_s_t_two_thirds": coxeter_stott_ratio_from_stachel_t(Fraction(2, 3)),
        "oriented_ratio_t_third": coxeter_stott_oriented_ratio_from_stachel_t(Fraction(1, 3)),
        "oriented_ratio_t_two_thirds": coxeter_stott_oriented_ratio_from_stachel_t(Fraction(2, 3)),
        "full_jessen_mechanism_identity": "OPEN",
        "quadratic_geometric_origin": "CONDITIONAL",
    }


if __name__ == "__main__":
    print(exact_summary())
