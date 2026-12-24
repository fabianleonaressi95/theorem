# T358 — exact Schur effective operator on the Q3 section

## Setup

Write the six-cube as \(Q_6=Q_3^{(x)}\square Q_3^{(y)}\), with
combinatorial graph Laplacian \(L_6\). Retain the eight vertices
\((x,0)\), \(x\in\mathbb F_2^3\), and eliminate the other 56 vertices.
In block form,
\[
L_6=\begin{pmatrix}A&B\\B^T&C\end{pmatrix},\qquad
S=A-BC^{-1}B^T.
\]
The principal block \(C\) is invertible, so this is an exact rational
Schur complement (Dirichlet-to-Neumann operator).

## Exact result

The effective matrix is translation invariant on the retained Q3 labels.
Its entries depend only on Hamming distance \(d\):
\[
S_{xy}=\begin{cases}
46504/9065,&x=y,\\
-37096/27195,&d(x,y)=1,\\
-7304/27195,&d(x,y)=2,\\
-2104/9065,&d(x,y)=3.
\end{cases}
\]
Every off-diagonal entry is strictly negative. Thus the effective operator
is a weighted Laplacian on the complete graph \(K_8\), not merely on the
cube graph \(Q_3\). The distance-2 and distance-3 couplings are genuine
nonlocal terms relative to the Q3 edge adjacency.

The Walsh characters diagonalize \(S\). For character weight \(k\), the
eigenvalue and multiplicity are
\[
\begin{array}{c|c|c}
k&\lambda_k&\text{multiplicity}\\\hline
0&0&1\\
1&64/15&3\\
2&320/49&3\\
3&320/37&1
\end{array}
\]
All seven nonconstant modes are strictly positive. In particular, this
operator is not a scalar multiple of the Q3 cube Laplacian, whose
eigenvalues are \(0,2,4,6\).

## Interpretation and scope

- **EXACT_CERTIFICATE:** rational Schur complement, symmetry, zero row sums,
  negative off-diagonal entries, long-range couplings, and exact Walsh spectrum.
- Eliminating the 56 auxiliary vertices preserves positivity but produces
  dense effective interactions on the retained eight vertices.
- This is the standard-metric degree-zero graph problem with the coordinate
  section \(y=0\). It does not prove a corresponding statement in degrees
  1 or 2, and it is not a map to the heptagonal bipyramid.
- The result explains concretely why exact elimination need not preserve
  radius-one locality: the eliminated fibre variables mediate couplings
  between every pair of retained vertices.

## Reproduction

\`\`\`bash
python -m unittest discover -s research/fano_heptagonal_bipyramid -v
python research/fano_heptagonal_bipyramid/q6_schur_effective_operator.py
\`\`\`
