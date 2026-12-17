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
