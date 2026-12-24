from scripts.q6_interior_jacobian_degree1_basis import audit, rows


def test_exact_degree_one_interior_monomial_basis():
    points = audit()
    assert len(points) == 560
    assert len(rows()) == 560
    assert len({row[1:7] for row in rows()}) == 560
    assert len({row[7:12] for row in rows()}) == 560


def test_all_basis_monomials_are_strictly_interior():
    for x in audit():
        sx = sorted(x)
        assert sum(x) == 15
        assert all(sum(sx[:k]) > k * (k - 1) // 2 for k in range(1, 6))
