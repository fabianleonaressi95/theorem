"""Regression checks for the C60/Kathara/Q6 transition-map audit.

These tests certify the existing exact homology inputs and the induced
H2 obstruction. They do not fabricate entries for transition matrices.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_c60_q6_bridge import audit


def test_transition_matrix_dimensions_and_chain_complex_inputs():
    result = audit()
    c60 = result["complexes"]["C60"]
    kathara = result["complexes"]["Kathara"]
    q6 = result["complexes"]["Q6"]

    assert c60["cell_counts_C0_C1_C2"] == [60, 90, 32]
    assert kathara["cell_counts_C0_C1_C2"] == [12, 21, 10]
    assert q6["cell_counts_C0_C1_C2"] == [64, 192, 240]

    # P: C60 -> Kathara; R: Kathara -> Q6; T=R o P.
    assert [(12, 60), (21, 90), (10, 32)] == [
        (kathara["cell_counts_C0_C1_C2"][0], c60["cell_counts_C0_C1_C2"][0]),
        (kathara["cell_counts_C0_C1_C2"][1], c60["cell_counts_C0_C1_C2"][1]),
        (kathara["cell_counts_C0_C1_C2"][2], c60["cell_counts_C0_C1_C2"][2]),
    ]
    assert [(64, 12), (192, 21), (240, 10)] == [
        (q6["cell_counts_C0_C1_C2"][0], kathara["cell_counts_C0_C1_C2"][0]),
        (q6["cell_counts_C0_C1_C2"][1], kathara["cell_counts_C0_C1_C2"][1]),
        (q6["cell_counts_C0_C1_C2"][2], kathara["cell_counts_C0_C1_C2"][2]),
    ]
    assert [(64, 60), (192, 90), (240, 32)] == [
        (q6["cell_counts_C0_C1_C2"][0], c60["cell_counts_C0_C1_C2"][0]),
        (q6["cell_counts_C0_C1_C2"][1], c60["cell_counts_C0_C1_C2"][1]),
        (q6["cell_counts_C0_C1_C2"][2], c60["cell_counts_C0_C1_C2"][2]),
    ]
    assert all(x["boundary_squared_zero"] for x in (c60, kathara, q6))


def test_every_c60_to_kathara_chain_map_kills_fundamental_h2_class():
    result = audit()
    assert result["complexes"]["C60"]["betti_numbers"]["beta2"] == 1
    assert result["complexes"]["Kathara"]["betti_numbers"]["beta2"] == 0
    # The induced map H2(C60;Q) -> H2(Kathara;Q) has zero target.
    assert "kills the C60 fundamental class" in result["homological_obstruction"]


def test_direct_c60_to_q6_is_not_ruled_out_by_h2_dimension():
    result = audit()
    assert result["complexes"]["C60"]["betti_numbers"]["beta2"] == 1
    assert result["complexes"]["Q6"]["betti_numbers"]["beta2"] == 111
    # This is intentionally not an existence assertion for a geometric chain map.
