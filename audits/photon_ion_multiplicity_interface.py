"""Evidence-gated interface between the D6 multiplicity qubit and photon-ion hardware.

This module deliberately does not pretend the 2026 aircraft experiment implements
a coherent qubit memory. The reported experiment measures a dark/bright
repopulation event. Candidate C^2 carriers are listed as hypotheses only.
"""
from __future__ import annotations
import json
import numpy as np

def transmission_from_loss(loss_db: float) -> float:
    loss_db=float(loss_db)
    if not np.isfinite(loss_db) or loss_db<0: raise ValueError("loss must be finite and nonnegative")
    return 10.0**(-loss_db/10.0)

def qubit_process_requirements() -> dict:
    return {
      "input_dimension":2,
      "output_dimension":2,
      "minimum_process_tomography_inputs":4,
      "minimum_independent_measurement_bases_for_output_qubit":3,
      "required_controls":["vacuum/background","source off","polarization basis sweep","frequency detuning sweep","ion state preparation sweep"],
      "required_metrics":["process matrix chi","state/process fidelity","trace-preservation residual","complete-positivity eigenvalues","leakage probability","coherence visibility"],
      "warning":"A binary bright/dark population response is not a reconstructed qubit channel."
    }

def candidate_carriers() -> list[dict]:
    return [
      {"candidate":"ion Zeeman subspace","status":"HYPOTHESIS_ONLY",
       "rationale":"174Yb+ has electronic angular-momentum sublevels; a selected pair could define C^2.",
       "missing":"coherent preparation, phase-controlled rotations, state-selective readout and a demonstrated two-state optical interface"},
      {"candidate":"two optical polarization modes","status":"NOT_PRESERVED_AS_QUBIT_IN_REPORTED_CHAIN",
       "rationale":"The apparatus actively de-rotates polarization and uses a q-plate to prepare a radial LG10 mode.",
       "missing":"two orthogonal polarization inputs with calibrated, coherent output analysis after the full link and ion interface"},
      {"candidate":"two spatial modes","status":"HYPOTHESIS_ONLY",
       "rationale":"The optical field has spatial-mode degrees of freedom before mode matching.",
       "missing":"a pair of orthogonal modes both coupled coherently and distinguishably to the ion"}
    ]

def run_audit() -> dict:
    eta=transmission_from_loss(55.0)
    return {
      "audit":"photon-ion-multiplicity-interface-v0.1",
      "status":"PASS",
      "epistemic_status":"EVIDENCE_GAP_AUDIT_NOT_EXPERIMENTAL_FIT",
      "reported_link_loss_db":55.0,
      "nominal_power_transmission":eta,
      "nominal_inverse_loss_factor":1.0/eta,
      "observed_ion_interface":"prepare metastable D3/2 dark state; 935 nm absorption repumps toward S1/2 bright state; 369.5 nm fluorescence readout",
      "coherent_qubit_memory_demonstrated":False,
      "candidate_multiplicity_carriers":candidate_carriers(),
      "qubit_process_requirements":qubit_process_requirements(),
      "decision":"Do not identify the added C^2 multiplicity with the demonstrated ion readout. Treat ion-Zeeman, polarization, and spatial-mode encodings as distinct experimental proposals requiring coherent process tomography.",
      "q6_64_state_encoding":"OPEN"
    }

if __name__=="__main__":
    print(json.dumps(run_audit(),indent=2,sort_keys=True))
