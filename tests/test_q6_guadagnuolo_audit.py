import numpy as np

from src.q6_guadagnuolo_audit import (
    anisotropic_bochner_sheaf_example,
    anisotropic_gremban_walk_audit,
    bochner_forman_q6_audit,
    cheeger_frustration_audit,
    harmonic_morphism_audit,
    random_partition_conformality_residual,
    random_partition_conformality_audit,
    train_q6_sheaf_mpnn_conviction_audit,
)
from src.q6_sheaf_vision import q6_edges
from src.q6_vector_sheaf import Q6VectorSheaf


def test_bochner_forman_on_flat_vs_curved_q6_vector_sheaf():
    rng = np.random.default_rng(2610)
    flat = Q6VectorSheaf.constant(rank=3)
    res_flat_0 = bochner_forman_q6_audit(flat, degree=0)
    res_flat_1 = bochner_forman_q6_audit(flat, degree=1)
    assert res_flat_0["kernel_dim"] == 3
    assert res_flat_0["reconstruction_error_fro"] < 1e-12
    assert res_flat_1["forman_min_eig"] >= 2.0 - 1e-10
    assert res_flat_1["bochner_min_eig"] >= -1e-11

    transports = {
        (u, v): np.linalg.qr(rng.normal(size=(2, 2)))[0]
        for u, v, _ in q6_edges()
    }
    curved = Q6VectorSheaf.from_edge_transports(transports, rank=2)
    res_curved_0 = bochner_forman_q6_audit(curved, degree=0)
    res_curved_1 = bochner_forman_q6_audit(curved, degree=1)
    assert res_curved_0["kernel_dim"] == 0
    assert res_curved_1["forman_min_eig"] < -1.0
    assert res_curved_1["bochner_min_eig"] >= -1e-11
    assert res_curved_1["reconstruction_error_fro"] < 1e-10


def test_q6_hypercube_projections_are_exact_harmonic_morphisms():
    for k in range(1, 6):
        res = harmonic_morphism_audit(tuple(range(k)))
        assert res["map"] == f"Q6 -> Q{k}"
        assert res["weak_homomorphism"] is True
        assert res["horizontally_conformal"] is True
        assert res["constant_exit_multiplicity"] == 1
        assert res["rw_laplacian_intertwining_fro"] < 1e-12
        assert res["time_rescaling_factor"] == k / 6.0

    for axes in [(3, 4, 5), (0, 2, 4)]:
        res = harmonic_morphism_audit(axes)
        assert res["horizontally_conformal"] is True
        assert res["rw_laplacian_intertwining_fro"] < 1e-12

    neg = random_partition_conformality_audit()
    assert neg["mean_exit_count_variance_including_zeros"] > 0.1
    assert neg["nonconformal_vertices"] > 0
    assert neg["nonadjacent_image_edges"] > 0
    assert neg["horizontally_conformal"] is False
    assert random_partition_conformality_residual() == neg["mean_exit_count_variance_including_zeros"]


def test_cheeger_frustration_and_gremban_walk_on_q6():
    rng = np.random.default_rng(26101)
    flat = Q6VectorSheaf.constant(rank=2)
    ch_flat = cheeger_frustration_audit(flat)
    assert ch_flat["spectrum_in_0_2"] is True
    assert ch_flat["rayleigh_bound_satisfied"] is True
    assert ch_flat["lambda_min_normalized_B"] < 1e-10

    transports = {
        (u, v): np.linalg.qr(rng.normal(size=(2, 2)))[0]
        for u, v, _ in q6_edges()
    }
    curved = Q6VectorSheaf.from_edge_transports(transports, rank=2)
    ch_curved = cheeger_frustration_audit(curved)
    assert ch_curved["spectrum_in_0_2"] is True
    assert ch_curved["rayleigh_bound_satisfied"] is True
    assert ch_curved["lambda_min_normalized_B"] > 0.05

    walk = anisotropic_gremban_walk_audit(curved, n_steps=30)
    assert walk["is_isotropic_Dv"] is True
    assert walk["max_transition_prob_sum_error"] < 1e-13
    assert walk["max_orientation_norm_drift"] < 1e-13
    assert walk["isotropic_expectation_match_error"] < 1e-13

    # Genuinely anisotropic GL(2) sheaf (D_v not proportional to I_2)
    aniso = anisotropic_bochner_sheaf_example()
    walk_aniso = anisotropic_gremban_walk_audit(aniso, n_steps=30)
    assert walk_aniso["is_isotropic_Dv"] is False
    assert walk_aniso["max_transition_prob_sum_error"] < 1e-13
    assert walk_aniso["max_orientation_norm_drift"] < 1e-13


def test_trained_sheaf_mpnn_conviction_score_interventions():
    res = train_q6_sheaf_mpnn_conviction_audit()
    assert res["trained_accuracy"] >= 0.90
    top_inc = res["remove_top_k_conviction"]["loss_increase"]
    rand_inc = res["remove_random_k"]["loss_increase"]
    bot_inc = res["remove_bottom_k_conviction"]["loss_increase"]
    # Removing highest-conviction nodes must degrade the model more than bottom-k
    assert top_inc > bot_inc
    assert top_inc >= rand_inc - 1e-6
