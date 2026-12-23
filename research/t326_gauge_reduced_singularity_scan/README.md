# T326 — Gauge-reduced singular-stratum reconnaissance

## Question

T325 established that the known physical tetrahedral branch \(M_T\) does not
directly splice to \(M_O\) inside its signed-trace parameter interval. T326
asks a narrower next question: do the known \(M_O\) and \(M_T\) branches
already exhibit a local singularity that could signal a branch-switching
stratum?

## Method

The frozen T323 model has 120 pose coordinates and 120 scalar constraints.
Six null directions are the global \(SE(3)\) action. At each sampled pose,
T326 forms the finite-difference Jacobian \(J\), constructs the six-column
global gauge matrix \(G\), computes an orthonormal basis \(Q\) for
\(G^\perp\), and studies \(JQ\).

The scan uses 11 points on \(M_T\), including one-sided interior samples near
\(r=0\) and the octahedral endpoint \(r=1/2\). The exact endpoint is excluded
because the labelled interior pose constructor degenerates there; its fourfold
incidence is handled separately by the exact T325 endpoint audit, and 7 points on \(M_O\).
The rank threshold is relative, \(10^{-8}\) times the largest singular
value. Constraint residuals and gauge annihilation residuals are recorded.

## Result interpretation

A reduced rank of 113 with nullity 1 is the expected local signature at the
sampled regular mechanism points: the six rigid motions have been removed,
leaving one non-rigid infinitesimal mechanism direction.

If the audit passes, it means **no rank drop was detected at these sampled
points**. It does not establish that the full families are everywhere smooth,
does not search arbitrary points of the full \(F^{-1}(0)\), and does not
prove or disprove global component connectivity. A genuine singular-stratum
search would require a constrained solve away from the known parameterized
families, with a verified corrector and independent residual checks.

## Reproducibility

```sh
python scripts/audits/t326_gauge_reduced_singularity_scan.py
```

**Epistemic status:** NUMERIC_GAUGE_REDUCED_JACOBIAN_SCAN_ON_KNOWN_FAMILIES;
NO_RANK_DROP_DETECTED_ON_SAMPLED_POINTS;
GLOBAL_SINGULAR_STRATA_AND_COMPONENT_CONNECTIVITY_OPEN.
