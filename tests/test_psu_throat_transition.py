from audits.psu_throat_transition import (
    audit, throat_connection,
)


def test_outward_frame_transition_is_a_spatial_reflection():
    result = audit()
    assert result["physical_frame_transition_det"] == -1.0
    assert result["physical_frame_transition_square_error"] < 1e-14
    assert result["pin_plus_generator_square"] == 1
    assert max(result["pin_twisted_adjoint_vector_image_errors"].values()) < 1e-14


def test_constant_reflection_does_not_match_the_two_reference_connections():
    result = audit()
    residuals = result["connection_mismatch_max_abs_by_coordinate"]
    assert residuals["chi"] > 0
    assert residuals["phi"] > 0
    assert residuals["t"] > 0


def test_nonconstant_transition_must_satisfy_gauge_differential_equation():
    result = audit()
    derivative = result["initial_gauge_derivative_max_abs_by_coordinate"]
    assert derivative["chi"] > 0
    assert derivative["phi"] > 0
    assert derivative["t"] > 0


def test_throat_coefficients_are_finite_in_admissible_domain():
    _, _, coeff = throat_connection(1.7, 0.6, 0.5, 0.31)
    assert all(abs(v) < float("inf") for v in coeff.values())


def test_boundary_connections_are_lorentz_algebra_valued():
    A, B, _ = throat_connection(1.7, 0.6, 0.5, 0.31)
    for connection in (A, B):
        for matrix in connection.values():
            for i in range(4):
                assert abs(matrix[i][i]) < 1e-14
                for j in range(4):
                    assert abs(matrix[i][j] + matrix[j][i]) < 1e-14
