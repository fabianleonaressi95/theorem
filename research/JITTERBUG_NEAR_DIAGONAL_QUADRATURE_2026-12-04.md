# Jitterbug near-diagonal segment quadrature kernel

**Status:** isolated numerical kernel; not yet wired into nine-loop matrix assembly.

## Motivation

The merged midpoint-quadrature refinement audit found substantial drift in source and receiver self-inductance. This module isolates the segment-pair integral before changing production matrix assembly.

## Method

For a straight segment paired with the same geometric segment, the regularized double integral is evaluated in closed form:

\[
I_{ii}=2\left[L\,\operatorname{asinh}(L/a)-\left(\sqrt{L^2+a^2}-a\right)\right].
\]

Here L is segment length and a is the independent regularization radius. Reversing one segment orientation reverses the sign.

For distinct segments, tensor-product composite Gauss-Legendre quadrature is used. The number of equal panels is doubled until successive estimates satisfy the declared absolute/relative tolerance. Failure to reach tolerance by the maximum panel count raises an error.

The returned scalar omits the electromagnetic prefactor mu0/(4*pi).

## Scope

- Segment-pair kernel only; it does not yet replace the midpoint sum in the nine-loop solver.
- Successive-grid agreement is an a-posteriori stopping test, not a rigorous error bound.
- The regularization remains a numerical kernel parameter, not a physical conductor cross-section.
- Unit tests do not establish continuum convergence or matrix passivity.

## Reproduction

Run: python -m unittest tests.test_jitterbug_near_diagonal_quadrature -v
