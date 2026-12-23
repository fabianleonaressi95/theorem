import numpy as np
import pytest

from scripts.audit_q6_coupling_domain_residence import (
    DOMAIN_FACTORS,
    EDGE_TOL_RAD,
    expanded_params,
    zone_labels,
    partition_metrics,
    trajectory_record,
)
from scripts.audit_q6_coupling_stability import PARAMS


def test_expanded_domains_preserve_midpoints_and_widen_intervals():
    baseline = expanded_params(1.0)
    wide = expanded_params(2.0)
    for name, (lo, hi) in baseline.items():
        wlo, whi = wide[name]
        assert np.isclose((lo + hi) / 2, (wlo + whi) / 2)
        assert wlo <= lo
        assert whi >= hi
        assert whi - wlo >= hi - lo
    assert DOMAIN_FACTORS == (1.0, 1.25, 1.5, 2.0)


@pytest.mark.parametrize("partition", [
    "canonical", "axis_swapped", "polar_octants"
])
def test_each_partition_has_exactly_eight_labels(partition):
    axis = np.linspace(-1.2, 1.2, 33)
    hh, vv = np.meshgrid(axis, axis)
    h, v = hh.ravel(), vv.ravel()
    labels = zone_labels(h, v, partition)
    assert labels.shape == h.shape
    assert set(np.unique(labels)).issubset(set(range(8)))
    assert len(np.unique(labels)) == 8


def test_partition_metrics_preserve_64_state_product():
    t = np.linspace(0.0, 1.0, 101)
    h = np.column_stack([0.3 * np.sin(7*t), 0.35*np.sin(7*t + .1)])
    v = np.column_stack([0.2 * np.cos(5*t), 0.22*np.cos(5*t + .1)])
    for partition in ("canonical", "axis_swapped", "polar_octants"):
        result = partition_metrics(h, v, partition)
        assert result["states_per_eye"] == 8
        assert result["pair_state_count"] == 64
        assert 0.0 <= result["single_eye_rate"] <= 1.0
        assert result["anova_full_histogram"] is not None


def test_trajectory_residence_is_bounded_and_partitioned():
    params = {name: (lo + hi) / 2 for name, (lo, hi) in PARAMS.items()}
    row = trajectory_record(params)
    residence = row["residence"]
    assert residence["tolerance_rad"] == EDGE_TOL_RAD
    assert 0.0 <= residence["left_fraction"] <= 1.0
    assert 0.0 <= residence["right_fraction"] <= 1.0
    assert 0.0 <= residence["union_fraction"] <= 1.0
    assert set(row["partitions"]) == {
        "canonical", "axis_swapped", "polar_octants"
    }
