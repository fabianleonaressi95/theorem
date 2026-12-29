# 39 — Q6 A/B: exact rational endpoint pencil assembly

**Status: implementation committed; exact assembly run pending.**

## Purpose

The numerical crossing bracket for the first continued degree-1 branch is
\([0.689475,0.68955]\). Its endpoints are rational:
\[
\varepsilon_L=\frac{27579}{40000},\qquad
\varepsilon_R=\frac{13791}{20000}.
\]
The ambient metric is
\[
H(\varepsilon)=\operatorname{diag}(1+\varepsilon,1-\varepsilon,1,1).
\]

This audit constructs, over exact rational arithmetic, the degree-1 Gram
matrix \(G_1(\varepsilon)\) and symmetric stiffness matrix
\[
K_1=G_1D_0G_0^{-1}D_0^TG_1+D_1^TG_2D_1
\]
for both A and B at both endpoints. It checks every local Gram block by
Sylvester's criterion, verifies exact symmetry and rationality, and records
SHA-256 fingerprints of the assembled matrices.

## What this establishes

If the workflow passes, the endpoint pencils are exact rational objects and
their assembly is reproducible. This removes floating-point ambiguity from
the matrix construction itself.

## What it does not establish

This is not yet an inertia certificate for \(K_1-\mu G_1\), does not prove
the ordering of the first positive generalized eigenvalues, and does not
prove a crossing or its uniqueness. In particular, a sign change in a
floating-point eigenvalue difference is not upgraded merely by assembling
the matrices exactly.

The next proof obligation is an exact inertia count (or a rigorous interval
eigenvalue enclosure) at rational endpoints, followed by a certified
separation/derivative argument throughout the interval. Until those steps
pass, existence and uniqueness remain **OPEN**.
