# T282 — Rational Wedderburn decomposition of Q[H3]

## Result

For (H_3\cong A_5\times C_2), the rational group algebra has decomposition

\[
\mathbb Q[H_3]\cong
\mathbb Q^2\oplus
M_3(\mathbb Q(\sqrt5))^2\oplus
M_4(\mathbb Q)^2\oplus
M_5(\mathbb Q)^2.
\]

The rational dimensions are respectively (2,36,32,50), summing to (120).
Its center has rational dimension (2+4+2+2=10), agreeing with T281's ten conjugacy classes.

## Why the two 3-dimensional characters do not split over Q

The two degree-three irreducible characters of (A_5) have values
\[
\varphi=\frac{1+\sqrt5}{2},\qquad
\bar\varphi=\frac{1-\sqrt5}{2}
\]
on the two classes of 5-cycles, with the values exchanged between the characters.
They are Galois conjugate. Consequently they form one simple rational component
(M_3(\mathbb Q(\sqrt5))), of rational dimension (3^2[\mathbb Q(\sqrt5):\mathbb Q]=18).
Tensoring with (\mathbb Q[C_2]\cong\mathbb Q\oplus\mathbb Q) duplicates each rational component into the two central-sign sectors.

## Exact audit

The script represents (a+b\sqrt5) as a pair of rational numbers and checks the full weighted character inner-product matrix without floating point. It also checks:
- the degree-square sum (1+9+9+16+25=60) for (A_5);
- the rational Wedderburn dimension (2(1+18+16+25)=120);
- the rational center dimension (2(1+2+1+1)=10);
- compatibility of T281's conjugacy-class sizes with (A_5\times C_2).

## Boundary of the result

This establishes the rational algebra decomposition, not the Fourier image of the specific T280 operator (A=T^TD_2^TD_2T). The matrices (\rho(A)=\sum_g c(g)\rho(g)) still have to be constructed and evaluated in each simple component. No spectral filter, PSU interpretation, or coefficients such as (1/120) or (1/240) are inferred here.

## Reproducibility

    python -m audits.t282_h3_q6_rational_wedderburn
    python -m unittest tests.test_t282_h3_q6_rational_wedderburn -v

## Epistemic ledger

| Claim | Status |
|---|---|
| Rational Wedderburn decomposition | PROVED (standard character-theoretic decomposition; exact audit checks dimensions/orthogonality) |
| Exact character orthogonality in Q(sqrt(5)) | EXACT_CERTIFICATE |
| Agreement with T281 center/class sizes | EXACT_CERTIFICATE if audit passes |
| Fourier blocks of T280's A | OPEN |
| PSU–Anti-Twin filter | OPEN |
