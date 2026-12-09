import numpy as np

from src.rgs_q6_d5_replica_exchange import replica_exchange_ti


def test_replica_exchange_uses_requested_minimum_trajectory_and_reports_motion():
    edge_map = np.array([[1, 0], [0, 1], [1, 1]], dtype=int)
    report = replica_exchange_ti(
        edge_map, 0.8, replicas=3, chains=2, sweeps=12, burnin=4,
        step_size=0.05, leapfrog_steps=2, trajectory_length=0.5,
        seed=17, ladder_power=1.0,
    )
    execution = report["execution"]
    assert execution["leapfrog_steps_requested"] == 2
    assert execution["leapfrog_steps_effective"] == 10
    assert np.isclose(execution["trajectory_length_effective"], 0.5)
    diagnostics = report["diagnostics"]
    for key in (
        "mean_metric_displacement",
        "mean_absolute_action_jump",
        "mean_absolute_energy_error",
    ):
        assert np.isfinite(diagnostics[key])
        assert diagnostics[key] >= 0
    for row in report["beta_grid"]:
        assert np.isfinite(row["mean_metric_displacement_per_local_update"])
        assert np.isfinite(row["mean_absolute_action_jump_per_local_update"])
        assert np.isfinite(row["mean_absolute_energy_error_per_local_update"])


def test_replica_exchange_rejects_nonpositive_trajectory_length():
    edge_map = np.array([[1, 0], [0, 1]], dtype=int)
    try:
        replica_exchange_ti(
            edge_map, 1.0, replicas=2, chains=2, sweeps=4, burnin=1,
            trajectory_length=0,
        )
    except ValueError:
        pass
    else:
        raise AssertionError("nonpositive trajectory_length must be rejected")
