# Q6 face-pair projected-Green decomposition

## Exact statement

Let (M=M^T\succ0), let (A=I_0) have full column rank, and define
\[
G_0=A^TMA,\qquad
H_0=M^{-1}-AG_0^{-1}A^T.
\]
For any additive partition of a source matrix into parent-face blocks,
\[
B=\sum_{\sigma\in\mathcal F_2}B_\sigma,
\]
define the face-pair matrix
\[
K_{\sigma\tau}=\operatorname{tr}(B_\sigma^TH_0B_\tau).
\]
Then (K=K^T\succeq0), and
\[
\operatorname{tr}(B^TH_0B)
=\sum_\sigma K_{\sigma\sigma}
+2\sum_{\sigma<\tau}K_{\sigma\tau}.
\]
Each pair has the exact split
\[
\boxed{
K_{\sigma\tau}
=\operatorname{tr}(B_\sigma^TM^{-1}B_\tau)
-\operatorname{tr}\!\left[
(A^TB_\sigma)^TG_0^{-1}(A^TB_\tau)
\right].
}
\]
The first term is the fine Green pairing; the second is the coarse-mode subtraction. This identity is exact and does not assume locality.

## What this says about the 240 Q6 faces

For the Q6 two-complex, (|\mathcal F_2|=240). Once the source builder supplies one block (B_\sigma) per parent square, the (240\times240) matrix (K) resolves:
- diagonal face self-energies;
- pair interactions for shared-edge, shared-vertex, and disjoint face pairs;
- the separate fine-Green and coarse-subtraction contributions to every pair.

The three geometric classes contain respectively 1,920, 2,880, and 23,880 unordered pairs in the Q6 face incidence structure. Their aggregate sums reconstruct the total energy when each unordered off-diagonal pair is counted twice.

## Important limitation

Neither (M^{-1}) nor (G_0^{-1}) is generally sparse, even if the original mass and incidence matrices are sparse. Consequently, disjoint parent faces can have nonzero (K_{\sigma\tau}). The face-pair identity is a rigorous geometric *resolution* of the energy, not yet a formula determined solely by the face adjacency graph.

A stronger adjacency-only law would require an additional theorem, for example a proved sparsity, symmetry-orbit reduction, or quantitative decay statement for the two Green kernels. No such property is assumed here.

## Proof

The projected-Green theorem gives (H_0=H_0^T\succeq0). For any coefficients (c_\sigma\in\mathbb R) and any common column-space vector (u),
\[
\sum_{\sigma,\tau}c_\sigma c_\tau
u^TB_\sigma^TH_0B_\tau u
=\left(\sum_\sigma c_\sigma B_\sigma u\right)^T
H_0\left(\sum_\tau c_\tau B_\tau u\right)\ge0.
\]
Equivalently, after vectorizing the source blocks, the block Gram induced by (H_0\) is PSD. The displayed pair split follows by substituting the definition of (H_0\); summing all ordered pairs gives (B^TH_0B\), and symmetry identifies the two orientations of each off-diagonal pair.

## Scope

This is a finite-dimensional exact identity for any additive source partition. Its application to the Q6 archive requires the face-source blocks to be generated with the same orientation conventions and global fine mass as the residual audit. It does not establish a universal sign for cross terms, a continuum limit, or a new physical interaction.
