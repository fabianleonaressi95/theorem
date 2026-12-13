from collections import Counter
from cmath import exp
from itertools import permutations
from math import pi


def permutation_sign(p):
    inversions = sum(
        p[i] > p[j]
        for i in range(len(p))
        for j in range(i + 1, len(p))
    )
    return -1 if inversions % 2 else 1


def compose(p, q):
    """Composition p after q, with permutations represented as tuples."""
    return tuple(p[q[i]] for i in range(len(p)))


def permutation_order(p):
    identity = tuple(range(len(p)))
    power = identity
    for order in range(1, 121):
        power = compose(power, p)
        if power == identity:
            return order
    raise AssertionError("Unexpected order bound for S5")


def alternating_group_degree_five():
    return [
        p for p in permutations(range(5))
        if permutation_sign(p) == 1
    ]


def test_a5_has_60_elements_and_expected_order_distribution():
    a5 = alternating_group_degree_five()
    assert len(a5) == 60
    assert Counter(map(permutation_order, a5)) == {
        1: 1,
        2: 15,
        3: 20,
        5: 24,
    }


def test_a5_has_no_element_of_order_30_or_60():
    a5 = alternating_group_degree_five()
    orders = {permutation_order(p) for p in a5}
    assert 30 not in orders
    assert 60 not in orders


def test_sixty_spinorial_steps_of_twelve_degrees():
    # For rotations about z, U(theta) is diagonal with half-angle phases.
    def spinor_diagonal(theta_degrees):
        half_angle = theta_degrees * pi / 360.0
        return (exp(-1j * half_angle), exp(1j * half_angle))

    assert 60 * 12 == 720
    assert 30 * 12 == 360
    assert all(abs(z + 1) < 1e-12
               for z in spinor_diagonal(30 * 12))
    assert all(abs(z - 1) < 1e-12
               for z in spinor_diagonal(60 * 12))
