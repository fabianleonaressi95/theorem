from research.audits.audit_zernike_equatorial_gluing import (
    audit_global_sphere_complex, global_complex, matmul, zero_matrix,
)


def test_two_hemisphere_global_cohomology_at_degree_two():
    dims, ranks, betti = audit_global_sphere_complex(2)
    assert dims == (7, 7, 2)
    assert ranks == (6, 1)
    assert betti == (1, 0, 1)


def test_sphere_betti_numbers_through_degree_five():
    for n in range(2, 6):
        dims, ranks, betti = audit_global_sphere_complex(n)
        assert betti == (1, 0, 1)
        assert dims[1] - ranks[0] - ranks[1] == 0


def test_trace_matching_is_exact_rational():
    (_, _), (_, _), (t0, t1) = global_complex(2)
    assert all(type(x).__name__ == "Fraction" for M in (t0,t1) for row in M for x in row)
