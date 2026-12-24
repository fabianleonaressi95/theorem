# T377 — Exact spectral projectors for Q6–Heawood operators

## 1. Polynomial projectors for the expanded graph

Let N_X be the symmetric normalized adjacency of the 63-vertex expanded incidence graph. Its spectrum from T373 is
\[
\{1,-1,(\sqrt2/3)^{(6)},(-\sqrt2/3)^{(6)},0^{(49)}\}.
\]
Its minimal polynomial is
\[
m_N(t)=t(t^2-1)(t^2-2/9).
\]

The projector onto the 14-dimensional Heawood lift is the exact polynomial
\[
P_H=\frac{11}{2}N_X^2-\frac92N_X^4.
\]
The orthogonal complement projector is
\[
P_{W_{49}}=I-P_H.
\]

Within the Heawood image, the two trivial representations (one on line vertices and one on point vertices) are selected by
\[
P_{\mathbf1}=P_H\left(\frac97N_X^2-\frac27I\right),
\qquad
P_{V_6}=P_H-P_{\mathbf1}.
\]
These have ranks 2 and 12 respectively.

The four individual normalized-adjacency eigenspace projectors are
\[
P_{+1}=\frac12P_{\mathbf1}(I+N_X),\quad
P_{-1}=\frac12P_{\mathbf1}(I-N_X),
\]
\[
P_{+\sqrt2/3}=\frac12P_{V_6}
\left(I+\frac3{\sqrt2}N_X\right),\quad
P_{-\sqrt2/3}=\frac12P_{V_6}
\left(I-\frac3{\sqrt2}N_X\right).
\]
Together with P_W these eight projectors are idempotent, pairwise orthogonal and sum to I. The exact verification is polynomial reduction modulo m_N(t), over Q(sqrt(2)).

Ranks are 14,49,2,12,1,1,6,6 in the order listed.

## 2. Projectors for the T372 coupled operator

The T372 coupled operator has two invariant multiplicity blocks:
\[
H_{\mathbf1}=\begin{pmatrix}6/7&-1\\-1&3\end{pmatrix},
\quad
H_{V_6}=\begin{pmatrix}48/7&-\sqrt2/3\\-\sqrt2/3&3\end{pmatrix}.
\]
For a real symmetric 2x2 block H with distinct eigenvalues lambda+ and lambda-, the exact spectral projectors are
\[
Q_+=\frac{H-\lambda_-I}{\lambda_+-\lambda_-},
\qquad Q_-=I-Q_+.
\]
The trivial block projectors have entries
\[
Q_+^{(\mathbf1)}=
\begin{pmatrix}
\frac12-\frac{15}{2\sqrt{421}}&-\frac7{\sqrt{421}}\\
-\frac7{\sqrt{421}}&\frac12+\frac{15}{2\sqrt{421}}
\end{pmatrix},
\quad Q_-^{(\mathbf1)}=I-Q_+^{(\mathbf1)}.
\]
Their eigenvalues are (27±sqrt(421))/14 and each eigenspace has dimension 1.

For V6:
\[
Q_+^{(6)}=
\begin{pmatrix}
\frac12+\frac{81}{2\sqrt{6953}}&
-\frac{7\sqrt2}{\sqrt{6953}}\\
-\frac{7\sqrt2}{\sqrt{6953}}&
\frac12-\frac{81}{2\sqrt{6953}}
\end{pmatrix},
\quad Q_-^{(6)}=I-Q_+^{(6)}.
\]
Their eigenvalues are (207±sqrt(6953))/42 and each eigenspace has dimension 6. These are multiplicity-space projectors tensored with the identity on V6.

The audit verifies idempotence, orthogonality and completeness exactly in the relevant quadratic/biquadratic number fields.

## 3. Interpretation and limits

T377 makes the T373–T376 decomposition constructive: projectors are now explicit polynomials or exact algebraic matrices, not merely abstract invariant subspaces.

The graph projectors refer to normalized graph adjacency/Laplacian on the expanded incidence graph. The 49-dimensional projector isolates fiber fluctuations. The T372 projectors refer to the separate 14-dimensional averaged coupled operator.

None of these is a projector for the ordinary cubical Hodge Laplacian on the 2-skeleton of the six-cube. No cubical chain map or cubical Hodge intertwiner is asserted.
