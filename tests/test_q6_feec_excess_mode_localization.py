import numpy as np

from scripts.audit_q6_feec_excess_mode_localization import excess_mode_localization


def test_q6_feec_excess_is_psd_and_resolved_by_coarse_triplets():
    result = excess_mode_localization(n_values=(2, 3, 4))
    assert len(result["rows"]) == 3
    for row in result["rows"]:
        assert np.isfinite(row["total_excess_trace_on_coarse_low6"])
        assert row["total_excess_trace_on_coarse_low6"] > 0.0
        assert row["excess_gram_min_eigenvalue"] >= -1e-8
        assert len(row["triplet_blocks"]) == 2
        for block in row["triplet_blocks"]:
            assert len(block["excess_block_eigenvalues"]) == 3
            assert np.all(np.isfinite(block["excess_block_eigenvalues"]))
        assert np.isfinite(row["inter_triplet_coupling_relative"])
        assert 0.0 <= row["inter_triplet_coupling_relative"] <= 1.0 + 1e-8
