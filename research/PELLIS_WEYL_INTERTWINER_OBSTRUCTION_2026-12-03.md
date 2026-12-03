# Pellis–Weyl bridge: exact spectral obstruction and next construction

**Date:** 2026-12-03  
**Status:** exact algebraic obstruction + research design; no derivation of \(\alpha_{\rm fs}\).

## 1. Fix the tetrahedral transfer operator

Use the reported Pellis transfer matrix
\[
M_T=\begin{pmatrix}
0&0&1\\
1&0&0\\
0&1&1
\end{pmatrix}.
\]
Direct calculation gives
\[
\chi_{M_T}(x)=\det(xI-M_T)=x^3-x^2-1,
\qquad \operatorname{tr}M_T=1,\qquad \det M_T=1.
\]
The polynomial has no rational root (\(p(1)=-1\), \(p(-1)=-3\)); being cubic, it is irreducible over \(\mathbb Q\). Its discriminant is \(-31\). Thus every eigenvalue of \(M_T\) has algebraic degree three over \(\mathbb Q\). The unique real eigenvalue \(\psi>1\) satisfies
\[
\psi^3=\psi^2+1,\qquad \psi\approx 1.465571231876768.
\]
This is the plastic constant, not \(\phi=(1+\sqrt5)/2\).

## 2. A rigorous no-go result for the naive alpha identification

The algebraic Pellis expression reported in the source material is
\[
A_P=360\phi^{-2}-2\phi^{-3}+(3\phi)^{-5}.
\]
Since \(\phi\in\mathbb Q(\sqrt5)\), we have \(A_P\in\mathbb Q(\sqrt5)\), so its algebraic degree over \(\mathbb Q\) is at most two.

**Proposition.** No eigenvalue of \(M_T\) can equal \(A_P\).

**Proof.** Every eigenvalue of \(M_T\) has degree three, because its characteristic polynomial is irreducible over \(\mathbb Q\). Every element of \(\mathbb Q(\sqrt5)\) has degree at most two. The degrees are incompatible. \(\square\)

Consequently, neither \(\psi=A_P\) nor an identification of the Pellis inverse fine-structure expression with a raw eigenvalue of \(M_T\) is possible. This is an exact obstruction, not a numerical mismatch.

It does **not** rule out a more elaborate construction: a spectral determinant, heat-kernel coefficient, regularized trace, ratio of invariants, or a coupled operator could involve both the cubic field \(\mathbb Q(\psi)\) and the quadratic field \(\mathbb Q(\sqrt5)\). Such a construction must be defined independently and proved; it cannot be inferred from a close decimal match.

The second reported Pellis expression,
\[
A_{P,\log}=\frac{2\cdot3\cdot11\cdot41}{43}\,\pi\ln2,
\]
is a different proposed number. No equality between \(A_P\) and \(A_{P,\log}\) is assumed here. In particular, do not claim a transcendence theorem for \(\pi\ln2\): the relevant arithmetic status is not established by this argument.

## 3. What an actual intertwiner would force

Let \(D\) be a finite-dimensional discrete Weyl/transport operator and \(T:\mathbb C^3\to\mathcal H_D\) an injective linear map satisfying
\[
DT=TM_T.
\]
Then \(\operatorname{im}T\) is a \(D\)-invariant subspace, and the restriction \(D|_{\operatorname{im}T}\) is similar to \(M_T\). Therefore
\[
\chi_{M_T}(x)\ \text{divides}\ \chi_D(x)
\]
(with algebraic multiplicities), and \(D\) must contain the cubic spectral sector with minimal polynomial \(x^3-x^2-1\).

This gives a sharp computational acceptance test for any proposed Weyl operator:
1. construct \(D\) from the mechanically derived finite transports and a declared incidence/inner-product convention;
2. construct \(T\) from the tetrahedral face/edge data, not from a fit to \(\alpha\);
3. verify \(DT-TM_T=0\) exactly where possible, or with a stated certified error bound;
4. verify injectivity of \(T\), invariance of its image, and the characteristic/minimal-polynomial condition;
5. check gauge covariance: under a change of panel spin frame, \(D\) and \(T\) must transform so that the intertwining statement is unchanged.

A numerical least-squares \(T\), without an independent geometric definition and a residual/error certificate, is not evidence of an intertwiner.

## 4. Why the Weyl spin lift is not yet a Weyl operator

For each mechanically determined rotation \(U_{pq}\in SO(3)\), a spin lift \(\widetilde U_{pq}\in SU(2)\) is defined only after fixing orientation and the lift/sign convention. A covariant graph Dirac operator then needs, at minimum:
- an oriented incidence operator on the panel graph;
- a specified spinor space at every vertex;
- unitary edge transports \(\widetilde U_{pq}\);
- a discrete Clifford action compatible with the graph directions;
- an adjoint/inner product and boundary convention.

The expression “put Pauli matrices on the edges” does not uniquely define these data. In particular, the 8 panel vertices and their cube-graph incidence do not by themselves determine a 3D continuum Weyl operator or its Weyl-law coefficients.

A viable first finite model is a block operator on
\[
\mathcal H=\bigoplus_{p\in V(Q_3)}\mathbb C^2,
\]
with off-diagonal blocks built from oriented incidence and \(\widetilde U_{pq}\), and with the reverse edge block fixed by the adjoint condition. The precise Clifford/edge-direction map remains to be derived from the actual HEUREKA panel geometry; it is deliberately not hard-coded here.

## 5. Immediate next theorem-sized tasks

**Task A — tetrahedral realization.** Derive \(M_T\) from the complementary \(\lambda\), \(1-\lambda\) face-triangle construction. Specify vertex identifications, orientation, edge ordering and closure equations. Prove that the induced update on the chosen three-component state is exactly \(M_T\), or report the corrected matrix if it is not.

**Task B — mechanical spin transport.** Starting from the validated HEUREKA \(M_O\) branch, produce the 24 hinge-rate functions and integrate relative panel rotations. Separate the octahedral mechanical branch from the tetrahedral transfer construction; any map between them must be explicit.

**Task C — common operator.** Define the finite covariant Weyl operator \(D\), then construct \(T\) from Tasks A and B. Apply the divisibility and residual tests above before attempting any alpha extraction.

**Task D — dimensionless invariant.** Only after Task C succeeds, identify a gauge-invariant spectral/holonomy functional. If the target is \(A_P\), prove how the \(\mathbb Q(\sqrt5)\) value emerges from the operator data despite the cubic \(M_T\) sector. If the target is \(A_{P,\log}\), specify the analytic regularization or heat-kernel/determinant mechanism that introduces the logarithm and \(\pi\), and prove its normalization independently. Neither target may be imposed as a fit.

## 6. Epistemic status

| Statement | Status |
|---|---|
| \(\chi_{M_T}(x)=x^3-x^2-1\), trace \(1\), determinant \(1\), discriminant \(-31\) | Exact algebra |
| \(\chi_{M_T}\) irreducible over \(\mathbb Q\); its roots have degree three | Exact proof |
| No eigenvalue of \(M_T\) equals \(A_P\in\mathbb Q(\sqrt5)\) | Exact no-go theorem |
| An injective intertwiner forces the cubic sector in \(D\) | Exact linear algebra |
| Geometric derivation of \(M_T\) from the Pellis tetrahedral panels | OPEN |
| Covariant discrete Weyl operator from HEUREKA transports | OPEN |
| Intertwiner \(T\) from tetrahedral data into that operator | OPEN |
| Derivation of either Pellis expression, or of \(\alpha_{\rm fs}\) | OPEN |

**Conclusion.** The next step is not to equate a hinge angle, a cubic Perron root and \(\alpha_{\rm fs}\). The exact result above rules out the simplest eigenvalue identification and tells us what a genuine common Weyl operator must contain. The research programme now has a concrete algebraic pass/fail test for the missing intertwiner.
