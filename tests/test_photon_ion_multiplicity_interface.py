import numpy as np
from audits.photon_ion_multiplicity_interface import transmission_from_loss,run_audit,qubit_process_requirements,candidate_carriers

def test_55_db_power_transmission():
    assert np.isclose(transmission_from_loss(55.0),10**(-5.5))

def test_binary_readout_not_claimed_as_qubit_memory():
    r=run_audit()
    assert r["coherent_qubit_memory_demonstrated"] is False
    assert "process tomography" in r["decision"]

def test_three_candidate_carriers_remain_hypotheses_or_unpreserved():
    c=candidate_carriers()
    assert len(c)==3
    assert all(x["status"]!="EXPERIMENTALLY_DEMONSTRATED" for x in c)

def test_process_tomography_requirements():
    q=qubit_process_requirements()
    assert q["input_dimension"]==2
    assert q["minimum_process_tomography_inputs"]==4
    assert len(q["required_metrics"])>=5
