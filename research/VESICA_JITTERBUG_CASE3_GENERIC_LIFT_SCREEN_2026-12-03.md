# Generic Case-3 configurations: graph/incidence screening

**Date:** 3 December 2026  
**Baseline:** PR #756 head `fdbffa845400854b2ac2922300b77e6fb78cb988`  
**Status:** necessary-condition scan; no new static mechanical lift claimed.

## Motivation

The second-order obstruction in #756 is local to one special static candidate. The next search must avoid overgeneralizing it. Stachel's Case-3 quotient has an explicit two-parameter spherical graph family `configuration(theta_C, theta_D)`. We therefore sample that family before attempting a new panel/DAP lift.

## What the scan checks

For each sampled parameter pair, the audit:

1. constructs the six unit normals from the exact spherical four-bar parametrization;
2. verifies the seven quotient-bar dot products against (1/3);
3. computes the (7\times12) spherical graph Jacobian and requires rank 7;
4. expands the quotient back to eight labelled panels and twelve physical DAP joints;
5. assembles the (24\times44) panel-plane incidence matrix and requires row rank 24;
6. records the minimum pairwise angular separation among the six quotient normals, rejecting accidental normal coincidences.

The default scan is a deterministic (5\times5) grid. The workflow also runs a (5\times5) scan through the same command-line entry point.

## What it does not check

The scan does **not** solve the 24 quadratic constraints
[
\|x_{e_i}-x_{e_j}\|^2=1
]
for the three pairs of physical joints on each of the eight panels. Consequently it does not certify any static panel realization, DAP body poses, nonlinear closure, or second-order behavior. A generic graph point is not automatically a realizable rigid-panel mechanism.

## Decision gate

Only samples passing the graph and incidence screen are candidates for the next nonlinear feasibility stage. That stage must solve the quadratic metric system over the plane-incidence affine nullspace, preserve all twelve physical joints (including quotient multiplicities), and then reconstruct all twenty body poses and twenty-four revolute connections. The second-order test from #756 is applicable only after those gates pass.

## Epistemic conclusion

The #756 obstruction remains valid only at its reconstructed special candidate and under its stated ideal rigid-sector model. This scan is designed to find other *candidate parameter points*; it does not weaken or generalize that obstruction. A positive screen result is evidence only of graph-level regularity and a full-row-rank linear incidence assembly.
