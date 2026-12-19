# QAT–Q6–PSU: antipodal phase-response robustness controls

**Status:** numerical robustness audit of a finite-dimensional toy model. It is not a derivation of QAT microphysics or a physical PSU model.

## What was tested

The baseline is the unitary magnetic-adjacency model on the 64 vertices and 192 edges of Q6, with the cap observable supported on the 7+7 antipodal cap vertices. The measured quantity is the central-difference cap susceptibility at time t=0.5 unless otherwise stated.

1. **Finite-difference refinement:** epsilon steps 1e-3, 1e-4, 1e-5, 1e-6, at times 0.1, 0.25, 0.5, 1.0.
2. **Initial-state controls:** uniform cap state; antipodally even weighted cap state; uniform state on all 64 vertices; deterministic random real antipodally even state.
3. **Phase-profile controls:** replace transverse parity (-1)^(v1+v2) with (-1)^(v1+v3) and (-1)^(v2+v3). Each profile is antipodally even and preserves exact covariance S H(epsilon) S^-1 = H(-epsilon).

## Numerical findings

At t=0.5, baseline susceptibility converges as follows:

| epsilon | chi_cap |
|---:|---:|
| 1e-3 | 0.0385937853413 |
| 1e-4 | 0.0385938034518 |
| 1e-5 | 0.0385938036324 |
| 1e-6 | 0.0385938036546 |

The relative change from 1e-5 to 1e-6 is approximately 5.75e-10 in this numerical implementation.

For the three transverse profiles, the measured susceptibility at t=0.5, epsilon=1e-5 is approximately 0.03859380363 in all cases. Their Hamiltonian antipodal covariance residuals are exactly zero in floating-point construction.

The response is **not preparation-independent**. At the same time and epsilon:

| Initial state | chi_cap |
|---|---:|
| uniform cap | +0.03859380363 |
| weighted cap | +0.05488509320 |
| uniform on all Q6 | +0.00147000009 |
| deterministic random antipodally even | -0.08924776322 |

Thus oddness under epsilon reversal follows from the symmetry for any antipodally even preparation, but the sign and magnitude of the linear response depend on the preparation. This is a material limitation, not a universal polarization law.

## Epistemic classification

- **EXACT:** Q6 graph, cap observable, and antipodal covariance for the listed phase profiles.
- **NUMERIC:** finite-difference convergence and the reported response values for the listed initial states and profiles.
- **NOT UNIVERSAL:** response magnitude and even its sign vary with the initial state.
- **OPEN:** robustness under a broader phase-family classification, continuum/physical interpretation, and mapping to PSU sheets or QAT microphysics.

No claim is made about irreversible dynamics, photon-electron interaction, gravity, inertia, or a physical qubit.

## Reproduction

    pytest -q tests/test_q6_qat_antipodal_robustness.py
    python scripts/audits/q6_qat_antipodal_robustness.py > q6_qat_antipodal_robustness.json
