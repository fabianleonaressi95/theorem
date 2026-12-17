import numpy as np

from src.q6_discrete_cartan import (
    cartan_bianchi_identities_report, cartan_bianchi_residuals,
    cartan_connection)


def test_cartan_bianchi_residuals_machine_precision():
    res = cartan_bianchi_residuals()
    assert res["n_cubes"] == 160
    assert res["rotation_max"] < 1e-10
    assert res["translation_max"] < 1e-8


def test_cartan_connection_covers_all_directed_edges():
    data = cartan_connection()
    assert len(data["links"]) == 384  # 192 undirected edges, both dirs


def test_report_classification_honest():
    rep = cartan_bianchi_identities_report()
    assert rep["status"] == "NUMERIC_LATTICE_CARTAN_STRUCTURE"
    assert "OPEN" in str(rep["open_items"])
    assert rep["bianchi"]["rotation_max"] < 1e-10
