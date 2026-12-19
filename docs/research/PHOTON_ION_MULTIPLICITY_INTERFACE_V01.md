# Photon–Ion Multiplicity Interface v0.1

**Purpose:** decide whether the auxiliary C² factor introduced in the D6 quaternionic extension can be identified with a physical degree of freedom in the aircraft–photon–ion experiment.

**Conclusion:** not on the published evidence. The reported ion interface is a population-sensitive repumping/readout protocol, not a demonstrated coherent qubit memory or qubit-transfer channel.

## 1. What the experiment actually establishes

Huang et al., *Experimental Demonstration of Long-Distance Air-to-Ground Photon-Ion Interaction*, arXiv:2612.18912 (v1, 11 Dec 2026), report a 935 nm narrow-band source on an aircraft, atmospheric transmission, active polarization de-rotation, a polarization-maintaining fiber, q-plate conversion to a radially polarized LG10 doughnut mode, and coupling to a single trapped 174Yb+ ion.

The ion is prepared in metastable ²D₃/₂ (dark). Absorption at 935 nm repumps it toward ²S₁/₂ (bright); fluorescence at 369.5 nm is used to distinguish bright from dark. This is a useful atom–photon interaction demonstration. It is not, by itself, a coherent map from an arbitrary photonic qubit to an arbitrary ionic qubit. The reported measurement is an effectively binary population readout.

The quoted total link loss is approximately 55 dB (reported uncertainty in the preprint: ±4.2 dB). The nominal power-transmission factor at 55 dB is 10⁻⁵·⁵ ≈ 3.16×10⁻⁶. This scalar does not determine the conditional quantum channel or its coherence.

## 2. Candidate physical carriers for the auxiliary C²

Three possibilities should remain separate:

1. **Ion Zeeman subspace.** A selected pair of magnetic sublevels could in principle form a two-dimensional internal space. But the current dark/bright protocol does not demonstrate coherent control, phase preservation, or a two-state optical interface on such a pair.
2. **Photon polarization.** The experiment actively compensates polarization drift and prepares a radial mode using a q-plate. This is not evidence that an arbitrary two-component polarization qubit survives the complete chain and is transferred to the ion.
3. **Optical spatial modes.** The apparatus explicitly performs spatial-mode matching. A pair of orthogonal modes could be investigated, but the reported single target mode is not a demonstrated coherent two-mode encoding.

Thus the most plausible *design hypothesis* for a physical ancilla is a selected ion Zeeman pair, but it is not established by this experiment. Polarization and spatial-mode encodings are alternative proposals, not interchangeable labels for the same C².

## 3. Required experiment to identify C²

A credible identification requires all of the following:

- define two orthogonal input states and their phase convention;
- prepare the corresponding two-dimensional ion subspace;
- demonstrate coherent control of that subspace with at least two noncommuting rotations;
- measure output in at least three complementary bases;
- perform qubit process tomography (four linearly independent input states for a qubit process);
- report the reconstructed process matrix, complete-positivity and trace-preservation checks, state/process fidelity, leakage, and coherence visibility;
- include source-off, vacuum/background, frequency-detuning, and polarization-basis controls;
- compare against the existing population-only dark/bright model.

Only then could the multiplicity factor in the D6 construction be assigned to an experimental degree of freedom. If the intended identification is the ion Zeeman pair, the experiment must show that the optical interface couples coherently to that pair rather than merely changing the total bright/dark population.

## 4. Consequence for the quaternionic D6 model

The mathematical construction remains:
[
\widetilde V_Q=V_Q\otimes\mathbb C^2,\qquad
\Sigma=(I_6\otimes\varepsilon)K,\qquad \Sigma^2=-I.
]
The new C² is presently an abstract multiplicity space. It may be assigned to an ion Zeeman doublet only after the coherent-interface tests above. The observed 935 nm repumping event cannot by itself instantiate the quaternionic antiunitary or validate a Q6 state encoding.

## 5. Reproducibility and epistemic status

The accompanying audit checks the 55 dB conversion and enforces evidence gates. It does not fit experimental data.

- **REPORTED EXPERIMENT:** air-to-ground 935 nm photon–ion interaction with dark/bright fluorescence readout.
- **EXACT CALCULATION:** 55 dB corresponds to nominal power transmission 3.1623×10⁻⁶.
- **OPEN:** physical identification of the auxiliary C².
- **OPEN:** coherent photon-to-ion qubit transfer and process fidelity.
- **OPEN:** encoding of the 64 Q6 states.

Run:
```bash
python -m audits.photon_ion_multiplicity_interface
pytest -q tests/test_photon_ion_multiplicity_interface.py
```

The tests are included but were not executed during authoring.
