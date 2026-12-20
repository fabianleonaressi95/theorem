from scripts.audits.devin1581_holonomy_extension import (
    audit,
    b6_order_complex_counts_and_ranks,
    embedded_t117_cycle,
    minimal_disk_examples,
)


def test_b6_order_complex_has_no_mod2_h1():
    ranks = b6_order_complex_counts_and_ranks()
    assert ranks["vertices"] == 62
    assert ranks["edges"] == 540
    assert ranks["triangles"] == 1560
    assert ranks["rank_boundary_1"] == 61
    assert ranks["rank_boundary_2_on_triangles"] == 479
    assert ranks["H1_mod2_dimension"] == 0


def test_embedded_t117_cycle_has_odd_sign_product():
    cycle = embedded_t117_cycle()
    assert cycle["subdivided_edges"] == 12
    assert cycle["sign_product"] == -1
    assert len(cycle["edge_entries"]) == 12


def test_full_audit_certifies_no_flat_extension():
    result = audit()
    assert result["status"] == "EXACT_CERTIFICATE"
    assert result["B6_order_complex"]["H1_mod2_dimension"] == 0
    assert result["T247_filling_certificate"]["filling_triangles"] == 24
    assert result["T247_filling_certificate"]["boundary_verified_over_GF2"] is True
    assert result["conclusion"]["flat_extension_possible"] is False
    assert result["conclusion"]["restriction_map_image_dimension"] == 0


def test_minimal_disk_criterion_examples():
    examples = minimal_disk_examples()
    assert examples["even_minus_one_edges"]["flat_extension_to_disk"] is True
    assert examples["odd_minus_one_edges"]["flat_extension_to_disk"] is False
