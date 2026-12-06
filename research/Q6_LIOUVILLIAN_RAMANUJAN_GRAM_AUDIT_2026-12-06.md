# Exact Gram audit: Liouvillian deformation of Ramanujan sums

**Scope:** the positive spectrum of the repository's stored Q6 square 2-skeleton, with an exact finite arithmetic test of the deformed Ramanujan family.

## 1. Definition

For an integer Laplace eigenvalue \(\lambda\geq0\), define
\[
c_q^{(\lambda)}(n)
=\sum_{\substack{d\mid q\\d\mid n}}
\mu(q/d)d^{1-\lambda}.
\]
At \(\lambda=0\), this is exactly the classical Ramanujan sum. For \(\lambda>0\), it is a new arithmetic deformation obtained by replacing the scale factor \(d\) with \(dH_d\) on an eigenvector of \(\Delta\), since \(H_d=d^{-\Delta}\).

The stored Q6 square 2-skeleton has positive Hodge eigenvalues
\[
\lambda\in\{2,4,6,8,10,12\}.
\]
The degree-two harmonic sector has eigenvalue zero; it is treated by the classical \(\lambda=0\) formula here. This convention is distinct from the separate zeta–heat operator, where the multiplier at zero was explicitly set to zero.

## 2. Exact mean and Gram formulas

The density of the simultaneous divisibility conditions \(d\mid n\) and \(e\mid n\) is \(1/\operatorname{lcm}(d,e)\). Therefore
\[
M(c_q^{(\lambda)})
=\sum_{d\mid q}\mu(q/d)d^{-\lambda},
\]
and
\[
\boxed{
M(c_r^{(\lambda)}c_s^{(\lambda)})
=\sum_{\substack{d\mid r\\e\mid s}}
\frac{\mu(r/d)\mu(s/e)d^{1-\lambda}e^{1-\lambda}}
{\operatorname{lcm}(d,e)}.
}
\]
For integral \(\lambda\), all entries are rational. The implementation uses Python Fraction, so the reported entries are exact and do not depend on floating-point sampling or a finite empirical mean.

At \(\lambda=0\), the formula recovers the classical identity
\[
M(c_rc_s)=\varphi(r)\delta_{rs}.
\]
The audit checks this for every pair \(1\leq r,s\leq12\).

## 3. Exact obstruction to orthogonality, including after centering

Set \(t=2^{1-\lambda}\). Directly,
\[
c_2^{(\lambda)}(n)=-1+t\,\mathbf1_{2\mid n},
\qquad
c_4^{(\lambda)}(n)=-t\,\mathbf1_{2\mid n}
+t^2\,\mathbf1_{4\mid n}.
\]
Using the exact densities \(M(\mathbf1_{2\mid n})=1/2\), \(M(\mathbf1_{4\mid n})=1/4\), and
\(M(\mathbf1_{2\mid n}\mathbf1_{4\mid n})=1/4\), we obtain
\[
\boxed{
M\!\left[
(c_2^{(\lambda)}-M(c_2^{(\lambda)}))
(c_4^{(\lambda)}-M(c_4^{(\lambda)}))
\right]
=\frac{t^2(t-2)}8.
}
\]
This is zero at \(\lambda=0\), but strictly negative for every \(\lambda>0\), because \(0<t<1\). Thus subtracting the means does **not** restore Murty's orthogonality.

For the first positive Q6 eigenvalue \(\lambda=2\), \(t=1/2\), and the exact centered Gram entry is
\[
-\frac{3}{64}.
\]
The raw mean and raw Gram entries at this eigenvalue are
\[
M(c_2^{(2)})=-\frac34,\quad
M(c_4^{(2)})=-\frac3{16},\quad
M(c_2^{(2)}c_4^{(2)})=\frac3{32}.
\]

## 4. Interpretation

**PROVED:** the deformed family is not orthogonal under the classical arithmetic mean, and simple centering does not repair that failure. This is an exact algebraic obstruction, not a numerical observation.

**OPEN:** whether there exists a natural positive weight, modified mean, or spectral normalization yielding an orthogonal family. Such a structure must be constructed and proved; it cannot be assumed from the classical Ramanujan theory.

**Not claimed:** that the Q6 complex produces the Möbius function, that the deformation has a prime-counting interpretation, or that it gives a physical prediction.

## 5. Reproduction

Run:

    python audits/q6_ramanujan_liouvillian_gram.py
    python -m pytest tests/test_q6_mobius_zeta_heat.py -q

The audit uses exact rational arithmetic and reports the Gram and centered-Gram off-diagonal maxima for \(q\leq12\), separately for \(\lambda=0,2,4,6,8,10,12\).
