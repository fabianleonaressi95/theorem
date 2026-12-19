# Operator-domain correction for the Pellis GSR candidate framework

**Scope:** mathematical clarification to §10.3 of `PELLIS_GSR_ISSUE_1483_AUDIT.md`. This is a new independent operator-domain addendum, not a change to Pellis's source equations and not a physical derivation of the fine-structure constant.

## 1. Hilbert-space definition

Let \\(\mathcal H=\ell^2(\mathbb N)\\), with its standard orthonormal basis \\(e_n\\), and let \\(\varphi=(1+\sqrt5)/2>1\\). Define
\\[
K_\varphi c=(\varphi^n c_n)_{n\ge1}
\\]
on the domain
\\[
D(K_\varphi)=\left\{c\in\ell^2(\mathbb N):
\sum_{n\ge1}\varphi^{2n}|c_n|^2<\infty\right\}.
\\]
This domain is essential: the diagonal sequence \\(\varphi^n\\) is unbounded, so \\(K_\varphi\\) is not an everywhere-defined bounded operator on \\(\ell^2\\).

The operator is densely defined (it contains all finite-support sequences), positive, and self-adjoint. This follows from the standard diagonal-operator criterion: a real diagonal multiplication operator on \\(\ell^2\\), with its maximal square-summability domain, is self-adjoint. Its spectrum is the closure of \\(\{\varphi^n:n\ge1\}\\), hence the discrete set \\(\{\varphi^n:n\ge1\}\\) with no finite accumulation point; it is unbounded above.

## 2. Operator domain versus quadratic-form domain

The positive square root is
\\[
K_\varphi^{1/2}c=(\varphi^{n/2}c_n)_{n\ge1},
\\]
with domain
\\[
D(K_\varphi^{1/2})=
\left\{c\in\ell^2:
\sum_{n\ge1}\varphi^n|c_n|^2<\infty\right\}.
\\]
The associated closed quadratic form is
\\[
q_\varphi[c]=\|K_\varphi^{1/2}c\|^2
=\sum_{n\ge1}\varphi^n|c_n|^2,
\qquad c\in D(K_\varphi^{1/2}).
\\]
Thus \\(D(K_\varphi)\\subsetneq D(K_\varphi^{1/2})\\) in general. The quadratic-form value \\(q_\varphi[c]\\) is defined on the form domain; the literal Hilbert-space operator expectation \\(\langle c,K_\varphi c\rangle\\) requires \\(c\in D(K_\varphi)\\). This distinction must not be suppressed.

For example, the sequence \\(c_n=C\varphi^{-n}\\), with \\(C\\) chosen to normalize it in \\(\ell^2\\), belongs to the form domain because \\(\sum_n\varphi^{-n}<\infty\\), but it does not belong to the operator domain because \\(\sum_n 1=\infty\\). This is an exact distinction, not a numerical cutoff effect.

## 3. Relation to the source operator

The source operator \\(R_\varphi=\operatorname{diag}(\varphi^{-n})\\) is bounded, positive, injective, and has dense range. Its inverse is the unbounded self-adjoint operator above, with
\\[
D(R_\varphi^{-1})=\operatorname{Ran}(R_\varphi)
=D(K_\varphi).
\\]
The source's normalized expectation for \\(R_\varphi\\) remains bounded by \\(\varphi^{-1}\\); taking the inverse operator changes the observable and does not repair the source's claimed expectation.

## 4. Consequence for the proposed value 137.036

A value greater than one can occur as the quadratic-form value \\(q_\varphi[c]\\) for suitable normalized states in the form domain. This is only an existence statement. It supplies neither a preferred state nor a prediction of 137.036. Selecting \\(c\\) by imposing that value would be a fit and is excluded.

**Classification:** operator definition and domain — **PROVED**; existence of states with large form values — **PROVED**; independent state-selection law — **OPEN**; physical derivation of \\(\alpha^{-1}\\) — **OPEN**.

## 5. Reproducible checks

The accompanying module `audits/pellis_gsr_operator_domains.py` provides finite partial-sum diagnostics only. Its tests demonstrate the strict difference between the two domain conditions on the example sequence; finite partial sums do not, by themselves, certify membership in an infinite-series domain.
