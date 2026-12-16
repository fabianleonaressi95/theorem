from research.audits.audit_zernike_equatorial_gluing import (
    audit_global_sphere_complex, global_complex, matmul, zero_matrix,
)


def test_two_hemisphere_global_cohomology_at_degree_two():
    dims, ranks, betti = audit_global_sphere_complex(2)
    assert dims == (7, 7, 2)
    assert ranks == (6, 1)
    assert betti == (1, 0, 1)


def test_global_chain_identity_at_higher_small_degree():
    (_, _), (d0, d1), _ = global_complex(3)
    assert matmul(d1, d0) == zero_matrix(len(d1), len(d0[0]))


def test_trace_matching_is_exact_rational():
    (_, _), (_, _), (t0, t1) = global_complex(2)
    assert all(type(x).__name__ == "Fraction" for M in (t0,t1) for row in M for x in row)
