# Flat-connection boundary compatibility audit — three refinement levels

## Question

The initial K1/K2 diagnostic found a large flat-connection mismatch dominated
by boundary degrees of freedom, but the interior block was nonzero at K2.
This extension adds K3 to increase the interior sample substantially.

## Method

For each non-periodic refinement n=1,2,3, independently assemble the
weighted degree-one cubical Hodge operator and the transported graph rough
operator with a flat SO(3) connection. The plaquette curvature action is
computed as a zero control.

Classify an oriented edge as interior only if every transverse fixed
coordinate lies strictly between 0 and n. This gives 0, 12, and 576 interior
edges at K1, K2, and K3 respectively. Split the Hodge-minus-rough residual
into boundary/boundary, interior/interior, and the two mixed blocks.

The report includes the squared-Frobenius contribution of each block. These
are norm-square fractions, not entry-count fractions.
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
- Boundary dominance is evidence for a boundary-domain mismatch, but does
  not excuse a nonzero interior block.
- A persistent interior contribution as n increases indicates that the
  rough stencil or metric convention also needs revision.
- Do not tune the rough operator by subtracting the residual.

## Reproduction

Run:
`python -m pytest -q tests/test_q6_flat_boundary_audit.py`

The CI workflow emits the complete JSON report for all three levels.

## Epistemic status

Finite-dimensional construction and block partition are exact under the
declared conventions. Residual magnitudes, fractions, and their refinement
behaviour are **NUMERIC**. A compatible rough operator, boundary domain, and
discrete Weitzenboeck identity remain **OPEN**. No continuum operator
convergence, Lorentzian, Spin(1,3), or TEGR claim follows.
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


## Bulk-normalized diagnostic (follow-up)

The K2/K3 interior residual must not be normalized by the global Hodge norm,
because the global matrix is dominated by boundary degrees of freedom. The
report therefore also extracts the interior principal blocks of the Hodge
and rough operators and reports

`interior_relative_residual = ||(H-R)_{II}||_F / max(||H_{II}||_F,1)`.

This is a like-for-like bulk comparison. It is undefined (`null`) at K1,
which has no interior edge degrees of freedom. The added fields are
`interior_hodge_fro`, `interior_rough_fro`,
`interior_relative_residual`, and `interior_dof_count`.

This remains a finite-matrix NUMERIC diagnostic. Even a decreasing
bulk-normalized residual over K2/K3 would not by itself establish strong
resolvent, operator-norm, Mosco, or spectral convergence. The interior
principal block also does not impose a continuum boundary condition; it is
only a diagnostic restriction of the already assembled matrices.


## Classification correction — strict bulk interior

The first audit classified an edge as interior when its five transverse
coordinates were interior, but did not check whether either endpoint touched
the boundary in the edge direction. That criterion included normal edges
whose endpoint lies on a boundary face. It therefore overstated the bulk
sample (12 edges at K2 and 576 at K3).

The corrected criterion requires **both endpoints** of an edge to lie in the
open cube `(0,1)^6). In integer mesh coordinates this is
`0 < p[k] < n and 0 < q[k] < n` for every coordinate k. The expected
strict-interior counts are 0, 0, and 192 edges for K1, K2, and K3.

Consequently, the earlier K2/K3 interior fractions and normalized residuals
must not be interpreted as strict-bulk measurements. The corrected CI report
supersedes those values. This remains a NUMERIC diagnostic; at these three
levels only K3 has any strictly interior edge degrees of freedom.
