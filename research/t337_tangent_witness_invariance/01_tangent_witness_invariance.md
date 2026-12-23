# T337 — Tangent-space test for the frozen T335 witness

## Aim

T336 established that the two T335 hinge points do not share a rigid body.
The next sharper question is local: at a regular sampled configuration of
the full T323 constraint system, does the differential of their distance
annihilate every infinitesimal motion allowed by the linearized constraints?

## Construction

At each of seven M_O samples (t=1/8,ldots,7/8), the audit:

1. evaluates the same frozen T323 map (F:SE(3)^{20}\to\mathbb R^{120});
2. computes its (120\times120) central finite-difference Jacobian (J);
3. computes the central finite-difference gradient (\nabla d) of the
   distance between the two panel-carried hinge points selected by T335;
4. projects (\nabla d) onto the numerical right kernel of (J).

The projection norm is
[
\|P_{\ker J}\nabla d\|.
]
Because the scalar is invariant under global rigid motions, the six global
SE(3) gauge directions should contribute zero. A nonzero projected
differential indicates a first-order allowed motion changing the scalar at
that sampled point. A near-zero value supports only infinitesimal constancy
at that point.

## Reproducibility

```sh
python scripts/audits/t337_tangent_witness_invariance.py
```

The workflow records constraint residuals, numerical ranks, singular-value
scales, witness values, and normalized kernel projections for all samples.

## Epistemic boundary

- **NUMERIC:** finite-difference Jacobians and scalar differentials at seven
  points on the M_O branch.
- **Not proved:** exact rank, integrability of a tangent direction, constancy
  on a neighborhood, or behavior on every component/stratum of
  (F^{-1}(0)).
- **OPEN:** exact algebraic or certified numerical continuation on the full
  constraint variety, including singular strata and possible paths between
  M_O and M_T.

This is a diagnostic of the full linearized constraint system, not a
claim that T335 already gives a global obstruction.
