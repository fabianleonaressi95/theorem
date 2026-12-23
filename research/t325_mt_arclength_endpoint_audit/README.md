# T325 — Arc-length trace of M_T and exact endpoint obstruction

## Objective

T324 places sampled configurations from the physical tetrahedral branch
\(M_T\) in the same frozen \(F^{-1}(0)\subset SE(3)^{20}\) constraint
variety used for \(M_O\). T325 asks what a continuation along the *known*
physical \(M_T\) branch can establish, and where that branch stops being a
candidate for a direct splice to \(M_O\).

## Method

The audit samples 13 points across \([10^{-4},1/2-10^{-4}]\), lifts each
configuration with the T324 body-local alignment, evaluates the same 120
frozen constraints, and records the finite-difference Jacobian rank.
It computes a polygonal arc-length estimate in the product metric
\[
d(X,Y)^2=\sum_{b=1}^{20}
\left(\|p_b-q_b\|^2+
\|\operatorname{Log}(S_bR_b^T)\|^2\right),
\]
using the unit panel side as the length scale. The exact T312 signed-trace
and octahedral endpoint-incidence audits are rerun in the same test.

This is a sampled continuation of the analytically parameterized \(M_T\)
branch. It is **not** a pseudo-arclength corrector for arbitrary points of
\(F^{-1}(0)\), and it does not search for a transverse branch switch.

## What the audit can establish

- sampled lifted poses satisfy the fixed T323 constraints;
- the sampled branch has a finite product-metric polygonal length;
- local Jacobian ranks remain 113 at the tested points;
- the exact signed-trace audit excludes an \(M_O\) intersection inside the
  physical \(M_T\) fraction interval;
- the exact octahedral endpoint audit detects the different plane and DAP
  multiplicities.

## Mathematical consequence

The physical \(M_T\) parameterized subfamily does not itself supply the
desired splice to \(M_O\). If the two families are connected in the full
frozen variety, a connecting path must leave this known physical subfamily
and pass through another stratum. That stratum may be singular, but T325 does
not prove its existence.

## Reproducibility

```sh
python scripts/audits/t325_mt_arclength_endpoint_audit.py
```

**Epistemic status:** NUMERIC_SAMPLED_ARCLENGTH_TRACE_AND_FROZEN_RESIDUALS;
EXACT_SIGNED_TRACE_DOMAIN_OBSTRUCTION; EXACT_ENDPOINT_INCIDENCE_OBSTRUCTION;
GLOBAL_COMPONENT_CONNECTIVITY_OPEN.
