import numpy as np
import pytest

from src.psu_antitwin_q6_hexagram_charge import (
    audit_hexagram_two_sheet,
    charge_intertwiner_residual,
    hexagram_data,
    two_sheet_operators,
)


def test_exact_hexagram_and_two_sheet_audit():
    report = audit_hexagram_two_sheet()
    assert report["all_checks_passed"], report["checks"]
    assert report["dimensions"]["two_sheet_states"] == 128


def test_projector_partition_and_49_mixed_states():
    d = hexagram_data()
    assert [int(np.trace(d[k])) for k in ("P_K", "P_1", "P_2", "P_M")] == [1, 7, 7, 49]
    assert np.array_equal(
        d["P_K"] + d["P_1"] + d["P_2"] + d["P_M"], np.eye(64, dtype=int)
    )


def test_trigram_exchange_operator_parities():
    d = hexagram_data()
    T = d["T_hex"]
    assert np.array_equal(T @ np.diag(d["Q_total"]) @ T.T, np.diag(d["Q_total"]))
    assert np.array_equal(T @ np.diag(d["Q_delta"]) @ T.T, -np.diag(d["Q_delta"]))
    assert np.array_equal(T @ np.diag(d["Q_cross"]) @ T.T, np.diag(d["Q_cross"]))
    assert np.array_equal(T @ d["Q_sector"] @ T.T, -d["Q_sector"])


def test_sheet_exchange_is_not_trigram_exchange():
    d = hexagram_data()
    ops = two_sheet_operators()
    J = ops["J_sheet"]
    Qs = ops["Q_sheet_unit"]
    assert np.array_equal(J @ Qs @ J.T, -Qs)
    assert not np.array_equal(J, np.kron(d["T_hex"], np.eye(2, dtype=int)))


def test_interface_intertwiner_selection_rule():
    Qp = np.diag([0, 1, 2])
    Qm = np.diag([0, 1, 2])
    W = np.eye(3)
    assert np.array_equal(charge_intertwiner_residual(Qp, Qm, W), np.zeros((3, 3)))
    W_bad = np.roll(np.eye(3), 1, axis=0)
    assert np.linalg.norm(charge_intertwiner_residual(Qp, Qm, W_bad)) > 0


def test_interface_intertwiner_shape_validation():
    with pytest.raises(ValueError, match="map"):
        charge_intertwiner_residual(np.eye(2), np.eye(3), np.eye(2))
