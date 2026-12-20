from scripts.audits.devin1581_t255_b6_extension import audit, b6_f_vector, h1_mod2


def test_b6_f_vector_and_euler():
    f = b6_f_vector()
    assert f == [62, 540, 1560, 1800, 720]
    assert sum(f[0::2]) - sum(f[1::2]) == 2


def test_b6_has_no_mod2_h1():
    h1 = h1_mod2()
    assert h1["H1_mod2"] == 0
    assert h1["rank_d1"] == 61
    assert h1["rank_d2"] == 479


def test_t255_cycle_and_b6_extension_audit():
    result = audit()
    assert result["status"] == "EXACT_CERTIFICATE"
    assert result["T255_cycle_certificate"]["twisted_H0"] == 0
    assert result["T255_cycle_certificate"]["twisted_H1"] == 0
    assert result["T255_cycle_certificate"]["det_delta_0"] == 4
    assert result["B6_order_complex"]["ordinary_cohomology_dimensions"] == {
        "H0": 1, "H1": 0, "H2": 0, "H3": 0, "H4": 1,
    }
    assert "no connected Möbius double cover" in result["extension_theorem"]["deck_cover_consequence"]
