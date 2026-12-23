# T338 — Independent M_O branch derivative cross-check

**Epistemic status:** `NUMERIC_INDEPENDENT_BRANCH_DERIVATIVE_CROSSCHECK`. This is not an exact tangent-space theorem and not a global component-separation result.

## Question

T337 found a nonzero projection of the T335 witness-distance gradient onto the numerical kernel of the full T323 Jacobian at six of seven M_O samples. Is that variation independently visible along the explicit M_O configuration curve itself?

## Independent calculation

For each (t\in\{1/8,1/4,3/8,1/2,5/8,3/4,7/8\}), T338:

1. computes the explicit M_O branch tangent using the pose curve;
2. removes its six global (SE(3)) components;
3. differentiates the T335 labelled hinge-point distance directly along the branch, with three centered-difference steps (10^{-3},5\cdot10^{-4},2.5\cdot10^{-4});
4. normalizes the absolute scalar derivative by the norm of the non-rigid branch tangent;
5. compares it with T337's independent projection of the scalar gradient onto the full T323 numerical constraint kernel.

The audit requires rank 113, small constraint residuals, convergence across derivative steps, and agreement of the two normalized differential calculations.

## Interpretation

If CI passes, the calculation supports that the T335 witness distance actually varies along the sampled M_O branch at the six nonsymmetric samples, while its first derivative cancels at the symmetric midpoint. This is stronger than an abstract kernel projection because it evaluates the scalar directly on the known branch.

It still does **not** prove:
- an exact Jacobian/tangent theorem;
- overlap or disjointness of the scalar ranges on M_O and M_T;
- intersection of the two branch images;
- a finite M_T-to-M_O path or connectedness of the full constraint variety.

The correct next global question remains whether the witness ranges separate the two branch families, or whether a different invariant/continuation argument is needed.
