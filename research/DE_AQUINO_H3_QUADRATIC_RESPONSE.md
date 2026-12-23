# De Aquino Eq. (41) and the H3 quadratic filter

**Purpose.** Reconcile two objects already present in the repository:
\[
q(x)=\frac12+\frac{x}{120}+\frac{x^2}{240},\qquad Q=q(L_{H_3}),
\]
and De Aquino's dimensionless momentum response from Eq. (41):
\[
\xi_D=\frac{\Delta p}{m_{i0}c},\qquad
\frac{m_g}{m_{i0}}=3-2\sqrt{1+\xi_D^2}.
\]
This note is not a physical identification. It tests the direct identification, refutes it, and records a mathematically well-posed conditional coupling.

## 1. Exact properties of the H3 polynomial

Complete the square:
\[
q(x)=\frac{x^2+2x+120}{240}
=\frac{(x+1)^2+119}{240}>0\quad (x\in\mathbb R).
\]
Thus q has no real zero. Since the H3 flag-graph Laplacian is positive semidefinite, Q=q(L_H3) is positive definite and invertible.

The 120-vertex H3 flag graph is 3-regular. The existing exact rational construction gives:
\[
\operatorname{tr}L=360,\qquad \operatorname{tr}(L^2)=1440.
\]
Therefore
\[
\operatorname{tr}Q=\frac{120}{2}+\frac{360}{120}+\frac{1440}{240}
=60+3+6=69.
\]
The exact entry audit gives diagonal 23/40, graph-edge entries -1/30, and row sum q(0)=1/2. Consequently Q is positive definite as a self-adjoint operator, but it is **not** entrywise nonnegative and is not a Markov transition kernel. These are different notions of positivity.

## 2. De Aquino Eq. (41): a different scalar response

The source-collated Eq. (41) uses the dimensionless momentum increment xi_D:
\[
r_D(\xi_D)=3-2\sqrt{1+\xi_D^2}.
\]
It is even in xi_D, equals 1 at zero momentum, and decreases strictly as |xi_D| increases. Its zero is exact:
\[
r_D(\xi_D)=0\iff \sqrt{1+\xi_D^2}=\frac32
\iff \xi_D^2=\frac54\iff |\xi_D|=\frac{\sqrt5}{2}.
\]
It becomes negative beyond that threshold.

The direct identification q(x)=r_D(x) is impossible: q has no real zero, while r_D has two; moreover q(0)=1/2 differs from r_D(0)=1. The same obstruction applies to q(xi_D^2): it remains strictly positive and cannot reproduce the sign-changing De Aquino response. This is a **REFUTED direct identification**, not a no-go theorem against every coupled model.

## 3. A conditional operator coupling that preserves the threshold

Let Xi=Xi* be a dimensionless self-adjoint momentum operator on the same finite-dimensional Hilbert space as Q, and define by spectral functional calculus
\[
R_D(\Xi)=3I-2(I+\Xi^2)^{1/2}.
\]
Since Q>0, its positive square root is invertible. Define the candidate dressed response
\[
K_D=Q^{1/2}R_D(\Xi)Q^{1/2}.
\]
This is a **conditional algebraic construction**. By Sylvester's law of inertia, congruence by the invertible Q^(1/2) preserves the numbers of positive, negative, and zero eigenvalues. Hence the H3 filter weights the response but does not shift its inertia-change threshold. In particular, if Xi=xi I, then K_D=r_D(xi)Q, so the sign change remains exactly at |xi|=sqrt(5)/2.

No physical derivation of Xi, its relation to momentum transfer, or this coupling is claimed. In a non-scalar model the spectral distribution of Xi must be independently specified.

## 4. Keep De Aquino's two equations distinct

De Aquino's Eqs. (121)–(124) introduce a separate scalar psi and identify it with the fine-structure constant under the manuscript's gravitational/electromagnetic force-identification assumption. This is not the Eq. (41) mass-response function. The source's Eq. (124) estimate is approximately 1/100, not a precision recovery of 1/137.036. Neither Q nor the conditional K_D derives that coupling.

## 5. Why 120 and 240 appear — and what remains open

- 120 is the number of flags in the H3 Coxeter complex.
- 240 is the number of square 2-faces in the six-dimensional cube Q6.

These are exact counts from two different finite structures. Their use as denominators in q is a normalization already encoded in the H3 audit; the coincidence with the Q6 square count does not yet explain why the same coefficient should couple H3 and Q6. That selection principle remains **OPEN**.

## 6. Status ledger

| Claim | Status |
|---|---|
| q(x)=((x+1)^2+119)/240>0 on the real line | **PROVED** |
| Q=q(L_H3) is positive definite | **PROVED**, since L_H3 is PSD |
| trace Q=69, diagonal 23/40, edge entry -1/30, row sum 1/2 | **EXACT_CERTIFICATE** |
| Direct equality of q and De Aquino's Eq. (41) response | **REFUTED** |
| Q^(1/2) R_D(Xi) Q^(1/2) preserves response inertia | **PROVED CONDITIONALLY** on self-adjoint Xi and common finite-dimensional space |
| Physical derivation of Xi, H3/Q6 coefficient selection, or De Aquino's psi=alpha from Q | **OPEN** |

## References

- F. De Aquino, *Mathematical Foundations of the Relativistic Theory of Quantum Gravity*, arXiv:physics/0212033, Eq. (41) and Eqs. (121)–(124); author-hosted source: https://frandeaquino.pro.br/Kinetic.pdf.
- Repository audit: audits/h3_flag_exact_spectrum.py.
- Repository audit: docs/audits/nardelli_nume_independent_audit_2026-12-06.md, source-collating De Aquino equations and separating xi_D from psi.
