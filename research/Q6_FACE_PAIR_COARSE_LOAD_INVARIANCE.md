# Parent-face coarse-load invariance: conditional exact identity

## Statement

Let a parent square \(\sigma\) be subdivided into an \(n\times n\) grid. On each square use the lowest-order tensor-product FEEC pair: bilinear \(Q_1\) 0-forms and lowest-order tensor-product Nédélec 1-forms. Let \(I_0^{(n)}\) and \(I_1^{(n)}\) be the prolongations used by the Q6 builder, and let \(D_\sigma^{(n)}\) be the local vertex-edge incidence matrix on the refined square.

For a fixed coarse edge field \(Y_\sigma\), define the fine parent-face source by local assembly
\[
B_\sigma^{(n)}
  =(D_\sigma^{(n)})^T M_{1,\sigma}^{(n)}
       I_{1,\sigma}^{(n)}Y_\sigma,
\]
where \(M_{1,\sigma}^{(n)}\) is the assembled 1-form mass on the refined parent square. Define the coarse source
\[
B_\sigma^{(1)}
  =(D_\sigma^{(1)})^T M_{1,\sigma}^{(1)}Y_\sigma.
\]

Assume the following two local identities hold on this parent square:

1. **Commutation:** \(D_\sigma^{(n)}I_{0,\sigma}^{(n)}
   =I_{1,\sigma}^{(n)}D_\sigma^{(1)}\).
2. **Local 1-form mass isometry:** \((I_{1,\sigma}^{(n)})^T
   M_{1,\sigma}^{(n)}I_{1,\sigma}^{(n)}
   =M_{1,\sigma}^{(1)}\).

Then the parent-face coarse load is exactly refinement-independent:
\[
\boxed{(I_{0,\sigma}^{(n)})^TB_\sigma^{(n)}
       =B_\sigma^{(1)}.}
\]

This is an algebraic identity under the two displayed hypotheses, not a continuum-limit statement.

## Proof

Using the definition of the local source and transposing the commuting identity,
\[
\begin{aligned}
(I_{0,\sigma}^{(n)})^TB_\sigma^{(n)}
&=(I_{0,\sigma}^{(n)})^T(D_\sigma^{(n)})^T
  M_{1,\sigma}^{(n)}I_{1,\sigma}^{(n)}Y_\sigma\\
&=(D_\sigma^{(1)})^T(I_{1,\sigma}^{(n)})^T
  M_{1,\sigma}^{(n)}I_{1,\sigma}^{(n)}Y_\sigma\\
&=(D_\sigma^{(1)})^TM_{1,\sigma}^{(1)}Y_\sigma\\
&=B_\sigma^{(1)}.
\end{aligned}
\]
No limiting argument or numerical approximation enters this implication. \(\square\)

## Why the hypotheses apply to the Q6 construction

The Q6 refinement builder constructs the prolongations from integer-scaled matrices \(P_k\), with \(I_k^{(n)}=P_k/n^2\). Its exact incidence checks are
\[
D_0^{(n)}P_0=P_1D_0^{(1)},\qquad
D_1^{(n)}P_1=P_2D_1^{(1)}.
\]
The common scalar \(n^{-2}\) cancels in the first identity, giving the required 0-to-1 commuting relation. The mass-isometry audit separately checks
\[
(I_1^{(n)})^TM_1^{(n)}I_1^{(n)}=M_1^{(1)}
\]
for the assembled intrinsic square-stratum metric. Because both the source and mass assembly are face-local before global identification of trace degrees of freedom, the same calculation applies to each parent square separately.

The archive replay now compares every \((I_0^{(n)})^TB_\sigma^{(n)}\) directly with the corresponding \(n=1\) parent-face source, and fails if the maximum absolute defect exceeds \(10^{-10}\). The previously observed cross-level drift below \(5\times10^{-17}\) is thus accompanied by a structural identity and a direct finite-level audit.

## Scope and exclusions

- The algebraic implication is exact whenever the two local hypotheses hold.
- The Q6 incidence commutation is certified by integer matrix identities in the builder.
- The assembled mass-isometry check is a finite-dimensional metric identity for the implemented intrinsic square-stratum model; it is not a smooth-manifold or continuum-convergence theorem.
- This result fixes the **coarse subtraction** in the projected Green pair kernel across refinements. It does not imply that the fine Green term \(\operatorname{tr}(B_\sigma^TM_0^{-1}B_\tau)\) is refinement-independent.
- It does not establish a universal sign, adjacency-only kernel, continuum limit, or the separate 12+24 cellwise IVM ansatz.
