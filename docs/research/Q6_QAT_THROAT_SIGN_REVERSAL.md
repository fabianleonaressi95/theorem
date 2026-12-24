# Q6 throat response: dense sign-reversal audit

## Question

Does selecting the antipodally even cap-ground state with a positive throat coupling guarantee positive polarization response at all evolution times?

## Method

The preparation Hamiltonian is the same finite-dimensional ansatz used in the cap-ground-state audit:

\\[
H_{\\rm prep}(\\tau)=H_{\\rm cap}
-\\tau(|0\\rangle\\langle63|+|63\\rangle\\langle0|),\\qquad \\tau>0.
\\]

For each positive coupling \\(\\tau\\), the lowest eigenvector is evaluated against the existing linear-response operator \\(K_t\\). The new audit computes the Frechet derivative in the eigenbasis of the unperturbed Q6 Hamiltonian, then independently cross-checks selected values against the established response_operator implementation.

It scans \\(t\\in[0.05,3.6]\\) on a uniform grid and refines each detected sign-changing bracket with Brent's method. The tested throat couplings are \\(0.05,0.1,0.25,0.5,1,2\\).

## Result

The positive-throat ground state is antipodally even throughout the tested set, but its response is not sign-definite in time:
- the response is positive at \\(t=0.5\\) for all six tested couplings;
- the response is negative at \\(t=2\\) for all six tested couplings;
- two zero crossings are resolved in the scan, close to \\(\\pi/2\\) and \\(\\pi\\), with small coupling-dependent shifts.

Thus the throat ansatz selects an even state, not a time-independent positive polarization. This is a stronger counterexample to identifying parity selection with sign selection.

## Epistemic status

- **NUMERIC:** response curves, root locations, and parity residuals for the finite scan.
- **REFUTED WITHIN THIS TOY MODEL:** universal positive response over time, even with positive throat coupling.
- **OPEN:** physical derivation of the throat interaction, PSU-sheet mapping, and QAT microphysics.

This audit does not establish a physical time arrow, irreversibility, gravity, inertia, or a hardware qubit.

## Reproduction

    pytest -q tests/test_q6_qat_throat_sign_reversal.py
    python scripts/audits/q6_qat_throat_sign_reversal.py --output q6_qat_throat_sign_reversal.json
