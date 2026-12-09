import math

from audits.aqua_matrix_universe_audit import run_audit


def test_schwarzschild_lapse_identity():
    r = run_audit()
    assert math.isclose(
        r["schwarzschild_lapse_at_x_0p2"],
        r["schwarzschild_inverse_index_at_x_0p2"],
        rel_tol=0.0,
        abs_tol=1e-15,
    )


def test_flexoelectric_contact_charge():
    r = run_audit()
    assert math.isclose(r["flexoelectric_charge_1pct_fC"], 0.161, rel_tol=0.01)


def test_continuous_lightning_ramp_and_table_discrepancy():
    r = run_audit()
    assert math.isclose(r["lightning_charge_at_15min_C"], 16.2, rel_tol=1e-12)
    assert math.isclose(r["lightning_charge_at_3min_C"], 0.648, rel_tol=1e-12)
    assert math.isclose(r["lightning_charge_at_18min_C"], 22.68, rel_tol=1e-12)
    assert 16.7 < r["lightning_flash_time_min"] < 16.8


def test_cmb_selected_input_value_and_internal_census_range():
    r = run_audit()
    assert 2.72 < r["cmb_temperature_selected_inputs_K"] < 2.73
    assert 1.84 < r["cmb_temperature_low_census_K"] < 1.87
    assert 2.20 < r["cmb_temperature_high_census_K"] < 2.23


def test_gravastar_redshift_arithmetic():
    r = run_audit()
    assert math.isclose(r["gravastar_gamma"], 365250.0, rel_tol=1e-14)
    assert 7.4e-12 < r["gravastar_compactness_gap_1_minus_Rs_over_R"] < 7.6e-12
    assert 2.34 < r["350nm_observed_frequency_GHz"] < 2.35
    assert 12.7 < r["350nm_observed_wavelength_cm"] < 12.9
    assert 12.4 < r["76min_internal_time_ms"] < 12.6
