from audits.q6_mobius_zeta_heat import (
    EXPECTED,
    audit_q6_mobius_zeta_heat,
    continuous_scale_heat_operator,
    mobius_sieve,
    q6_laplacians,
    root_dilation_character_ratio,
    scale_translation_mobius_multiplier,
)


def test_mobius_sieve_initial_values():
    assert mobius_sieve(15).tolist() == [
        0, 1, -1, -1, 0, -1, 1, -1, 0, 0, 1, -1, 0, -1, 1, 1
    ]


def test_q6_incidence_and_expected_two_skeleton_spectra():
    q6, _, _, laplacians = q6_laplacians()
    assert q6["D0"].shape == (192, 64)
    assert q6["D1"].shape == (240, 192)
    assert (q6["D1"].astype("int64") @ q6["D0"].astype("int64")).max() == 0
    assert [sum(EXPECTED[k].values()) for k in range(3)] == [64, 192, 240]
    assert [L.shape[0] for L in laplacians] == [64, 192, 240]


def test_zeta_heat_chain_map_and_tail_certificate():
    result = audit_q6_mobius_zeta_heat(cutoff=1000)
    residuals = result["chain_map_operator_norm_residuals"]
    assert residuals["D0_G0_minus_G1_D0"] < 1e-9
    assert residuals["D1_G1_minus_G2_D1"] < 1e-9
    assert result["d1_d0_max_abs_exact_integer"] == 0
    assert result["harmonic_kernel_dimensions"] == [1, 0, 111]
    assert sorted(result["zeta_multipliers_1_over_zeta_1_plus_lambda"]) == [
        "10", "12", "2", "4", "6", "8"
    ]
    heat = result["mobius_heat_series"]
    assert heat["all_errors_below_bound_plus_1e-10"]
    assert max(heat["max_abs_error_by_degree"]) < 1e-5


def test_scale_translation_is_the_zeta_eigenaction_not_root_dilation():
    # The scale translation V_m f(x)=f(x/m) acts diagonally on x**lambda.
    for exponent in (2, 4, 6, 8, 10, 12):
        partial = scale_translation_mobius_multiplier(exponent, cutoff=10000)
        import scipy.special
        exact = 1.0 / scipy.special.zeta(1.0 + exponent, 1.0)
        assert abs(partial - exact) < 1e-8

    # Root dilation x -> x**(1/2) has an x-dependent ratio and is not
    # diagonal on x**2; this guards against conflating the two actions.
    ratio_at_4 = root_dilation_character_ratio(4.0, 2.0, 2)
    ratio_at_9 = root_dilation_character_ratio(9.0, 2.0, 2)
    assert ratio_at_4 != ratio_at_9


def test_continuous_scale_semigroup_and_generator():
    _, _, _, laplacians = q6_laplacians()
    for laplacian in laplacians:
        h2 = continuous_scale_heat_operator(laplacian, 2.0)
        h3 = continuous_scale_heat_operator(laplacian, 3.0)
        h6 = continuous_scale_heat_operator(laplacian, 6.0)
        assert max(abs((h2 @ h3 - h6)).ravel()) < 2e-10

        # Central difference with respect to u=log(r) at u=0:
        # d/du exp(-u Delta)|_{u=0} = -Delta.
        eps = 1e-6
        hp = continuous_scale_heat_operator(laplacian, float(__import__("math").exp(eps)))
        hm = continuous_scale_heat_operator(laplacian, float(__import__("math").exp(-eps)))
        derivative = (hp - hm) / (2 * eps)
        assert max(abs((derivative + laplacian)).ravel()) < 2e-7



def test_liouvillian_ramanujan_gram_is_exact_and_classical_at_zero():
    from fractions import Fraction
    from audits.q6_ramanujan_liouvillian_gram import (
        audit_liouvillian_ramanujan_gram,
        centered_gram,
        liouvillian_ramanujan_gram,
    )

    report = audit_liouvillian_ramanujan_gram(12)
    assert report["results_by_eigenvalue"]["0"]["classical_ramanujan_orthogonality_exact"]
    for lam in (2, 4, 6, 8, 10, 12):
        assert centered_gram(2, 4, lam) != 0
        t = Fraction(2, 1) ** (1 - lam)
        assert centered_gram(2, 4, lam) == t * t * (t - 2) / 8
    assert liouvillian_ramanujan_gram(2, 4, 0) == 0


def test_centering_does_not_restore_deformed_ramanujan_orthogonality():
    from fractions import Fraction
    from audits.q6_ramanujan_liouvillian_gram import (
        centered_gram,
        liouvillian_ramanujan_mean,
        liouvillian_ramanujan_gram,
    )

    assert liouvillian_ramanujan_mean(2, 2) == Fraction(-3, 4)
    assert liouvillian_ramanujan_mean(4, 2) == Fraction(-3, 16)
    assert liouvillian_ramanujan_gram(2, 4, 2) == Fraction(3, 32)
    assert centered_gram(2, 4, 2) == Fraction(-3, 64)
