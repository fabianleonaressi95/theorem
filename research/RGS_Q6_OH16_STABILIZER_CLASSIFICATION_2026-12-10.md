# Exact stabilizer classification of the RGS–Q6 anisotropic triplets

**Date:** 2026-12-10  
**Status:** \`EXACT_CERTIFICATE_FOR_STORED_IEEE754_ARCHIVE_ARRAYS\`.  
**Scope:** the two hash-identified RGS/A13 archive bundles. Exactness is over the dyadic rationals represented by their stored binary64 entries; this does not certify an unrecorded symbolic construction or historical producer provenance.

## 1. The finite group

Let \(X=(x_1,\ldots,x_{64})\subset\mathbb R^3\) be the archived \`X_Oh_reconstructed\` site set. Enumerate the 48 signed coordinate-permutation matrices
\[
O_h=\{S\in\{0,\pm1\}^{3\times3}:S^TS=I_3\}.
\]
Each matrix inducing a permutation \(p_S\) of the 64 sites is retained. Filtering by exact preservation of the archived Q6 adjacency matrix gives
\[
G=\{S\in O_h(X):P_S A_{Q6}P_S^T=A_{Q6}\},\qquad |G|=16.
\]
The 16-element set is closed under multiplication. Its element-order distribution is
\[
1\text{ element of order }1,\quad 11\text{ of order }2,\quad 4\text{ of order }4.
\]
Its centre has order 4 and its conjugacy-class sizes are
\[
1,1,1,1,2,2,2,2,2,2.
\]

In fact,
\[
\boxed{G\cong D_8\times C_2}
\]
where \(D_8\) denotes the dihedral group of order 8. Explicit spatial generators are
\[
r=\begin{pmatrix}-1&0&0\\0&0&1\\0&-1&0\end{pmatrix},\qquad
s=\begin{pmatrix}-1&0&0\\0&-1&0\\0&0&1\end{pmatrix},\qquad
z=-I_3.
\]
They satisfy
\[
r^4=s^2=z^2=I,\qquad srs=r^{-1},\qquad
zg=gz\quad(g\in G),\qquad z\notin\langle r,s\rangle.
\]
Thus \(\langle r,s\rangle\cong D_8\), and \(z\) supplies the independent central \(C_2\) factor. The subgroup has index 3 in the full 48-element point group and is not normal there.

## 2. Correct actions and the corrected edge map

Write the archived tangent frame as \(Q_t\in\mathbb R^{192\times188}\), and let \(J_A,J_B\in\mathbb R^{188\times3}\). The nodal displacement frames are
\[
Z_A=Q_tJ_A,\qquad Z_B=Q_tJ_B,\qquad Z_{AB}=[Z_A\mid Z_B].
\]
The vertex action is the signed block permutation \(D_g\) defined by
\[
(D_gu)_{p_g(i)}=S_g u_i.
\]
The oriented-edge action \(T_g\) is the corresponding signed permutation: it transports each oriented edge and inserts a minus sign exactly when its orientation is reversed.

Crucially, the nodal displacement triples are **not** edge cochains. The corrected nodal-to-edge map is
\[
(B_1u)_e=\frac12(u_i+u_j)\cdot(X_j-X_i),
\qquad e=(i,j),
\]
and the transported frames are
\[
Y_A=B_1Z_A,\qquad Y_B=B_1Z_B,\qquad Y_{AB}=[Y_A\mid Y_B].
\]
For every \(g\in G\), exact integer arithmetic verifies
\[
B_1D_g=T_gB_1.
\]
The 16 vertex actions and 16 edge actions satisfy their group multiplication laws (256 pairwise checks for each representation); every edge lift is a signed permutation.

## 3. Exact stabilizer theorem

For a frame \(F\), define
\[
\operatorname{Stab}_G(\operatorname{im}F)
=\{g\in G:T_g(\operatorname{im}F)=\operatorname{im}F\},
\]
using \(D_g\) instead of \(T_g\) for nodal frames.

**Theorem.** For the two supplied archive bundles, interpreted entrywise as exact dyadic rationals,
\[
\begin{aligned}
\operatorname{Stab}_G(\operatorname{im}Z_A)
&=\operatorname{Stab}_G(\operatorname{im}Z_B)
=\operatorname{Stab}_G(\operatorname{im}Z_{AB})\\
&=\operatorname{Stab}_G(\operatorname{im}Y_A)
=\operatorname{Stab}_G(\operatorname{im}Y_B)
=\operatorname{Stab}_G(\operatorname{im}Y_{AB})
=\{I\}.
\end{aligned}
\]
The exact ranks are \(3,3,6\) for both the nodal and edge frames. For each of the 15 nonidentity group elements and each of the six tested spaces, the exact-rational row-reduction certificate produces a nonzero entry of
\[
D_gF-FR_g\quad\text{or}\quad T_gF-FR_g,
\]
respectively, where \(R_g\) is fixed uniquely from an invertible pivot-row minor. The machine-readable report records the pivot rows, pivot-minor determinants, and all rational nonzero witnesses.

**Proof.** Enumerate the 48 signed coordinate permutations and retain the 16 that preserve the archived Q6 adjacency. The exact multiplication table proves closure and the displayed generators identify the abstract group. Construct \(D_g,T_g\) as integer signed-permutation matrices and verify the representation laws and \(B_1D_g=T_gB_1\). Convert every stored binary64 entry of \(Q_t,J_A,J_B,X\) to its exact dyadic rational, clear common powers-of-two denominators, and form \(Z_s,Y_s\) over the integers. Each frame has the stated exact rank. For each nonidentity \(g\), solve for the only possible coefficient matrix \(R_g\) using an invertible pivot-row minor; the full residual has a recorded nonzero rational entry. Hence no nonidentity element stabilizes any of the six spaces. The identity stabilizes all six. \(\square\)

## 4. Numerical separation (supplementary only)

The minimum Euclidean relative leakage over the 15 nonidentity elements is approximately
\[
\begin{array}{c|c}
\text{space}&\min_{g\ne I}\ell_2(T_g;Y_s)\\\hline
A&0.9224737411\\
B&0.9461492704\\
A\oplus B&0.9122201222
\end{array}
\]
These decimals are diagnostics, not the proof; the exact rational witnesses establish the stabilizer result. Since subspace invariance is independent of the choice of positive-definite metric, the stabilizer classification itself does not depend on choosing the FEEC mass metric.

## 5. Status boundary and correction of the old audit

This result **replaces** the old \(O_h^{16}\) leakage claim, which used the invalid identification \(Q_t[J_A\mid J_B]\) as a 192-entry edge-cochain frame. The corrected edge frame is \(B_1Q_t[J_A\mid J_B]\). The old FEEC spectra, couplings, and refinement leakage coefficients derived from the invalid identification remain superseded and are not cited here.

The theorem classifies only the six named archive-defined subspaces under this particular 16-element induced group. It does not classify all invariant subspaces of the 188-dimensional ambient representation, does not assert invariance under the full 48-element \(O_h\), and does not establish a continuum or refinement-limit theorem.

## 6. Reproduction

Run:
\`\`\`bash
python scripts/audits/rgs_q6_oh16_stabilizer_classification.py \\
  --rgs-bundle 188D_FINAL_BUNDLE.zip \\
  --a13-bundle A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip \\
  --output reports/RGS_Q6_OH16_STABILIZER_CLASSIFICATION_2026-12-10.json
\`\`\`
Dependencies: NumPy and SymPy. The script emits exact rational nonzero witnesses for every nonidentity element and all six spaces.

Archive SHA-256:
- \`188D_FINAL_BUNDLE.zip\`: \`a2660035925a63e04e63ba2ccf15496fb2ef76be75dd3ad9c814977324b76aa2\`
- \`A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip\`: \`7ca0cdfeadbe1d693d4f776a5e22d957630b206b842f4b822f3afb578c488922\`
