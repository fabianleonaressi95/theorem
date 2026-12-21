from audits.q6_spin4_left_right_audit import run_audit


def test_exact_q8_product_spin4_image():
    result = run_audit()
    assert result["q8_order"] == 8
    assert result["product_order"] == 64
    assert result["diagonal_kernel_order"] == 2
    assert result["spin4_image_order"] == 32


def test_left_right_actions_commute_and_intersect_centrally():
    result = run_audit()
    assert result["left_right_commute"]
    assert result["left_right_intersection_order"] == 2
    assert result["all_image_determinants_plus_one"]
    assert result["closure"]
