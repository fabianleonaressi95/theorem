# Geometric P1/P2 decomposition and transported-gradient candidate on the Jitterbug Vesica cycle

**Status:** exact local finite-element decomposition; candidate finite-dimensional transport form to be numerically audited on actual Gray/Jitterbug panel frames. The transport is not claimed to be a mechanically selected connection.

## 1. Test the geometrically natural quotient first

The obvious geometric candidate for removing P2 degrees of freedom is the affine subspace \(P_1\subset P_2\), embedded by vertex values and edge-midpoint averages. With the P2 nodal ordering (three vertices, then edges 01, 12, 20), its injection is
\[
B=\begin{pmatrix}
1&0&0\\0&1&0\\0&0&1\\
1/2&1/2&0\\0&1/2&1/2\\1/2&0&1/2
\end{pmatrix}.
\]
Let \(C\) be the explicitly constructed basis of the \(M_0\)-orthogonal complement:
\[
C=\begin{pmatrix}
1&8&4\\1&4&8\\1&0&0\\0&-3&-3\\0&3&0\\0&0&3
\end{pmatrix},\qquad B^TM_0C=0.
\]
The two compressed Ritz pencils are
\[
(M_1,K_1)=(B^TM_0B,B^TK_0B),\quad
(M_b,K_b)=(C^TM_0C,C^TK_0C).
\]
Their exact spectra are
\[
\operatorname{spec}(M_1^{-1}K_1)=\{0,3/5,3/5\},
\qquad
\operatorname{spec}(M_b^{-1}K_b)=\{2,29/10,29/10\}.
\]
These are not the full P2 eigenvalues \(\{0,1/2,1/2,2,3,3\}\). In particular, the affine subspace is not invariant under the P2 stiffness operator:
\[
B^TK_0C=
\begin{pmatrix}
0&-24&0\\0&0&-24\\0&24&24
\end{pmatrix}\ne0.
\]
Thus the P1/bubble split is geometrically canonical as a mass-orthogonal decomposition, but it is **not** an invariant direct sum for the stiffness form. Taking either compressed spectrum as a quotient would change the operator. It does not justify removing the low \(1/2\) eigensector, and does not derive \(\{0,4,6\}\).

The local P2 mass and stiffness are invariant under all six permutations of the triangle vertices (the \(D_3\) action). This symmetry explains the multiplicities but does not distinguish the two equivalent two-dimensional \(E\)-copies by itself.

## 2. Candidate transported-gradient form on the actual C6 panel cycle

The selected Vesica cycle is the six-panel induced subgraph of the actual eight-panel Jitterbug contact graph. Its contacts are **point joints**, not common panel edges. The existing shortest-arc centroid-ray rule is therefore retained only as an explicit geometric convention.

For a panel \(a\), let \(G_a\in\mathbb R^{3\times6}\) map its six P2 nodal values to the physical P2 gradient at its centroid. At a shared point \(x_{ab}\), define
\[
n_a^{ab}=\frac{c_a-x_{ab}}{\|c_a-x_{ab}\|},\quad
n_b^{ab}=\frac{c_b-x_{ab}}{\|c_b-x_{ab}\|},
\]
and let \(U_{ab}\in SO(3)\) be the shortest-arc rotation with \(U_{ab}n_a^{ab}=n_b^{ab}\). Let \(P_a=I-\nu_a\nu_a^T\) project onto panel \(a\)'s tangent plane and set
\[
T_{ab}=P_bU_{ab}P_a,\qquad T_{ba}=T_{ab}^T.
\]
This projected map is generally not an isometry between tangent planes. To avoid orientation dependence, use both directions in the edge energy:
\[
E_{ab}(u_a,u_b)=\frac{\ell_{ab}^2}{2}\left(
\|G_bu_b-T_{ab}G_au_a\|^2+
\|G_au_a-T_{ab}^TG_bu_b\|^2\right).
\]
Summing over the six undirected C6 contacts defines a symmetric positive-semidefinite matrix \(K_{\rm tr}\). The consistent P2 element mass matrices, one per panel, define the block mass \(M_{\rm tr}\). This is a well-defined finite-dimensional candidate bilinear form with a declared metric and normalization; it is not inferred from a desired spectrum.

The six panelwise P2 spaces are glued by exact C0 identification of the six shared point-joint vertex values. The resulting space has 30 degrees of freedom: 12 global vertex values and 18 panel-local edge-midpoint values. The candidate full form is the assembled exact P2 stiffness plus the transported-gradient mismatch form; its mass is the assembled consistent P2 mass. This adds the local Dirichlet energy, so the only expected null mode is the global constant. The audit evaluates the generalized spectrum at initial, middle and terminal sampled poses of the actual Gray continuation, at two continuation steps \(ds=0.02,0.01\). It checks nonnegativity, the one-dimensional constant kernel, reversal of every contact orientation, and endpoint spectral stability. No eigenvalue is prescribed or fitted.
The audit evaluates the full generalized spectrum at the initial, middle and terminal sampled poses of the actual Gray continuation, at two continuation steps \(ds=0.02,0.01\). It checks nonnegativity, reversal of every contact orientation, and endpoint spectral stability. No eigenvalue is prescribed or fitted.

## 3. Interpretation limits and decision rule

- If the candidate form has a nonzero negative eigenvalue beyond numerical tolerance, the implementation or PSD claim fails.
- If reversing the ordered C6 contact list changes \(K_{\rm tr}\), the edge symmetrization is incorrect.
- If endpoint spectra do not stabilize under the tested continuation refinement, no convergence claim is made.
- Even if all tests pass, this is only a numerically verified geometric transport candidate. The point-joint mechanism has not selected the centroid-ray rule; existing comparator constructions give different holonomies.
- A reduced \(\{0,4,6\}\) spectrum is not claimed unless a separately derived invariant subspace or quotient produces it without spectral fitting.

## 4. Reproduction

\`\`\`bash
python scripts/audit_vesica_p2_geometric_transport.py
\`\`\`
