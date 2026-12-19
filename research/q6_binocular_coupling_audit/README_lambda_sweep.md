# Q6 binocular coupling: parameter-dependent spectrum

This supplement studies H_lambda = L_hamming(Q6) + lambda P_eq for lambda >= 0.

## Structural results
- P_eq is an orthogonal coordinate projector of rank 8, supported on l=r,
  including (0,0).
- The eye-swap involution decomposes R^64 into dimensions 36 (even) and
  28 (odd).
- P_eq annihilates every swap-odd vector, since such a vector vanishes on
  fixed points of the swap.
- Consequently the complete swap-odd spectrum is independent of lambda.
- Since P_eq is positive semidefinite, the ordered eigenvalues of H_lambda
  are nondecreasing in lambda by the Courant-Fischer min-max principle.
- H_lambda is positive definite for lambda > 0: the kernel of the connected
  cube Laplacian consists of constants, and the diagonal penalty is nonzero
  on constants.

## Numerical scope
The JSON records full, swap-even, and swap-odd eigenvalue multiplicities at
lambda = 0, 0.1, 0.25, 0.5, 1, 2, 4, 8, 16. Multiplicities are grouped after
rounding eigenvalues to 8 decimal places. This is a sampled numerical sweep,
not a complete algebraic classification of crossings or degeneracies.

Run:
    python -m pip install numpy
    python q6_binocular_coupling_lambda_sweep.py
    python -m unittest -v

No perceptual claims, Panum calibration, Vieth-Muller map, Cartan holonomy,
or Weitzenbock curvature are asserted.
