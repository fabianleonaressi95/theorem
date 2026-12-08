import numpy as np

from src.q6_sheet_defect_v4 import decompose_v4, run_v4_defect_decomposition


def test_v4_projectors_reconstruct_arbitrary_label_function():
    rng = np.random.default_rng(20261208)
    x = rng.normal(size=(7, 64))
    parts = decompose_v4(x)
    rebuilt = sum(parts.values())
    assert np.allclose(rebuilt, x, atol=1e-14)


def test_v4_projectors_are_orthogonal():
    rng = np.random.default_rng(42)
    x = rng.normal(size=(64,))
    parts = list(decompose_v4(x).values())
    for i in range(len(parts)):
        for j in range(i):
            assert abs(float(parts[i] @ parts[j])) < 1e-12


def test_constant_label_function_is_purely_trivial():
    parts = decompose_v4(np.ones(64))
    assert np.allclose(parts["trivial_++"], 1.0)
    for name in ("C_odd_T_even_+-", "C_even_T_odd_-+", "C_odd_T_odd_--"):
        assert np.allclose(parts[name], 0.0)


def test_small_cutoff_decomposition_parseval_and_balance():
    report = run_v4_defect_decomposition(bounds=(1, 2), window=1.0,
                                         coupling=0.1, chunk_size=128)
    assert len(report["results"]) == 2
    for row in report["results"]:
        assert row["parseval_energy_identity_residual"] < 1e-9
        assert row["exact_total_sheet_count_balance"] is True
