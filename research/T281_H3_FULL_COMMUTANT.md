# T281 — Full commutant and conjugacy-central projection

## Objective

Continue T280 by identifying the complete commutant of the left regular
representation of (H_3=A_5\times C_2), then decompose the induced
face-energy operator into its central and noncentral parts.

## Algebraic fact

For the left regular representation \(\lambda\) on \(\mathbb Q[H_3]\),
[
\operatorname{End}_{H_3}(\mathbb Q[H_3])
\cong \mathbb Q[H_3]^{\mathrm{op}}.
]
It has dimension 120. Every commuting matrix is uniquely a right
convolution operator. In the group-element basis its entries have the form
\[
A_{x,y}=c_{x^{-1}y}.
]

The audit extracts all 120 coefficients \(c_g=A_{e,g}\) and reconstructs
every matrix entry exactly.

## Center projection

Let \(\mathcal K\) range over conjugacy classes. The conjugacy-central
projection is obtained by averaging coefficients on each class:
\[
c_g^{\mathrm{cen}}=
\frac{1}{|\mathcal K|}\sum_{h\in\mathcal K}c_h,
\qquad g\in\mathcal K.
\]
This gives \(A=A_{\mathrm{cen}}+A_{\mathrm{noncen}}\). The audit checks
the exact decomposition, whether the residual is nonzero, and the rank of
\(\{I,L,L^2,A_{\mathrm{cen}}\}\) modulo the certified prime.

A central element commutes with every element of the group algebra, so its
operator commutes with the selected Cayley Laplacian. This does **not**
automatically imply it is a polynomial of degree at most two in that one
Laplacian.

## Scope and epistemic status

- Identification of the regular commutant with the opposite group algebra:
  **PROVED** (standard regular-representation theorem).
- Extraction and exact reconstruction of the T280 operator: **EXACT_CERTIFICATE**.
- Central/noncentral decomposition: **EXACT_CERTIFICATE**.
- Whether the central projection lies in \(\operatorname{span}_{\mathbb Q}\{I,L,L^2\}\):
  decided by the modular rank certificate.
- Any physical PSU–Anti-Twin interpretation or derivation of 1/120 and 1/240:
  **OPEN**.

## Reproducibility

```bash
python -m audits.t281_h3_q6_full_commutant
python -m unittest tests.test_t281_h3_q6_full_commutant -v
```
