from audits.dodeca_icosa_q6_chain_homology import run_audit


def test_chain_complexes_and_c3_actions():
    r = run_audit()
    assert r.betti_h3 == (1, 0, 1)
    assert r.betti_q6 == (1, 0, 111)
    assert r.err_d1d2_h3 < 1e-12
    assert r.err_d1d2_q6 < 1e-12
    assert r.err_order3_h3 < 1e-10
    assert r.err_order3_q6 < 1e-10
    assert r.err_boundary_comm_h3 < 1e-10
    assert r.err_boundary_comm_q6 < 1e-10
    assert all(d > 0 for d in r.c3_inv_dims_h3)
    assert all(d > 0 for d in r.c3_inv_dims_q6)


def test_c3_equivariant_chain_map_and_h2_lift():
    r = run_audit()
    assert r.err_chain_d1 < 1e-9
    assert r.err_chain_d2 < 1e-9
    assert r.err_equiv_c3 < 1e-10
    assert abs(r.deg_h0 - 1.0) < 1e-10

    # The least-norm lift is orthogonal to ker(d2_Q6); the added cycle
    # changes the representative while preserving the chain-map equation.
    assert r.norm_h2_min_norm < 1e-8
    assert r.ker2_q6_c3_inv_dim > 0
    assert r.norm_h2_cycle_lifted > 1e-8
    assert r.err_cycle_closure < 1e-9
    assert r.err_c3_on_h2_cycle < 1e-9


def test_laplacian_intertwining_is_reported_as_numerical():
    r = run_audit()
    assert r.numerical_rank_tol == 1e-8
    assert r.numerical_intertwiner_null_dim >= 0
    assert set(r.common_eigenvalues_by_deg) == {0, 1, 2}
    assert r.rel_intertwine_l0 >= 0
    assert r.rel_intertwine_l1 >= 0
    assert r.rel_intertwine_l2 >= 0
