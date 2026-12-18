# CSS convention: H_X=partial_1 and H_Z=partial_2^T; cuts are logical X, paths logical Z.
from scripts.audit_q6_kitaev_balanced_boundary_family import (
    S_VALUES, audit, audit_case, boundary_sets,
)


def test_balanced_coordinate_selection_and_exchange_symmetry():
    swap = (3, 4, 5, 0, 1, 2)
    for s in S_VALUES:
        selected, a0, a1 = boundary_sets(s)
        assert len(selected) == s
        assert sum(i < 3 for i in selected) == s // 2
        assert sum(i >= 3 for i in selected) == s // 2
        assert {tuple(x[i] for i in swap) for x in a0} == a0
        assert {tuple(x[i] for i in swap) for x in a1} == a1


def test_exact_relative_chain_counts_and_ranks():
    expected = {
        2: ([32, 128, 192, 144, 58, 12, 1], [32, 95, 97, 47, 11, 1]),
        4: ([56, 184, 238, 160, 60, 12, 1], [56, 127, 111, 49, 11, 1]),
        6: ([62, 192, 240, 160, 60, 12, 1], [62, 129, 111, 49, 11, 1]),
    }
    for s in S_VALUES:
        result = audit_case(s)
        counts = [int(result["relative_cell_counts"][str(k)]) for k in range(7)]
        ranks = [int(result["relative_boundary_ranks"][str(k)]) for k in range(1, 7)]
        assert (counts, ranks) == expected[s]


def test_css_family_parameters_and_exact_min_cuts():
    expected = {
        2: (128, 32, 95, 1, 32, 2, 2),
        4: (184, 56, 127, 1, 16, 4, 4),
        6: (192, 62, 129, 1, 6, 6, 6),
    }
    for s in S_VALUES:
        css = audit_case(s)["css"]
        observed = (
            css["n"], css["rank_HX"], css["rank_HZ"], css["k"],
            css["dX"], css["dZ"], css["distance"],
        )
        assert observed == expected[s]


def test_fiber_formula_matches_all_computed_cases():
    for case in audit()["cases"]:
        assert case["css"]["n"] == case["predicted_formula"]["n"]
        assert case["css"]["dX"] == case["predicted_formula"]["dX"]
        assert case["css"]["dZ"] == case["predicted_formula"]["dZ"]
        assert case["css"]["distance"] == case["predicted_formula"]["distance"]


def test_relative_euler_characteristic_is_minus_one():
    for s in S_VALUES:
        counts = audit_case(s)["relative_cell_counts"]
        euler = sum((-1) ** k * counts[str(k)] for k in range(7))
        assert euler == -1


def test_physical_encoding_remains_open():
    assert audit()["epistemic_status"]["physical_encoding_from_CQ6"] == "OPEN"
