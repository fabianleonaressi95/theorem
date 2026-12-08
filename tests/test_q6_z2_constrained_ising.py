import numpy as np
import pytest

from src.q6_z2_constrained_ising import (
    build_q6_z2_gauge_data,
    cube_bianchi_products,
    gf2_rank,
    ising_energy,
    _edge_flip_delta,
    plaquette_fluxes,
    run_q6_z2_ising,
    z2_gauge_transform,
)


def test_exact_gf2_chain_complex_and_ranks():
    d = build_q6_z2_gauge_data()
    assert d["D1_gf2"].shape == (240, 192)
    assert d["D2_gf2"].shape == (160, 240)
    assert np.all((d["D2_gf2"] @ d["D1_gf2"]) % 2 == 0)
    assert gf2_rank(d["D1_gf2"]) == 129
    assert gf2_rank(d["D2_gf2"]) == 111
    assert d["D1_gf2"].shape[0] - d["rank_D2_gf2"] == d["rank_D1_gf2"]


def test_each_q6_edge_is_incident_to_five_square_faces():
    d = build_q6_z2_gauge_data()
    assert len(d["edge_faces"]) == 192
    assert all(len(fs) == 5 for fs in d["edge_faces"])
    assert len(d["cubes"]) == 160
    assert all(len(boundary) == 6 for boundary in d["cubes"])


def test_link_fluxes_obey_all_cube_bianchi_identities():
    d = build_q6_z2_gauge_data()
    rng = np.random.default_rng(301)
    links = rng.choice(np.array([-1, 1], dtype=np.int8), size=192)
    flux = plaquette_fluxes(links, d)
    assert np.all(cube_bianchi_products(flux, d) == 1)


def test_vertex_gauge_transform_preserves_every_plaquette_flux():
    d = build_q6_z2_gauge_data()
    rng = np.random.default_rng(302)
    links = rng.choice(np.array([-1, 1], dtype=np.int8), size=192)
    gauge = rng.choice(np.array([-1, 1], dtype=np.int8), size=64)
    transformed = z2_gauge_transform(links, gauge, d)
    assert np.array_equal(plaquette_fluxes(links, d),
                          plaquette_fluxes(transformed, d))


def test_single_link_flip_changes_five_fluxes_and_preserves_bianchi():
    d = build_q6_z2_gauge_data()
    links = np.ones(192, dtype=np.int8)
    before = plaquette_fluxes(links, d)
    links[17] *= -1
    after = plaquette_fluxes(links, d)
    assert np.count_nonzero(before != after) == 5
    assert np.all(cube_bianchi_products(after, d) == 1)


def test_ising_energy_matches_direct_definition():
    d = build_q6_z2_gauge_data()
    rng = np.random.default_rng(303)
    links = rng.choice(np.array([-1, 1], dtype=np.int8), size=192)
    w = plaquette_fluxes(links, d)
    direct = -0.7 * np.sum(
        w[d["face_adjacency"][:, 0]] * w[d["face_adjacency"][:, 1]]
    ) - 0.2 * np.sum(w)
    assert ising_energy(w, coupling=0.7, field=0.2, data=d) == pytest.approx(direct)


def test_simulation_is_reproducible_and_preserves_bianchi():
    a = run_q6_z2_ising(sweeps=12, burn_in=3, beta=0.4,
                        coupling=0.8, seed=304)
    b = run_q6_z2_ising(sweeps=12, burn_in=3, beta=0.4,
                        coupling=0.8, seed=304)
    assert a["time_series"] == b["time_series"]
    assert a["diagnostics"]["all_cube_bianchi_constraints_satisfied"]
    assert a["topology"]["independent_face_flux_bits"] == 129
    assert a["counting"]["admissible_face_flux_configurations"] == "2^129"

def test_local_link_flip_energy_delta_matches_full_energy_difference():
    d = build_q6_z2_gauge_data()
    rng = np.random.default_rng(305)
    links = rng.choice(np.array([-1, 1], dtype=np.int8), size=192)
    w = plaquette_fluxes(links, d)
    edge, coupling, field = 41, 0.63, -0.17
    predicted = _edge_flip_delta(w, edge, d, coupling, field)
    updated_links = links.copy()
    updated_links[edge] *= -1
    updated_w = plaquette_fluxes(updated_links, d)
    actual = (ising_energy(updated_w, coupling, field, d)
              - ising_energy(w, coupling, field, d))
    assert predicted == pytest.approx(actual, abs=1e-12)
