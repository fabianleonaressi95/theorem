from collections import Counter
from itertools import permutations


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
    # Physical rotation angle. The spin representation uses half-angle.
    assert 60 * 12 == 720
    assert 30 * 12 == 360
    # For U(theta)=exp(-i theta sigma_n / 2):
    # theta=360 degrees gives -I; theta=720 degrees gives +I.
    assert (30 * 12) // 180 == 2
    assert (60 * 12) // 180 == 4
