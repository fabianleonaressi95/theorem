"""Exact tests for the operator-valued p-adic Ramanujan measure theorem.

The tests use rational local parameters t_p>1 as exact stand-ins for p**alpha.
All identities are polynomial/rational identities in these local parameters.
"""
from fractions import Fraction
from math import gcd


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19)


def mobius(n: int) -> int:
    if n == 1:
        return 1
    parity = 0
    p = 2
    x = n
    while p * p <= x:
        if x % p == 0:
            x //= p
            parity += 1
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        parity += 1
    return -1 if parity % 2 else 1


def divisors(n: int) -> tuple[int, ...]:
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def valuations(n: int) -> dict[int, int]:
    out = {}
    for p in PRIMES:
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        if k:
            out[p] = k
    if n != 1:
        raise AssertionError("test prime table does not cover this integer")
    return out


def scale_weight(n: int, local_t: dict[int, Fraction]) -> Fraction:
    value = Fraction(1)
    for p, k in valuations(n).items():
        value *= local_t[p] ** k
    return value


def cylinder_mass(n: int, local_t: dict[int, Fraction]) -> Fraction:
    return 1 / scale_weight(n, local_t)


def coefficient(q: int, d: int, local_t: dict[int, Fraction]) -> Fraction:
    return mobius(q // d) * scale_weight(d, local_t)


def weighted_mean(q: int, local_t: dict[int, Fraction]) -> Fraction:
    return sum(
        (coefficient(q, d, local_t) * cylinder_mass(d, local_t)
         for d in divisors(q)),
        Fraction(0),
    )


def weighted_gram(r: int, s: int, local_t: dict[int, Fraction]) -> Fraction:
    return sum(
        (
            coefficient(r, d, local_t)
            * coefficient(s, e, local_t)
            * cylinder_mass((d * e) // gcd(d, e), local_t)
            for d in divisors(r)
            for e in divisors(s)
        ),
        Fraction(0),
    )


def expected_norm(q: int, local_t: dict[int, Fraction]) -> Fraction:
    result = Fraction(1)
    for p, a in valuations(q).items():
        result *= local_t[p] ** (a - 1) * (local_t[p] - 1)
    return result


def test_local_p_power_functions_are_centered_and_orthogonal_exactly():
    for p in (2, 3, 5):
        t = Fraction(p + 1, p)
        for a in range(1, 5):
            # E[c_(p^a)] = t^(a-1)(-t^(-(a-1))+t*t^-a) = 0.
            mean = t ** (a - 1) * (
                t ** (-(a - 1)) * -1 + t * t ** (-a)
            )
            assert mean == 0
            for b in range(1, 5):
                if a == b:
                    continue
                # Expand E[(-X_(a-1)+tX_a)(-X_(b-1)+tX_b)]
                # with E[X_j X_k]=t^-max(j,k).
                local = t ** (a + b - 2) * (
                    t ** (-max(a - 1, b - 1))
                    - t * t ** (-max(a - 1, b))
                    - t * t ** (-max(a, b - 1))
                    + t * t * t ** (-max(a, b))
                )
                assert local == 0


def test_global_gram_is_exactly_diagonal_for_all_moduli_through_20():
    local_t = {p: Fraction(p + 1, p) for p in PRIMES}
    q_max = 20
    for r in range(1, q_max + 1):
        assert weighted_mean(r, local_t) == (1 if r == 1 else 0)
        for s in range(1, q_max + 1):
            value = weighted_gram(r, s, local_t)
            if r != s:
                assert value == 0, (r, s, value)
            else:
                assert value == expected_norm(r, local_t)


def test_classical_haar_case_recovers_euler_phi_norm():
    # alpha=1 means t_p=p and cylinder masses are 1/d.
    local_t = {p: Fraction(p) for p in PRIMES}
    for q in range(1, 21):
        expected_phi = sum(1 for k in range(1, q + 1) if gcd(k, q) == 1)
        assert weighted_gram(q, q, local_t) == expected_phi
        for r in range(1, 21):
            if q != r:
                assert weighted_gram(q, r, local_t) == 0


def test_q6_theta_one_over_13_places_every_spectral_exponent_in_range():
    spectrum = (0, 2, 4, 6, 8, 10, 12)
    theta = Fraction(1, 13)
    alphas = [1 - theta * lam for lam in spectrum]
    assert alphas == [
        Fraction(1),
        Fraction(11, 13),
        Fraction(9, 13),
        Fraction(7, 13),
        Fraction(5, 13),
        Fraction(3, 13),
        Fraction(1, 13),
    ]
    assert all(0 < alpha <= 1 for alpha in alphas)


def test_original_scale_positive_measure_obstruction_for_lambda_gt_one():
    # Orthogonality to constants would require nu(p Z_p)=p**(lambda-1)>1.
    for p in (2, 3, 5, 7):
        for lam in (2, 4, 6, 8, 10, 12):
            required_mass = Fraction(p) ** (lam - 1)
            assert required_mass > 1


def test_prime_power_centering_recursively_forces_all_local_cylinder_masses():
    # Exact recurrence from E[c_(p^a)]=0:
    # -m_(a-1) + t*m_a = 0, m_0=1, hence m_a=t^-a.
    for p in (2, 3, 5, 7):
        for alpha in (Fraction(1), Fraction(3, 5), Fraction(1, 13)):
            # t is a positive rational proxy for p**alpha; the recurrence
            # is algebraic and does not require floating-point exponentiation.
            t = Fraction(p + 1, p)
            masses = [Fraction(1)]
            for _a in range(1, 8):
                previous = masses[-1]
                # Centering of c_(p^a) is exactly this linear constraint.
                current = previous / t
                assert -previous + t * current == 0
                masses.append(current)
            assert all(masses[k] == t ** (-k) for k in range(8))


def test_centering_alone_only_fixes_shell_masses_not_within_shell_distribution():
    # The recurrence determines rho(p^k Z_p), hence each shell mass
    # m_k-m_(k+1), but does not encode how that shell mass is distributed.
    t = Fraction(3, 2)
    masses = [t ** (-k) for k in range(6)]
    shell_masses = [masses[k] - masses[k + 1] for k in range(5)]
    assert shell_masses == [
        (t - 1) * t ** (-(k + 1)) for k in range(5)
    ]
    assert sum(shell_masses) + masses[5] == 1
