from scripts.audit_q6_full_cubical_hodge import audit

def test_q6_cell_counts_and_shapes():
    data = audit(6)
    assert data["cell_dimensions"] == [64, 192, 240, 160, 60, 12, 1]
    assert data["coboundary_shapes"]["2"] == [160, 240]
    assert data["coboundary_shapes"]["3"] == [60, 160]

def test_q6_exact_ranks_and_betti_numbers():
    data = audit(6)
    assert data["coboundary_ranks"] == {"1": 63, "2": 129, "3": 111, "4": 49, "5": 11, "6": 1}
    assert data["betti_numbers"] == [1, 0, 0, 0, 0, 0, 0]

def test_q6_coboundary_squared_zero():
    assert all(audit(6)["D_squared_zero"].values())

def test_q6_two_and_three_cochain_spectra():
    h = audit(6)["hodge_decomposition"]
    assert h["2"]["spectrum"] == {"4": 15, "6": 60, "8": 90, "10": 60, "12": 15}
    assert h["3"]["spectrum"] == {"6": 20, "8": 60, "10": 60, "12": 20}