# Davenport–Heilbronn period 7, Singer–Fano Fourier mode, and the \u221a14 spectral scale

**Date:** 2026-12-25  
**Status:** EXACT_CERTIFICATE for the finite cyclotomic identities below; RESEARCH_BRIDGE for any geometric interpretation.  
**Scope:** continue the period-7 function work without identifying the analytic Dirichlet series, the finite cyclic convolution operator, the Fano incidence matrix, and a Euclidean bipyramid.

## 1. The period-7 Dirichlet series

Balanzario–Sánchez-Ortiz list the unique period-7 Dirichlet series in their classification of periodic Dirichlet series satisfying a Riemann-type functional equation:
\[
f_3(s)=\sum_{n\ge1}\frac{a_n}{n^s},\qquad
(a_1,\ldots,a_7)=(1,-(1+\alpha),-\alpha,\alpha,1+\alpha,-1,0),
\]
with coefficients extended periodically modulo 7 and
\[
\alpha=\frac{1}{2\cos(2\pi/7)}=0.8019377358\ldots,
\qquad \alpha^3+2\alpha^2-\alpha-1=0.
\]
The paper states that this is the only period-7 series in its classification satisfying the specified functional equation, that it has no Euler product, and lists numerical zeros away from \(\Re s=1/2\). These analytic facts are attributed to the cited paper, not reproved by the finite audit here.

Set the residue vector on \(\mathbb Z/7\mathbb Z\) as
\[
(a_0,a_1,\ldots,a_6)=(0,1,-1-\alpha,-\alpha,\alpha,1+\alpha,-1).
\]
It is odd: \(a_{-r}=-a_r\), and its sum is zero.

## 2. Multiplicative-character description

Let 3 be a primitive root modulo 7 and choose the primitive order-6 character \(\chi\) by
\[
\chi(3)=e^{\pi i/3}.
\]
The finite multiplicative-character expansion of the six unit-residue coefficients has only the conjugate pair \(\chi,\bar\chi\) nonzero:
\[
a_r=c\chi(r)+\bar c\,\bar\chi(r),\qquad
c=\frac{1+i t_7}{2},\qquad
t_7=\frac{\sqrt3(2\alpha+1)}{3}.
\]
Consequently, in the half-plane of absolute convergence,
\[
f_3(s)=\frac{1+i t_7}{2}L(s,\chi)
      +\frac{1-i t_7}{2}L(s,\bar\chi).
\]
This is a multiplicative-character expansion. It must not be confused with the additive Fourier transform on \(\mathbb Z/7\mathbb Z\) used below. The finite audit script checks the exact additive/cyclotomic identities; it does not independently reprove the analytic continuation or functional equation.

## 3. Additive Fourier transform: an exact Gauss-scale identity

Let
\[
\zeta=e^{2\pi i/7},\qquad
\widehat a(k)=\sum_{r=0}^{6}a_r\zeta^{-kr}.
\]
Since \(\alpha=(\zeta+\zeta^{-1})^{-1}\), in the cyclotomic field one has
\[
\alpha=-1-\zeta^3-\zeta^4.
\]
Substitution and reduction modulo \(\Phi_7(\zeta)=1+\zeta+\cdots+\zeta^6\) gives the exact identity
\[
\boxed{\widehat a(1)=1+2\zeta+2\zeta^2+2\zeta^4,\qquad
       \widehat a(1)^2=-7.}
\]
Thus \(\widehat a(1)=\pm i\sqrt7\); with the convention above and the positive embedding \(\zeta=e^{2\pi i/7}\), it is \(+i\sqrt7\). Oddness gives \(\widehat a(6)=-i\sqrt7\). This is an exact cyclotomic identity, not a numerical fit.

## 4. Fano incidence and the composite \(\sqrt{14}\) mode

For the cyclic Fano difference set \(D=\{0,1,3\}\), the point-line incidence operator is represented, up to the fixed row/column convention, by
\[
B=I+P+P^3,
\]
where \(P\) is the regular Singer shift. Its Fourier symbol is
\[
b_k=1+\zeta^k+\zeta^{3k}.
\]
The difference-set identity \(BB^*=2I+J\) implies
\[
|b_k|^2=2\quad(k=1,\ldots,6),\qquad b_0=3.
\]
Define the coefficient-convolution operator
\[
A=\sum_{r=0}^{6}a_rP^r.
\]
Both \(A\) and \(B\) are circulant in the same Singer coordinate, so they commute and are simultaneously diagonalized by the additive Fourier transform. On the first nontrivial character,
\[
|\lambda_1(AB)|^2
=|\widehat a(1)|^2|b_1|^2
=7\cdot2=14,
\]
hence
\[
\boxed{|\lambda_1(AB)|=\sqrt{14}.}
\]
This gives an exact spectral occurrence of the same quadratic scale \(\sqrt{14}=\sqrt2\sqrt7\) that appears in the Jessen line of work. It is a statement about the explicitly defined finite cyclic operators \(A\) and \(B\), not yet an isometry, a Euclidean realization, or an intertwiner to Jessen's polyhedron.

## 5. Where \(\pi\) enters—and where it does not

The algebraic field is \(\mathbb Q(\zeta_7)\), with real subfield containing \(\alpha\). The angle \(2\pi/7\) is the chosen complex embedding of the seventh root of unity. Thus \(\pi\) enters the trigonometric/circular realization and the analytic gamma factors, but it is not an intrinsic numerical constant of the finite Fano plane. The exact finite statement is cyclotomic; the metric circle is an embedding.

## 6. Epistemic ledger

- **EXACT_CERTIFICATE:** \(\alpha=-1-\zeta^3-\zeta^4\), \(\widehat a(1)^2=-7\), \(|b_1|^2=2\), and \(|\lambda_1(AB)|^2=14\).
- **LITERATURE_RESULT:** the period-7 functional-equation series, its non-Euler-product status, and the listed off-critical-line zeros, as reported by Balanzario–Sánchez-Ortiz.
- **EXACT_FINITE_CHARACTER_IDENTITY:** the six residue coefficients are supported on one conjugate pair of primitive order-6 characters, with the coefficient \(c\) displayed above.
- **OPEN:** a canonical map from this finite Fourier mode to the Euclidean bipyramid, a Jessen rigidity operator, or the 64-state Q6 complex.
- **NOT CLAIMED:** Singer acts by isometries of the standard Q6 cube; the analytic function \(f_3(s)\) itself is a geometric operator; or \(\sqrt{14}\) alone proves a geometric identification.

## 7. Reproduction

Run:
\[
\texttt{python3 scripts/audits/dh7_singer_fourier_exact.py}
\]
The standard-library audit verifies the cyclotomic identities in \(\mathbb Z[\zeta_7]\) by reducing integer polynomials modulo \(\Phi_7\). It does not numerically locate zeros of \(f_3\) or verify its analytic functional equation.

## Reference

E. P. Balanzario and J. Sánchez-Ortiz, “Zeros of the Davenport–Heilbronn Counterexample,” *Mathematics of Computation* 76 (2007), 2045–2049, especially the classification of period-7 series and the discussion of \(f_3\).
