# Obstruction: Singer linear action is not an automorphism of the standard 6-cube

Status: **EXACT_CERTIFICATE** for the stated matrices and the standard Hamming cubical structure.

## 1. The distinction

The Q6 state set is \(\mathbb F_2^3\oplus\mathbb F_2^3\), with 64 elements. The standard 6-cube graph joins two states when their Hamming distance is one. Its cubical 2-skeleton has the same vertices and edges, together with the coordinate square faces.

A linear automorphism of the vector space need not preserve Hamming distance. Thus a group action on the 64-element state set is not automatically an action by cubical automorphisms.

## 2. Exact witness

Use the column-vector convention and the Singer matrices already fixed in the Q6 heptagonal-bipyramid audit:
\[
A=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix},
\qquad
B=\begin{pmatrix}0&0&1\\1&0&0\\0&1&1\end{pmatrix}.
\]
Their third columns are
\[
Ae_3=(1,1,0)^T,\qquad Be_3=(1,0,1)^T.
\]
Both have Hamming weight two, whereas \(e_3\) has Hamming weight one.

For the product rotation \(D=\operatorname{diag}(A,B)\) on
\(\mathbb F_2^3\oplus\mathbb F_2^3\), take the standard basis vector
\(q=(e_3,0)\). Then
\[
\operatorname{wt}(q)=1,\qquad
\operatorname{wt}(Dq)=\operatorname{wt}((1,1,0),0)=2.
\]
So the edge \(\{0,q\}\) is sent to \(\{0,Dq\}\), which is not an edge of the standard 6-cube. This is a one-vector exact certificate that \(D\) is not a cubical graph automorphism.

The same witness also shows that the individual block actions \(L(x,y)=(Ax,y)\) and \(R(x,y)=(x,By)\) are not cubical automorphisms.

## 3. What remains a cubical symmetry

The exchange-reflection
\[
S_P(x,y)=(Py,Px),\qquad
P=\begin{pmatrix}0&0&1\\0&1&0\\1&0&0\end{pmatrix},
\]
is a coordinate permutation of the six entries, hence preserves Hamming distance and the standard cubical structure.

Therefore the previously described abstract semidirect-product action on the 64-state set must not be presented as an action of the whole group on the standard cubical 2-skeleton. The order-seven linear transformations act on the vector-space state set, but not by standard cube automorphisms.

## 4. Consequence for the bipyramid comparison

The D7 action on the heptagonal bipyramid is a genuine simplicial action. The proposed Singer rotation on Q6, however, does not act simplicially on the standard cubical 2-skeleton through the matrices above. Hence an equivariant chain-map equation comparing these two actions is not currently well-posed.

There are three honest routes forward:

1. choose a different source complex on the 64 states whose incidence is preserved by the Singer action;
2. change the acting subgroup to one that really preserves the standard cube;
3. retain the Singer action only at the state-set/vector-space level and study a non-equivariant chain map separately.

No simplicial map or chain map is asserted by this note. The obstruction is only to the claimed cubical action by these particular Singer matrices, not to every possible map from the Q6 cubical complex to the bipyramid.

## 5. Verification label

**EXACT_CERTIFICATE:** the Hamming-weight witness above is a direct calculation from the displayed matrices. No numerical approximation is involved.
