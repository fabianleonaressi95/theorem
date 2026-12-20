# T281 — Full commutant and center of the induced H3–Q6 operator

## Objective

For the left regular module,
\[
\operatorname{End}_{H_3}(\mathbb Q[H_3])\cong \mathbb Q[H_3]^{\mathrm{op}},
\qquad \dim_{\mathbb Q}=120.
\]
T281 recovers the convolution coefficients of \(A=T^TD_2^TD_2T\), verifies the full matrix reconstruction, and tests whether those coefficients are constant on conjugacy classes.

## Exact coordinates

Left-regular covariance implies
\[
A_{x,y}=c(x^{-1}y),\qquad c(g)=A_{e,g}.
\]
The identity row gives exact coordinates in the right group algebra. The center consists of class functions; its rational projection is
\[
c_{\mathrm{cen}}(g)=\frac{1}{|C_g|}\sum_{h\in C_g}c(h).
\]
The residual \(c-c_{\mathrm{cen}}\) is the noncentral component.

For \(H_3=A_5\times C_2\), the center has dimension ten, with class sizes \(1,1,12,12,12,12,15,15,20,20\).

## Interpretation boundary

- The full commutant has dimension 120, not three.
- Centrality is tested independently by exact class-function invariance.
- The central projection does not by itself identify a physical filter.
- No coefficients \(1/120\) or \(1/240\) are imposed or claimed as derived.
- The target PSU–Anti-Twin filter remains OPEN pending a defining representation-theoretic or geometric criterion.

## Reproducibility

    python -m audits.t281_h3_q6_full_commutant_center
    python -m unittest tests.test_t281_h3_q6_full_commutant_center -v

## Epistemic ledger

| Claim | Status |
|---|---|
| Left-regular commutant is the right group algebra | PROVED |
| T280 A has an exact right-convolution expansion | EXACT_CERTIFICATE |
| A is central | exact class-function test |
| Central/noncentral decomposition over Q | EXACT_RATIONAL |
| Desired physical filter identified | OPEN |
