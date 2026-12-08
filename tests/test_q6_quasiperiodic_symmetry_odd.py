import numpy as np

from src.q6_quasiperiodic_symmetry_odd import (
    audit_q6_symmetries, complement, swap_trigrams, symmetry_orbits,
    run_symmetry_odd_channel,
)


def test_complement_and_trigram_swap_are_involutions():
    for v in range(64):
        assert complement(complement(v)) == v
        assert swap_trigrams(swap_trigrams(v)) == v


def test_v4_orbits_partition_all_64_labels():
    orbits = symmetry_orbits()
    flat = [v for orbit in orbits for v in orbit]
    assert sorted(flat) == list(range(64))
    assert len(set(flat)) == 64
    assert all(len(orbit) in (1, 2, 4) for orbit in orbits)


def test_observable_transformation_laws():
    audit = audit_q6_symmetries()
    assert audit["all_symmetry_checks_pass"] is True


def test_fine_grid_odd_channel_run_smoke():
    result = run_symmetry_odd_channel(bounds=(1, 2), window_halfwidth=1.0,
                                      coupling=0.1, kmax=2.0, grid_size=5)
    assert result["parameters"]["wavevector_count"] == 125
    assert result["symmetry_audit"]["all_symmetry_checks_pass"] is True
    assert len(result["results"]) == 2
    assert result["results"][1]["odd_even_diagnostics"]["l1_site_multiplicity_difference"] >= 0
