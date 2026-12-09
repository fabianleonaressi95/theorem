import numpy as np
import pytest

from scripts.audit_q6_whitney_nested_transfer import (
    build_nested_whitney_prolongations,
    exact_edge_star_orbit_certificates,
    exact_midpoint_row_coefficients,
    flux_intertwining_report,
    common_refinement_2_to_3_report,
    exact_flux_intertwining_certificate,
    exact_representative_edge_star_certificate,
)


@pytest.fixture(scope="module")
def report():
    return {
        "nested_flux_intertwining": [flux_intertwining_report(2), flux_intertwining_report(3)],
        "non_nested_2_to_3": common_refinement_2_to_3_report(),
        "exact_flux_certificates": [exact_flux_intertwining_certificate(2), exact_flux_intertwining_certificate(3)],
        "exact_representative_edge_star_certificates": [
            exact_representative_edge_star_certificate(2, 3),
            exact_representative_edge_star_certificate(3, 3),
        ],
        "exact_midpoint_row_coefficients": exact_midpoint_row_coefficients(),
        "exact_edge_star_refinement_sweep": [
            exact_edge_star_orbit_certificates(n, 3) for n in (2, 3, 4, 5, 6, 7, 8)
        ],
    }


def test_nested_inclusions_2_to_6_and_3_to_6_are_commuting_and_isometric():
    for nc, nf in ((2, 6), (3, 6)):
        coarse, fine, P0, P1, P2 = build_nested_whitney_prolongations(nc, nf)
        assert np.linalg.norm((fine.d0 @ P0 - P1 @ coarse.d0).data) < 1e-10
        assert np.linalg.norm((fine.d1 @ P1 - P2 @ coarse.d1).data) < 1e-10
        for P, Mf, Mc in (
            (P0, fine.mass0, coarse.mass0),
            (P1, fine.mass1, coarse.mass1),
            (P2, fine.mass2, coarse.mass2),
        ):
            defect = P.T @ Mf @ P - Mc
            assert defect.nnz == 0 or abs(defect.data).max(initial=0.0) < 1e-11


def test_uniform_2_to_3_is_not_a_nested_inclusion():
    with pytest.raises(ValueError, match="not nested"):
        build_nested_whitney_prolongations(2, 3)


def test_midpoint_flux_intertwining_is_special_to_n2(report):
    rows = {r["refinement"]: r for r in report["nested_flux_intertwining"]}
    assert rows["1->2"]["relative_frobenius_residual"] < 1e-10
    assert rows["1->3"]["relative_frobenius_residual"] > 1e-2


def test_face_interior_flux_rows_vanish_and_edge_strata_are_isolated(report):
    rows = {r["refinement"]: r for r in report["nested_flux_intertwining"]}
    n2 = rows["1->2"]["local_star"]
    n3 = rows["1->3"]["local_star"]
    assert n2["face_interior"]["rows_tested"] == 240
    assert n2["face_interior"]["zero_rows_below_1e-13"] == 240
    assert n3["face_interior"]["rows_tested"] == 960
    assert n3["face_interior"]["zero_rows_below_1e-13"] == 960
    assert n2["edge_interior"]["rows_tested"] == 192
    assert n3["edge_interior"]["rows_tested"] == 384
    r2 = n2["edge_interior"]["max_relative_residual_by_graph_radius"]
    r3 = n3["edge_interior"]["max_relative_residual_by_graph_radius"]
    for residuals in (r2, r3):
        values = [residuals[str(radius)] for radius in range(4)]
        assert all(np.isfinite(value) for value in values)
        assert all(values[k+1] <= values[k] + 1e-12 for k in range(3))
    assert r3["0"] > r2["0"]


def test_common_refinement_transfer_2_to_3_does_not_assume_nesting(report):
    item = report["non_nested_2_to_3"]
    assert item["direct_2_to_3_nested_inclusion"] is False
    assert item["common_n"] == 6
    assert item["commuting_2_to_6_d0_frobenius"] < 1e-10
    assert item["commuting_3_to_6_d0_frobenius"] < 1e-10
    assert item["rank_source_flux"] == 495
    # A nonzero row-space defect is exactly a co-closed counterexample
    # for the common-refinement L2 transfer.
    assert item["relative_frobenius_residual"] > 1e-6


def test_exact_rational_flux_intertwining_certificate(report):
    certs = {item["refinement"]: item for item in report["exact_flux_certificates"]}
    assert certs["1->2"]["coarse_flux_rank_Q"] == 63
    assert certs["1->2"]["stacked_flux_rank_Q"] == 63
    assert certs["1->2"]["exact_rank_excess"] == 0
    assert certs["1->2"]["exact_rowspace_inclusion"] is True
    assert certs["1->3"]["coarse_flux_rank_Q"] == 63
    assert certs["1->3"]["stacked_flux_rank_Q"] > 63
    assert certs["1->3"]["exact_rank_excess"] > 0
    assert certs["1->3"]["exact_rowspace_inclusion"] is False


def test_exact_representative_edge_star_certificate_by_q6_symmetry(report):
    certs = {item["refinement"]: item
             for item in report["exact_representative_edge_star_certificates"]}
    n2 = certs["1->2"]
    n3 = certs["1->3"]
    assert n2["graph_radius"] == 3
    assert n2["coarse_vertex_support_size"] == 62
    assert n2["exact_local_edge_row_inclusion"] is True
    assert n2["rank_excess"] == 0
    assert n3["graph_radius"] == 3
    assert n3["coarse_vertex_support_size"] == 62
    assert n3["exact_local_edge_row_inclusion"] is False
    assert n3["rank_excess"] > 0


def test_exact_midpoint_coefficients_are_a_rational_identity(report):
    item = report["exact_midpoint_row_coefficients"]
    assert item["exact_residual_zero"] is True
    assert item["support_size"] == 62
    assert item["nonzero_coefficient_count"] > 0
    assert item["coefficient_denominators_lcm"] > 0
    assert len(item["coefficients"]) == item["nonzero_coefficient_count"]


def test_exact_edge_star_orbit_sweep_through_refinement_five(report):
    sweep = {item["refinement"]: item
             for item in report["exact_edge_star_refinement_sweep"]}
    assert set(sweep) == {"1->2", "1->3", "1->4", "1->5", "1->6", "1->7", "1->8"}
    expected_orbits = {"1->2": 1, "1->3": 1, "1->4": 2, "1->5": 2, "1->6": 3, "1->7": 3, "1->8": 4}
    for key, item in sweep.items():
        assert len(item["edge_reflection_orbits"]) == expected_orbits[key]
        assert item["face_interior_flux_rows_zero_exactly"] is True
        assert item["coarse_vertex_support_size"] == 62
        for orbit in item["edge_reflection_orbits"]:
            assert orbit["local_flux_rank_Q"] == 62
            assert orbit["augmented_rank_Q"] in (62, 63)
            assert orbit["rank_excess"] in (0, 1)
            assert orbit["exact_inclusion"] == (orbit["rank_excess"] == 0)
            # Exact finite-range arithmetic characterization: only k/n=1/2
            # belongs to the coarse local row space for n=2,...,8.
            k = orbit["edge_coordinate_numerator"]
            n = orbit["edge_coordinate_denominator"]
            assert orbit["exact_inclusion"] == (2 * k == n)
            separator = orbit["separating_vector_certificate"]
            if orbit["exact_inclusion"]:
                assert separator is None
            else:
                assert separator["field"] == "Q"
                assert separator["vector_dimension"] == 192
                assert separator["B_local_z_exactly_zero"] is True
                assert separator["A_row_dot_z_nonzero"] is True
                assert int(separator["A_row_dot_z"]) != 0
                assert separator["universal_candidate"] is True
                assert separator["pairing_formula_verified"] == "6*(n-2*k)"
                assert int(separator["A_row_dot_z"]) == 6 * (n - 2 * k)
                entries = separator["primitive_integer_vector_nonzero_entries"]
                assert entries == [[0, -1], [5, 1], [10, -1], [112, 1]]
                entries = separator["primitive_integer_vector_nonzero_entries"]
                assert entries
                assert all(isinstance(index, int) and isinstance(value, int)
                           for index, value in entries)
