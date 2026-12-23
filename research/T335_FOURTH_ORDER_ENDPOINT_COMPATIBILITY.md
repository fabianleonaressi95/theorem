# T335 — Exact fourth-order endpoint compatibility

**Epistemic status: PENDING_CI**, conditional on the ideal endpoint hinge model used in T329–T334. The fourth-order ideal has not yet been computed.

## Question

Does the real internal tangent direction \([1:1:1]\), after satisfying the T334 third-order conditions, admit a fourth-order continuation?

## Method

- Reconstruct the exact 120×120 endpoint Jacobian over \(\mathbb Q\).
- Restrict accelerations to the T334 affine 7-plane.
- Solve the complete jerk family from the third-order equations.
- Differentiate all 24 hinge incidences to fourth order and project away the unknown snap with the exact left kernel of the Jacobian.
- Compute the resulting polynomial ideal over \(\mathbb Q\).

## Scope

A unit fourth-order ideal would exclude a fourth-order continuation of this tangent in this idealized endpoint model. A proper ideal establishes only a necessary finite-order compatibility condition. Neither outcome by itself proves convergence of a formal series, nonlinear integrability, or a finite path from \(M_T\) to \(M_O\).
