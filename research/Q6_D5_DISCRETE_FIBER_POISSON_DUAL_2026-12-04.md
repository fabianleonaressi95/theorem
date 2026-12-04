# Q6→D5 discrete fiber: exact Poisson-dual formulation

**Status: exact reformulation; numerical evaluation still open.**  
Date: 2026-12-04  
Baseline: merged Q6 Maxwell kernel (#813) and exact block-Schur audit (#827).

## 1. The object that must be evaluated

Let

- (C\in\mathbb Z^{129\times192}) be the fundamental-cycle matrix, with rows a basis of \(\ker_{\mathbb Z}D_0^T\);
- (P\in\mathbb Q^{129\times5}\) be the five-mode map;
- (P_{\rm int}\) be the column-wise denominator-cleared integer map;
- (B\in\mathbb Z^{124\times129}\) be a saturated row basis of \(\ker_{\mathbb Z}(P_{\rm int}^T)\);
- (L=BC\in\mathbb Z^{124\times192}\), whose rows generate the edge-flux fiber lattice;
- (x=a_0^TC\in\mathbb Z^{192}\) be one representative of the chosen quotient fiber.

For \(\beta>0\), the exact character-expansion fiber weight (normalized by the vacuum single-link factor) is

\[
W_\beta(x)=\sum_{z\in\mathbb Z^{124}}
\prod_{e=1}^{192}
\frac{I_{|(a_0+B^Tz)^TC|_e}(\beta)}{I_0(\beta)}
=\sum_{\ell\in\Lambda}\prod_e\frac{I_{|x_e+\ell_e|}(\beta)}{I_0(\beta)},
\qquad \Lambda=\operatorname{row}_{\mathbb Z}(L).
\]

This is the discrete sum. It is not the continuous Gaussian fiber integral from the Schur complement.

## 2. Exact Fourier / Poisson-dual identity

Define the annihilator subtorus

\[
H_\Lambda=\{\theta\in(\mathbb R/\mathbb Z)^{192}:
L\theta=0\pmod{\mathbb Z^{124}}\}.
\]

The lattice \(\Lambda\) is primitive in \(\mathbb Z^{192}\): the graph cycle lattice \(\ker_{\mathbb Z}D_0^T\) is primitive, and \(\ker_{\mathbb Z}P_{\rm int}^T\) is saturated in the cycle coordinates. Thus \(H_\Lambda\) is a connected 68-torus. Let \(d\mu_H\) be its normalized Haar measure.

For every integer representative \(x\), character orthogonality gives

\[
\boxed{
W_\beta(x)=
\int_{H_\Lambda}
e^{-2\pi i\langle\theta,x\rangle}
\left[
\frac{e^{\beta\cos(2\pi\theta_1)}}{I_0(\beta)}
\cdots
\frac{e^{\beta\cos(2\pi\theta_{192})}}{I_0(\beta)}
\right]d\mu_H(\theta).
}
\]

Proof: the Fourier series
\[
\sum_{n\in\mathbb Z}\frac{I_{|n|}(\beta)}{I_0(\beta)}
e^{2\pi i n t}=\frac{e^{\beta\cos(2\pi t)}}{I_0(\beta)}
\]
is absolutely convergent. Expand the product, integrate termwise, and use
\(\int_H e^{2\pi i\langle\theta,n-x\rangle}d\mu_H=1\)
iff \(n-x\in\Lambda\), and zero otherwise. The surviving terms are exactly the discrete fiber sum. Absolute convergence justifies termwise integration.

Because \(\Lambda\) is primitive, choose a saturated integer basis
\(T\in\mathbb Z^{192\times68}\) of \(\ker_{\mathbb Z}L\). Then \(\theta=T\phi\pmod1\), with \(\phi\in\mathbb T^{68}\), parametrizes \(H_\Lambda\) once, and

\[
W_\beta(x)=\int_{[0,1]^{68}}
e^{-2\pi i\phi^TT^Tx}
\prod_{e=1}^{192}
\frac{e^{\beta\cos(2\pi(T\phi)_e)}}{I_0(\beta)}
\,d^{68}\phi.
\]

This is an exact 68-dimensional dual integral, not a Gaussian approximation. It trades a rank-124 lattice sum for integration over its 68-dimensional annihilator torus.

## 3. Exact probabilistic representation

Let \(X_1,\ldots,X_{192}\) be independent Skellam variables
\[
X_e=N_e^+-N_e^-,
\qquad N_e^+,N_e^-\overset{\rm iid}{\sim}\operatorname{Poisson}(\beta/2).
\]
Their mass function is
\(\Pr(X_e=n)=e^{-\beta}I_{|n|}(\beta)\).
Consequently,

\[
\boxed{
W_\beta(x)=
\left(\frac{e^\beta}{I_0(\beta)}\right)^{192}
\Pr\{X-x\in\Lambda\}.
}
\]

This is an exact identity and gives a probabilistic interpretation of the quotient weight. It does **not** make naive Monte Carlo practical: the lattice-membership event may be rare. Any estimator must report effective sample size and a confidence interval, and must not confuse a zero-hit run with a zero fiber weight.

## 4. What this enables computationally

1. Compute a saturated basis \(T\) of \(\ker_{\mathbb Z}L\) with exact Smith/Hermite normal form and verify \(LT=0\), rank 68, and saturation.
2. Parameterize the 68-torus using \(T\). Verify invariance under changing the integer basis of \(\ker L\).
3. Evaluate the dual integral using deterministic lattice rules / sparse grids or randomized QMC with independent scrambles. The integrand is periodic analytic, but its effective dimension and oscillation must be measured, not assumed.
4. Produce a certified truncation or quadrature error. A finite Fourier cutoff \(N\) has one-link uniform tail bounded by \(2\sum_{n>N}I_n(\beta)/I_0(\beta)\); propagate this bound through the 192-factor product before reporting a certified interval.
5. Cross-check at small toy lattices where direct fiber enumeration is feasible, and compare direct sum, dual integral, and the Skellam event identity.
6. Only after these checks attempt the Q6 numerical integral. The exact 124D discrete sum remains unevaluated until a controlled numerical interval is produced.

## 5. Epistemic ledger

| Statement | Status |
|---|---|
| Integer fiber is a rank-124 saturated lattice | Exact from the existing HNF/kernel construction |
| Fiber lattice \(\Lambda=\operatorname{row}_{\mathbb Z}(BC)\) is primitive in \(\mathbb Z^{192}\) | Exact, using primitivity of graph cycle lattice and saturated kernel |
| 68D annihilator-torus identity | Exact theorem, proof above |
| Skellam probability identity | Exact theorem |
| Actual Q6 value of \(W_\beta(x)\) at useful \(\beta\) | Open |
| Certified quadrature / QMC error for Q6 | Open |
| Replacement of discrete weight by Gaussian Schur integral | Not justified without a controlled limit |
| Physical coupling, \(\alpha\), Wyler/Pellis normalization | Open; no target constant is inserted |

## 6. Important scope

This construction is still on the original cubical Q6 2-skeleton: 64 vertices, 192 edges, 240 square faces, cycle rank 129, and \(\beta_1=0\). It does not import the three harmonic modes from the distinct 256-edge D4-orbit complex. Nor does it establish a 3+1D continuum limit.
