# GEOM-NARESSI-15 — S3-covariant coframe triplet and uniform Green response

## 1. Replace the singled-out direction by the complete coframe triplet

In the ordered first block \(A=\{0,1,2\}\), the three T386.9 coframe directions have cyclic form
\[
b_{x,k}=e_k+\tau x_{k-1\,\mathrm{mod}\,3}e_{k+1\,\mathrm{mod}\,3},
\qquad k=0,1,2,
\]
up to the fixed cyclic convention of the coframe. Their squared norms are
\[
\|b_{x,k}\|^2=1+\tau^2x_{k-1\,\mathrm{mod}\,3}.
\]
Thus the full triplet of centered normalized coframe scalars is
\[
\chi_i(x)=\frac{2\|b_{x,k(i)}\|^2-(2+\tau^2)}{\tau^2}
=2x_i-1,\qquad i=0,1,2,
\]
where \(k(i)\) is the corresponding cyclic direction.

For \(J(x)=(1-x_0,1-x_1,1-x_2\mid x_3,x_4,x_5)\),
\[
\chi_i(Jx)=-\chi_i(x).
\]
No one coordinate is preferred: the three components are permuted under \(S_3\) acting on the first triple.

## 2. Canonical orientation of the 32 J-pairs

Since J flips three bits, it reverses the parity of the first triple. Every J-pair therefore contains exactly one even-parity representative. Choose it as \(p\), and write
\[
\rho_- =\delta_p-\delta_{Jp},\qquad
\rho_+ =\delta_p+\delta_{Jp}-\frac1{32}\mathbf1.
\]
This orientation is intrinsic to the unordered pair and is preserved by all permutations of the three A-coordinates.

## 3. Three-channel weighted Laplacian

For each channel \(i\), let \(V_i\) be the symmetric graph-Laplacian variation supported on B-block edges, with edge conductance derivative \(\chi_i(x)\). The combined family is
\[
L_{\boldsymbol\varepsilon}
=L+\sum_{i=0}^2\varepsilon_iV_i,
\]
or equivalently
\[
c_{(a,b)\leftrightarrow(a,b+e_j)}
=1+\sum_{i=0}^2\varepsilon_i(2a_i-1).
\]
Because each \(2a_i-1\in\{-1,+1\}\), a sufficient uniform positivity condition is
\[
\boxed{|\varepsilon_0|+|\varepsilon_1|+|\varepsilon_2|<1.}
\]
The family remains a connected weighted graph Laplacian with constants as its kernel.

Each \(V_i\) is J-odd, and the triplet transforms covariantly under \(S_3\). The full parameter family is equivariant when \(\boldsymbol\varepsilon\) is permuted together with the A-coordinates.

## 4. Exact Green response: uniform norm, not a preferred scalar

On the mean-zero subspace, \(G_{\boldsymbol\varepsilon}=L_{\boldsymbol\varepsilon}^{-1}\), and
\[
\partial_{\varepsilon_i}G_{\boldsymbol\varepsilon}|_0=-GV_iG.
\]
The exact rational audit gives, for every one of the 32 canonically oriented pairs,
\[
\boxed{
\left(\partial_{\varepsilon_0},\partial_{\varepsilon_1},
\partial_{\varepsilon_2}\right)
\langle\rho_+,G_{\boldsymbol\varepsilon}\rho_-\rangle\big|_0
=\frac{57}{320}
\big((-1)^{p_0},(-1)^{p_1},(-1)^{p_2}\big).
}
\]
Consequently the response norm is independent of the pair:
\[
\boxed{\|\nabla_{\boldsymbol\varepsilon}
\langle\rho_+,G_{\boldsymbol\varepsilon}\rho_-\rangle|_0\|^2
=3\left(\frac{57}{320}\right)^2.}
\]
This is the intrinsic uniformity that the one-direction dossier 14 could not express: all pairs have the same response magnitude, while the three signed components retain the pair's orientation relative to the A-triple.

The audit checks all 32 pairs with exact rational arithmetic and verifies S3 covariance by all six permutations.

## 5. Why we retain a vector, not collapse it to one scalar

A fixed scalar linear combination \(\sum_i u_iV_i\) chooses a vector \(u\in\mathbb R^3\), hence breaks the full \(S_3\) symmetry unless \(u\) is proportional to \((1,1,1)\). The invariant scalar sum is available, but its pairwise first variation is not constant across the three A-triple Hamming-weight classes. The exact triplet therefore has a stronger and cleaner statement: S3-covariant vector response with constant Euclidean norm, not an unjustified universal scalar coefficient.

The natural next object is the rank-three response bundle over the 32 J-pairs. A further identification of this triplet with the BBGN torsion/coframe representation is still OPEN.

## 6. Status

- **EXACT_COFRAME_TRIPLET:** all three J-odd characters are coframe norms.
- **EXACT_PAIR_ORIENTATION:** even parity selects one representative in every J-pair and is S3-invariant.
- **EXACT_GREEN_CERTIFICATE:** the 32 response vectors and their common norm are rationally certified.
- **EXACT_S3_COVARIANCE:** verified for all six permutations of the first triple.
- **EXACT_POSITIVITY:** \(\|\boldsymbol\varepsilon\|_1<1\) suffices.
- **OPEN:** a canonical scalar projection, BBGN torsion identification, and physical dynamics.

Reproduce with:
\x60\x60\x60bash
python scripts/audit_naressi_15_q6_coframe_triplet_green.py
\x60\x60\x60
