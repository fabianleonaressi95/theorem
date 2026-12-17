# Flat-connection boundary compatibility audit

## Question

Before interpreting the curved split, determine whether the independent graph
rough operator reproduces the weighted cubical Hodge operator when the SO(3)
connection is flat. In this control the plaquette curvature action vanishes,
so any remaining difference cannot be blamed on curvature.

## Method

For each requested non-periodic refinement, construct independently:

- the weighted degree-one Hodge Laplacian from the cochain coboundaries and
  diagonal primal/dual-volume Hodge star;
- the transported graph rough energy already used in the discrete split;
- the plaquette-log curvature action, as a numerical zero control.

Compare the Hodge and rough operators in the symmetric mass representation.
Partition edge degrees of freedom into boundary and interior classes. The
four disjoint residual blocks (boundary/boundary, interior/interior, and the
two mixed blocks) give an exact Frobenius norm-square decomposition of the
finite matrix residual.

## Interpretation rules

- A nonzero residual with zero curvature is a flat compatibility failure.
- Dominant boundary blocks point to the boundary domain/adjoint convention.
- A substantial interior/interior block indicates a bulk stencil or metric
  mismatch as well; it must not be described as a boundary-only problem.
- The diagnostic must not be used to tune one operator to cancel the other.

## Epistemic status

The matrix construction and block partition are exact finite-dimensional
operations under the declared conventions. Residual magnitudes and their
localization are **NUMERIC**. A compatible discrete connection Laplacian,
boundary domain, and Weitzenboeck identity remain **OPEN**. No continuum
operator convergence, Lorentzian, Spin(1,3), or TEGR claim follows.
