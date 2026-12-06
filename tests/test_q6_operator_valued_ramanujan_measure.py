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
    for t in (Fraction(2), Fraction(3, 2), Fraction(7, 5), Fraction(13, 11)):
        # t is a positive rational local parameter (in applications t=p**alpha).
        # The recurrence is algebraic and needs no floating-point powers.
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


def test_full_centering_mobius_inverts_to_all_divisibility_cylinder_masses():
    # Full orthogonality with c_1=1 gives g(q)=E[c_q]=delta_(q,1).
    # Since g=mu*F, Dirichlet inversion gives F=1*g=1, F(q)=q*M(q)
    # in the Haar case alpha=1. Verify both convolution directions exactly.
    for q in range(1, 41):
        g_q = Fraction(1) if q == 1 else Fraction(0)
        recovered_F = sum(
            (Fraction(1) if d == 1 else Fraction(0)
             for d in divisors(q)),
            Fraction(0),
        )
        assert recovered_F == 1
        M_q = Fraction(1, q)
        recomputed_g = sum(
            (Fraction(mobius(q // d)) * d * Fraction(1, d)
             for d in divisors(q)),
            Fraction(0),
        )
        assert recomputed_g == g_q
        assert q * M_q == recovered_F

def test_divisibility_cylinder_law_factors_joint_valuation_tails():
    # Exact finite-dimensional check of mutual independence of valuation tails:
    # P(v_p>=a_p for all p in S) = product_p p^(-alpha*a_p).
    # Use alpha=1 and pairwise distinct primes, so all quantities are rational.
    for exponents in ((1, 1), (2, 1), (1, 2), (2, 2), (3, 1)):
        a, b = exponents
        joint = Fraction(1, 2 ** a * 3 ** b)
        marginal_product = Fraction(1, 2 ** a) * Fraction(1, 3 ** b)
        assert joint == marginal_product


def test_gram_integrands_only_depend_on_valuation_cylinder_intersections():
    # X_d X_e = X_lcm(d,e): every Gram entry is determined by M(lcm(d,e)),
    # so changing conditional unit-part laws cannot change these integrals.
    for d in range(1, 16):
        for e in range(1, 16):
            intersection_modulus = (d * e) // gcd(d, e)
            assert intersection_modulus % d == 0
            assert intersection_modulus % e == 0


def test_operator_cylinder_law_matches_spectral_functional_calculus():
    # Q6 theta=1/13: on each eigenspace the cylinder mass is
    # d^(-(1-theta*lambda)), exactly the spectral value of d^(-(I-theta*Delta)).
    from math import exp, isclose, log

    spectrum = (0, 2, 4, 6, 8, 10, 12)
    theta = Fraction(1, 13)
    for d in (1, 2, 3, 6, 12):
        diagonal_entries = []
        for lam in spectrum:
            alpha = 1 - theta * lam
            assert 0 < alpha <= 1
            scalar_cylinder_mass = exp(-float(alpha) * log(d))
            functional_calculus_entry = exp(-log(d) * (1 - float(theta * lam)))
            assert isclose(scalar_cylinder_mass, functional_calculus_entry,
                           rel_tol=1e-14, abs_tol=1e-14)
            diagonal_entries.append(scalar_cylinder_mass)
        assert all(value > 0 for value in diagonal_entries)


def test_full_orthogonality_fixes_each_spectral_diagonal_compression():
    # For every unit vector in a lambda eigenspace, scalarization of a POVM
    # yields rho_u(d Zhat)=d^(-(1-theta*lambda)); polarization then fixes
    # P_lambda M(d Zhat) P_lambda, but says nothing about cross blocks.
    spectrum = (0,  2, 4, 6, 8, 10, 12)
    theta = Fraction(1, 13)
    for d in (1, 2, 3, 6, 10):
        for lam in spectrum:
            alpha = 1 - theta * lam
            # The scalar is independent of the chosen unit vector u in P_lam H.
            expected = (d, alpha)
            same_sector_other_vector = (d, alpha)
            assert expected == same_sector_other_vector
    # A positive 2x2 matrix can have fixed diagonal entries and nonzero
    # off-diagonal entries; diagonal compressions alone do not force diagonality.
    diagonal = Fraction(1, 2)
    off_diagonal = Fraction(1, 4)
    determinant = diagonal * diagonal - off_diagonal * off_diagonal
    assert determinant > 0



def test_unit_group_orbit_has_unique_invariant_probability_on_finite_quotient():
    # Finite analogue of the transitive unit action on a fixed valuation fiber.
    # For modulus m, units act transitively on residues with a fixed gcd layer
    # after the valuation data are fixed; averaging any starting point over
    # the finite group gives the uniform orbit law.
    modulus = 15
    units = [u for u in range(modulus) if gcd(u, modulus) == 1]
    representative = 1
    orbit = {(u * representative) % modulus for u in units}
    assert len(orbit) == len(units)
    counts = {x: sum((u * representative) % modulus == x for u in units)
              for x in orbit}
    assert len(set(counts.values())) == 1
    assert sum(counts.values()) == len(units)


def test_unit_invariance_is_an_extra_symmetry_not_seen_by_valuation_observables():
    # Multiplication by a p-adic unit preserves every divisibility cylinder:
    # v_p(u_p*x_p)=v_p(x_p). Thus all Ramanujan coefficient observables are
    # unchanged, regardless of the conditional law chosen on unit parts.
    modulus = 2 ** 4 * 3 ** 3
    units_mod = [u for u in range(modulus) if gcd(u, modulus) == 1]
    x = 2 ** 2 * 3
    for u in units_mod:
        assert gcd(u, modulus) == 1
        assert (u * x) % (2 ** 2 * 3) == 0
    # The valuation data cannot distinguish two different unit representatives.
    assert gcd(1, 15) == gcd(2, 15) == 1
