# Q6 metric source-lift existence

Date: 2026-12-05

Script: `scripts/audit_q6_metric_source_lift.py`

Tests: `tests/test_q6_metric_source_lift.py`

Report: `results/json/q6_metric_source_lift_2026-12-05.json`

## Exact solvability criterion

Let
[
\delta_{0,f}=M_{0,f}^{-1}d_{0,f}^{T}M_{1,f},
\qquad
\delta_{0,c}=M_{0,c}^{-1}d_{0,c}^{T}M_{1,c}.
]
For a connected fine 1-skeleton and positive-definite mass matrices, the
equation
[
\delta_{0,f}P_1'=J\delta_{0,c}
]
is solvable exactly when
[
\mathbf 1_f^TM_{0,f}J\delta_{0,c}=0.
]
This follows because the range of the weighted codifferential is the
(M_{0,f})-orthogonal complement of constants.

## Canonical source prolongation

For nested Q1 inclusions, choose (J=I_0), the nodal Q1 inclusion.
The exact mass conservation identity
[
\mathbf 1_f^TM_{0,f}I_0=\mathbf 1_c^TM_{0,c}
]
implies
[
\mathbf 1_f^TM_{0,f}I_0\delta_{0,c}
=\mathbf 1_c^Td_{0,c}^TM_{1,c}=0.
]
Thus the compatibility condition holds.

## Constructive exact lift

Set (X=M_{1,f}P_1'). It suffices to solve
[
d_{0,f}^TX=M_{0,f}I_0\delta_{0,c}.
]
Every column on the right has zero sum. A spanning-tree right inverse of
(d_{0,f}^T) constructs (X) over (mathbb Q), and positive definiteness
of (M_{1,f}) gives (P_1'=M_{1,f}^{-1}X).

The audit constructs and checks this incidence equation exactly for Q6
refinements (1\to1), (1\to2), and (1\to3). Matrix entries are
rationalized from the builder's Q1/Whitney rational coefficients and
validated before exact arithmetic. The tree-flow certificate verifies the
full equation, not merely the mean-zero condition.

## Epistemic boundary

**Certified:** finite-dimensional existence of a metric source lift for
the tested Q6 nested refinements; exact mass conservation; exact source
mean-zero; exact spanning-tree flux lift.

**Not certified:** that (P_1') is a Whitney inclusion, commutes with
(d_0) or (d_1), preserves traces, is an isometry, or is a canonical
geometric transfer beyond the chosen minimum/tree construction. The
edge-regularity criterion (H=0\iff r=2\land\text{edge-regular})
remains a conjecture and is logically separate from this existence result.
