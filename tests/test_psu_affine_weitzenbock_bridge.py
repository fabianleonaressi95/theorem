from scripts.audit_psu_affine_weitzenbock_bridge import (
    affine_square, audit, compose, identity, inverse,
)


def test_flat_lorentz_holonomy_can_have_nonzero_translation():
    result = audit()
    assert result["flat_lorentz_holonomy_error"] < 1e-14
    assert result["flat_lorentz_nonzero_translation_norm_inf"] > 0


def test_pure_translation_cannot_be_a_nontrivial_involution():
    g = (identity(), (0.0, 0.5, 0.0, 0.0))
    squared = affine_square(g)
    assert squared[0] == identity()
    assert squared[1] == (0.0, 1.0, 0.0, 0.0)


def test_nonzero_seam_shift_can_be_involutive_in_minus_one_eigenspace():
    L = ((1.0, 0.0, 0.0, 0.0),
         (0.0, -1.0, 0.0, 0.0),
         (0.0, 0.0, -1.0, 0.0),
         (0.0, 0.0, 0.0, 1.0))
    g = (L, (0.0, 0.25, 0.0, 0.0))
    squared = affine_square(g)
    assert squared[0] == identity()
    assert max(abs(x) for x in squared[1]) < 1e-14


def test_affine_inverse_and_composition():
    L = ((1.0, 0.0, 0.0, 0.0),
         (0.0, -1.0, 0.0, 0.0),
         (0.0, 0.0, -1.0, 0.0),
         (0.0, 0.0, 0.0, 1.0))
    g = (L, (0.0, 0.25, 0.0, 0.0))
    product = compose(g, inverse(g))
    assert product[0] == identity()
    assert max(abs(x) for x in product[1]) < 1e-14


def test_face_holonomy_composes_in_traversal_order():
    assert audit()["status"] == "PASS"
