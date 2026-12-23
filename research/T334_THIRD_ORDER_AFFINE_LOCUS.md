# T334 — Exact affine locus of third-order-compatible accelerations

**Epistemic status: EXACT_AFFINE_THIRD_ORDER_COMPATIBILITY_LOCUS**, conditional on the ideal endpoint hinge model of T329–T333.

## Question

T333 found two independent linear equations in the nine parameters of the complete second-order acceleration family. T334 checks the full affine solution locus, rather than reporting only that the Gröbner ideal is proper.

## Method

- Reconstruct the exact endpoint Jacobian and the T332 real internal direction ([1:1:1]).
- Recompute the complete nine-parameter affine family solving the second-order equations.
- Recompute all third-order projected hinge equations over (mathbb Q).
- Extract the exact linear system from its Gröbner basis, compare coefficient and augmented ranks, and verify a full affine parametrization by substitution.

## Interpretation

A rank-two consistent system in nine acceleration parameters gives a seven-dimensional affine locus of accelerations satisfying the projected third-order equations.

This is still only a necessary finite-order compatibility statement. It does not establish fourth-order compatibility, convergence of a formal series, nonlinear integrability, or a finite path from (M_T) to (M_O).
