# QAT–Q6–PSU: antipodal phase-response audit

**Status:** exploratory numerical model; not a derivation of QAT microphysics.

## Scope

This audit studies a 64-dimensional single-particle Hilbert space over the vertices of
the six-cube. It uses a magnetic adjacency Hamiltonian with link phases and measures
the antipodal cap observable. It deliberately does not add the cap observable to the
Hamiltonian.

The caps are W+ = {v: |v| >= 5} and W- = {v: |v| <= 1}, with seven vertices each.
The diagonal observable A_cap is +1 on W+, -1 on W-, and zero on weights 2, 3, 4.
The initial state is the normalized uniform superposition over the fourteen cap
vertices and is invariant under S(v) = v XOR 63.

## Link-phase family

Orient each coordinate edge canonically from the endpoint with bit i=0 to the
endpoint with bit i=1. For a canonical edge in direction i, define

    a(v,v+e_i; epsilon) = epsilon (-1)^(v_1+v_2), if i=0,
                          0,                              otherwise.

The reverse edge has the negative phase. The transverse profile is invariant under
complementing bits 1 and 2. Since the antipodal map reverses every coordinate-edge
orientation, its pullback sends this 1-cochain to its negative:
S* a(epsilon) = -a(epsilon) = a(-epsilon).

For each 0-1 square, the oriented flux is
Phi_01(v) = 2 epsilon (-1)^(v_1+v_2), so the connection is not flat for generic
nonzero epsilon.

## Dynamics and observable

With hbar=J=1, use the Hermitian magnetic adjacency Hamiltonian

    H(epsilon) = -sum_{edges {v,w}} [
        exp(i a_vw) |v><w| + exp(-i a_vw) |w><v|
    ].

The evolution is psi(t) = exp(-i t H(epsilon)) psi(0). Measure

    P(epsilon,t) = <psi(t)|A_cap|psi(t)|,
    chi_cap(t) = dP/depsilon at epsilon=0.

The exact covariance S H(epsilon) S^-1 = H(-epsilon), together with the invariant
initial state, implies P(-epsilon,t) = -P(epsilon,t). This oddness is a symmetry
consequence, not evidence that chi_cap is nonzero. The script estimates chi_cap by
a central finite difference.

## Gauge convention

For D = diag(exp(i alpha_v)), H -> D H D† corresponds to
a_vw -> a_vw + alpha_v - alpha_w. Plaquette flux is gauge invariant.
The code includes a gauge-conjugation regression check.

## Limitations

- This is not a microscopic photon-electron model and does not derive link phases
  from a QAT interaction law.
- It is unitary and does not implement an irreversible arrow of time.
- It does not derive inertia, gravity, or a physical qubit.
- A nonzero response, if observed, is a property of this finite graph model; its
  robustness and physical interpretation require separate work.

## Reproduction

    python scripts/audits/q6_qat_antipodal_phase_response.py
    pytest -q tests/test_q6_qat_antipodal_phase_response.py

The JSON output records parameters, cap counts, antipodal covariance residual,
polarizations, oddness residuals, and finite-difference susceptibility estimates.
