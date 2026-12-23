from src.sign_local_systems import (
    CellComplex2D,
    apply_vertex_gauge,
    boolean_order_complex,
    classify,
    cycle_complex,
    cycle_exponent_parity,
    double_cover_components,
    flat_sign_representatives,
    h1_dimension,
    is_flat_sign_system,
    t117_complex,
)


def test_cycle_sign_classes_and_double_covers():
    cx = cycle_complex(12)
    reps = flat_sign_representatives(cx)
    assert h1_dimension(cx) == 1
    assert len(reps) == 1
    assert classify(cx)["flat_class_count"] == 2
    assert double_cover_components(cx, (0,) * 12) == 2
    assert double_cover_components(cx, reps[0]) == 1


def test_even_and_odd_cycle_sign_parities_are_gauge_invariants():
    cx = cycle_complex(6)
    even = (1, 1, 0, 0, 0, 0)
    odd = (1, 0, 0, 0, 0, 0)
    gauge = (0, 1, 0, 1, 0, 1)
    even_gauged = apply_vertex_gauge(cx, even, gauge)
    odd_gauged = apply_vertex_gauge(cx, odd, gauge)
    assert cycle_exponent_parity(cx, even_gauged, tuple(range(6))) == 0
    assert cycle_exponent_parity(cx, odd_gauged, tuple(range(6))) == 1
    assert double_cover_components(cx, even_gauged) == 2
    assert double_cover_components(cx, odd_gauged) == 1


def test_t117_has_unique_nontrivial_flat_sign_class():
    cx = t117_complex()
    assert (cx.n_vertices, len(cx.edges), len(cx.faces)) == (12, 18, 6)
    assert h1_dimension(cx) == 1
    reps = flat_sign_representatives(cx)
    assert len(reps) == 1
    rep = reps[0]
    assert is_flat_sign_system(cx, rep)
    assert all(cycle_exponent_parity(cx, rep, face) == 0 for face in cx.faces)
    assert double_cover_components(cx, (0,) * len(cx.edges)) == 2
    assert double_cover_components(cx, rep) == 1


def test_t117_nontrivial_class_is_not_a_coboundary():
    cx = t117_complex()
    rep = flat_sign_representatives(cx)[0]
    # A coboundary would gauge to the zero exponent vector.  The canonical
    # gauge-fixed representative is nonzero, so the class is nontrivial.
    assert any(rep)
    assert classify(cx)["cover_components"]["nontrivial"] == [1]


def test_boolean_order_complex_b6_is_simply_connected_for_signs():
    cx = boolean_order_complex(6)
    assert (cx.n_vertices, len(cx.edges), len(cx.faces)) == (62, 540, 1560)
    assert h1_dimension(cx) == 0
    assert flat_sign_representatives(cx) == []
    assert double_cover_components(cx) == 2


def test_contractible_tree_has_only_trivial_sign_class():
    tree = CellComplex2D(4, ((0, 1), (1, 2), (2, 3)), ())
    assert h1_dimension(tree) == 0
    assert flat_sign_representatives(tree) == []
    assert double_cover_components(tree) == 2
