from audits.psu_throat_transition import (
    audit, seam_transition, throat_connection, transition_differential_residuals,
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


def test_closed_form_transition_solves_all_throat_matching_equations():
    residuals = transition_differential_residuals(
        1.7, 0.6, 0.31, t=0.4, chi=0.5, phi=0.7
    )
    assert max(residuals.values()) < 1e-8


def test_closed_form_transition_has_the_pin_reflection_at_the_base_point():
    P = seam_transition(1.7, 0.6, 0.31, t=0.0, chi=0.0, phi=0.0)
    expected = ((1.,0.,0.,0.),(0.,-1.,0.,0.),
                (0.,0.,1.,0.),(0.,0.,0.,1.))
    for i in range(4):
        for j in range(4):
            assert abs(P[i][j]-expected[i][j]) < 1e-14


def test_north_south_regularizations_remove_polar_frame_singularity():
    patching = audit()["global_angular_patching"]
    assert patching["north_pole_cartesian_connection_phi_dependence"] < 1e-4
    assert patching["south_pole_cartesian_connection_phi_dependence"] < 1e-4
    assert patching["north_pole_regularized_transport_phi_dependence"] < 1e-4
    assert patching["south_pole_regularized_transport_phi_dependence"] < 1e-4
    assert patching["north_pole_regularized_spin_transport_phi_dependence"] < 1e-4
    assert patching["south_pole_regularized_spin_transport_phi_dependence"] < 1e-4


def test_north_south_overlap_cocycle_matches_the_seam_transition():
    patching = audit()["global_angular_patching"]
    assert max(patching["seam_transition_overlap_cocycle_errors"].values()) < 1e-12
    assert max(patching["Pin_seam_overlap_cocycle_errors"].values()) < 1e-12
    assert patching["Pin_seam_lift_2pi_periodicity_error"] < 1e-12
    assert patching["north_regularized_Spin_2pi_periodicity_error"] < 1e-12
    assert patching["south_regularized_Spin_2pi_periodicity_error"] < 1e-12
    assert patching["SO3_overlap_identity_at_2pi_error"] < 1e-12


def test_spin_lifts_have_consistent_two_pi_monodromy():
    patching = audit()["global_angular_patching"]
    assert patching["Spin_N_chart_2pi_is_minus_identity_error"] < 1e-12
    assert patching["Spin_S_chart_2pi_is_minus_identity_error"] < 1e-12
    assert patching["Spin_overlap_2pi_is_plus_identity_error"] < 1e-12
    assert patching["Pin_reflection_overlap_commutator_error"] < 1e-12
