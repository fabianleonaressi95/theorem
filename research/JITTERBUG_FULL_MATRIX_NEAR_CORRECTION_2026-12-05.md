# Jitterbug full-matrix near-pair correction audit

**Status:** reproducible numerical comparison; no continuum-convergence or passivity theorem.

## Purpose

The near-pair kernel has now been extended from adaptive segment quadrature to a Duffy treatment of interior nonparallel minima and an analytic one-parameter reduction for endpoint and parallel-ridge cases. The next question is not whether one isolated segment pair changes, but how the optional correction changes the complete moving nine-loop inductance matrix.

The audit in `audits/jitterbug_full_matrix_near_correction.py` runs each joint source/receiver refinement level twice:

1. baseline regularized midpoint mutual-pair quadrature;
2. the same model with `accurate_near_mutual_quadrature=True`.

It compares the entire frame-by-frame (9\times9) matrix sequence, and separately the source-self, source-receiver and receiver-receiver blocks. It also records the smallest eigenvalue over frames, reciprocity residuals and the discrete circuit energy-balance residual.

## Reproduction

```bash
python -m unittest tests.test_jitterbug_full_matrix_near_correction -v
python audits/jitterbug_full_matrix_near_correction.py --ds 0.24
```

The dedicated GitHub Actions workflow stores the JSON audit as an artifact.

## Interpretation rules

- A nonzero correction norm shows that the opt-in mutual near-pair treatment changes the assembled matrix at that finite discretization.
- Decreasing error against the finest tested level is evidence about the tested refinement sequence only. The finest level is not an exact solution.
- A nonnegative sampled minimum eigenvalue is a finite-case numerical check, not a proof that every admissible configuration gives a positive-semidefinite inductance matrix.
- Matrix reciprocity follows from symmetric assembly; it does not imply passivity.
- The near-pair option does not change self-quadrature. This audit therefore isolates the mutual near-pair correction rather than claiming a complete quadrature error budget.
- The adaptive order-to-order convergence criterion is not a rigorous a-posteriori error bound.
- The regularized filament model still omits finite conductor cross-section, leads, crossovers, material-derived resistance, actuator dynamics and experimental calibration.

The result must remain labelled **NUMERICALLY VERIFIED** for the reported finite runs. It must not be promoted to an exact certificate, a general theorem, or experimental validation.
