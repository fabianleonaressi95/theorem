# T337 — Fifth-order test on the T335 locus

**Status:** `EXACT_FIFTH_ORDER_POLYNOMIAL_IDEAL`, conditional on the endpoint model T329–T336.

T337 asks whether the full 14-parameter fourth-order T335 locus admits a fifth-order jet in direction `[1:1:1]`.

The audit reconstructs the exact 120×120 Jacobian and 24 hinge constraints over `QQ`, rebuilds the T334–T335 solution locus, solves for snap, and computes the fifth-order left-kernel ideal over all 14 parameters.

**Reading the result:** a unit ideal excludes fifth-order extensions on this affine locus; a proper ideal gives a necessary compatibility locus only. Neither result proves nonlinear integrability, convergence, or a path between `M_T` and `M_O`.

CI PASS certifies execution and internal checks, not a global mechanism theorem.


## Reproducible CI command

The dedicated T337 workflow runs `python -m scripts.audits.t337_full_fifth_order_locus` on pushes to `research/t337-full-fifth-order-locus`. The older T336 workflow is not evidence that this full-locus audit ran.
