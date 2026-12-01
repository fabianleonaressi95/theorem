# Q6 cubical Hodge spectra and exact spectral products (2026-12-01)

## Status and relation to T102

This note is an exact spectral extension of **T102 — Cubical supersymmetric quantum mechanics, heat supertrace, and the Sakharov boundary**. T102 already establishes the oriented six-cube, its 729 cells, the cubical Hodge complex, the Q6 vertex heat trace, and the McKean–Singer supertrace. This note does not duplicate those claims. It supplies closed degree-wise spectra, exact rational shifted-determinant products, and their finite-dimensional zeta formulation.

All claims below concern the standard Euclidean inner product on the cellular cochain spaces of the single contractible cube [0,1]^6. They do not concern a periodic quotient, a torus, a continuum limit, or a Lorentzian spacetime.

## 1. Cell dimensions and local tensor-product model

The number of p-cells is
\[
N_p=\binom 6p2^{6-p},\qquad
(N_0,\ldots,N_6)=(64,192,240,160,60,12,1).
\]
The total number is 3^6=729.

For one interval, the degree-zero Hodge Laplacian has eigenvalues 0 and 2, each with multiplicity one, while the degree-one Hodge Laplacian has the single eigenvalue 2. The cubical complex is the graded tensor product of six interval complexes. The total Hodge Laplacian is the sum of the six commuting local Laplacians.

Consequently, in degree p, choose p coordinates in degree one (contributing 2 each), and choose j of the remaining 6-p degree-zero coordinates in their eigenvalue-2 state. Thus
\[
\boxed{\lambda_{p,j}=2(p+j),\quad
m_{p,j}=\binom 6p\binom{6-p}{j},
\quad 0\le j\le6-p.}
\]
For p=0,j=0 this gives the unique zero mode. There are no zero modes for p>0.

### Degree-wise spectra

| p | Eigenvalue : multiplicity |
|---:|---|
| 0 | 0:1, 2:6, 4:15, 6:20, 8:15, 10:6, 12:1 |
| 1 | 2:6, 4:30, 6:60, 8:60, 10:30, 12:6 |
| 2 | 4:15, 6:60, 8:90, 10:60, 12:15 |
| 3 | 6:20, 8:60, 10:60, 12:20 |
| 4 | 8:15, 10:30, 12:15 |
| 5 | 10:6, 12:6 |
| 6 | 12:1 |

Each row's multiplicities sum to N_p.

## 2. Heat traces and the supertrace

The exact ordinary heat trace in degree p is
\[
K_p(t)=\operatorname{Tr}(e^{-t\Delta_p})
=\binom 6p e^{-2pt}(1+e^{-2t})^{6-p}.
\]
Therefore
\[
\begin{aligned}
\sum_{p=0}^6(-1)^pK_p(t)
&=\sum_{p=0}^6\binom6p(-e^{-2t})^p
(1+e^{-2t})^{6-p}\\
&=((1+e^{-2t})-e^{-2t})^6=1.
\end{aligned}
\]
This is the finite cubical McKean–Singer identity, consistent with the Euler characteristic of the contractible cube. It is an exact identity for every t>=0, not a floating-point inference.

## 3. Shifted spectral products

For a>=0 define the product over the strictly positive spectrum in degree p:
\[
P_p(a)=\prod_{\lambda\in\operatorname{spec}(\Delta_p),\lambda>0}
\left(1+\frac a\lambda\right)^{m_p(\lambda)}.
\]
At a>0, every factor is greater than one, so P_p(a)>1. At a=0, P_p(0)=1.

At a=2, the exact values are:

| p | P_p(2) |
|---:|---|
| 0 | 875000000 |
| 1 | 109569169580936431884765625 / 729 |
| 2 | 4421511208585463464260101318359375 / 1073741824 |
| 3 | 278218429446951548637196401 / 1099511627776 |
| 4 | 68122318582951682301 / 1000000000000000 |
| 5 | 117649 / 15625 |
| 6 | 7 / 6 |

These are exact rational numbers obtained from the integer eigenvalues and multiplicities.

For every degree,
\[
P_p(a)=\frac{\det{}'(\Delta_p+aI)}{\det{}'\Delta_p},
\]
where the prime means that the zero eigenspace of \Delta_p is omitted. In this cube the only zero mode is in degree zero. The expression is a finite determinant ratio, not a regularized infinite product.

The logarithm also has the positive integral representation
\[
\log P_p(a)=\int_0^\infty\frac{1-e^{-at}}{t}
\left[K_p(t)-b_p\right]dt,
\]
where b_0=1 and b_p=0 for p>0. The integrand is nonnegative for a>0 and strictly positive for t>0.

## 4. Finite spectral zeta functions

Define, for Re(s) where the finite sum is evaluated (indeed for every complex s using positive real eigenvalues),
\[
\zeta_p(s)=\sum_{\lambda>0}m_p(\lambda)\lambda^{-s}
=\binom6p\sum_{\substack{0\le j\le6-p\\p+j>0}}
\binom{6-p}{j}[2(p+j)]^{-s}.
\]
This is a finite Dirichlet sum. Its derivative at zero gives
\[
\det{}'\Delta_p=\exp[-\zeta_p'(0)].
\]
No analytic continuation is needed: the sum is finite. This is a degree-wise finite spectral zeta, not the Riemann zeta function.

## 5. Ranks, Betti numbers, and the graph tree count

For the cubical coboundaries \delta_p:C^p\to C^{p+1}, exactness of the cochain complex of the contractible cube gives
\[
(\operatorname{rank}\delta_0,\ldots,\operatorname{rank}\delta_6)
=(63,129,111,49,11,1,0),
\]
and
\[
(b_0,\ldots,b_6)=(1,0,0,0,0,0,0).
\]
In particular, the graph cycle rank of the 1-skeleton is
\[
192-64+1=129.
\]
The 240 square faces kill these 129 independent graph cycles in the filled cube: this is a statement about the image of the face coboundary/boundary map, not a claim that the graph itself has no cycles.

For the degree-zero Laplacian, the pseudodeterminant is
\[
\det{}'\Delta_0=\prod_{k=1}^6(2k)^{\binom6k}
=2^{109}3^{21}5^6.
\]
Kirchhoff's matrix-tree theorem therefore gives
\[
\tau(Q_6)=\frac{\det{}'\Delta_0}{64}
=2^{103}3^{21}5^6.
\]
This is the spanning-tree count of the Q6 graph.

## 6. Basis invariance

If U_p is an orthogonal change of basis on C^p, then
\[
\Delta_p'=U_p^T\Delta_pU_p.
\]
Thus the spectrum, multiplicities, heat trace, finite spectral zeta, pseudodeterminant, and P_p(a) are unchanged. Reversing orientations of cells is a special case (a diagonal orthogonal change of basis). This is basis invariance for a fixed inner product and fixed cubical operator; it does not assert invariance under changing the metric or changing the cell complex.

## 7. Reproducible exact audit

Run:
\`\`\`bash
python audits/q6_cubical_hodge_spectral_products.py
pytest -q tests/test_q6_cubical_hodge_spectral_products.py
\`\`\`

The audit uses only the Python standard library and exact integer/Fraction arithmetic. It checks all seven spectra, cell dimensions, coboundary ranks, Betti numbers, all seven P_p(2), the exact polynomial expansion of the heat-supertrace binomial identity, and the Kirchhoff factorization.

## 8. Evidence boundary

**PROVED / EXACT FINITE-DIMENSIONAL:** degree-wise spectra; heat-trace formula; supertrace identity; positivity of P_p(a); rational products at a=2; ranks and Betti numbers; Q6 spanning-tree count; orthogonal basis invariance.

**NOT CLAIMED:** a Riemann-zeta identity or a new proof of pi>3; a periodic/toroidal quotient; a continuum heat-kernel expansion; Sakharov-induced gravity; a four-dimensional supersymmetric gauge theory; or a physical RGS–Anti-Twin interpretation. Those require additional operators, geometric data, and independent arguments.
