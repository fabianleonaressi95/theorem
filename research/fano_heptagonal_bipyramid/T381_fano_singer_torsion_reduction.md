# T381 — Exact Fano–Singer reduction of bipyramid torsion

**Status:** EXACT_CERTIFICATE for the finite incidence identities and the Hodge-operator invariance statement. A torsion-dependent Bochner–Weitzenböck formula for a nontrivial metric connection remains OPEN.

## 1. Input from T380

On the heptagonal bipyramid, T380 defines the vector-valued coframe torsion
\[
T_\varepsilon(F_i^+)=\frac{\varepsilon}{7}e_z,\qquad
T_\varepsilon(F_i^-)=-\frac{\varepsilon}{7}e_z.
\]
Thus the north and south cap amplitude vectors, in cyclic face order, are
\[
t_+=\frac{\varepsilon}{7}{\bf1}_7,\qquad
t_-=-\frac{\varepsilon}{7}{\bf1}_7.
\]
This section studies their scalar axial amplitudes. The vector direction \(e_z\) is retained as a common factor.

## 2. Fano incidence and Singer shift

Work over \(\mathbb Z/7\mathbb Z\), with the Fano difference set
\[
D=\{0,1,3\},\qquad L_k=k+D.
\]
Define the incidence matrix \(M\in\{0,1\}^{7\times7}\) by
\[
M_{k,j}=1\quad\Longleftrightarrow\quad j-k\in D.
\]
Every row and every column has exactly three ones. Direct finite incidence counting gives
\[
M{\bf1}=3{\bf1},\qquad M^T{\bf1}=3{\bf1},
\]
and the symmetric-design identities
\[
\boxed{MM^T=M^TM=2I_7+J_7.}
\]

Let \(R\) be the cyclic Singer shift on the seven labels. Since \(M\) is circulant,
\[
MR=RM,\qquad R^7=I.
\]
These identities are exact over the integers.

## 3. Torsion reduction

Applying the Fano incidence operator to the cap amplitude vectors gives
\[
Mt_+=\frac{3\varepsilon}{7}{\bf1},\qquad
Mt_-=-\frac{3\varepsilon}{7}{\bf1}.
\]
Thus the uniform axial torsion mode is preserved as the trivial one-dimensional representation of Singer. It is also fixed by every permutation of the seven labels, including the induced combinatorial action of Fano automorphisms.

The Fano Gram operator acts by
\[
M^TM{\bf1}=9{\bf1},\qquad
M^TMx=2x\quad\text{if }{\bf1}^Tx=0.
\]
Consequently the uniform cap torsion lies entirely in the eigenvalue-9 channel; it has no component in the six-dimensional sum-zero sector. The singular values of \(M\) are \(3\) once and \(\sqrt2\) six times.

The north/south cancellation is preserved:
\[
M(t_++t_-)=0.
\]
This is a statement about the scalar axial amplitudes under the chosen incidence identification. It does not identify the bipyramid face complex with the Fano projective plane as a cell complex.

## 4. What the current torsion does to the Hodge Laplacian

T380 changes the solder/coframe 1-cochain:
\[
\theta_\varepsilon=\theta_0+\kappa,\qquad T_\varepsilon=d\kappa.
\]
It does **not** change the scalar coboundary operators \(d_0,d_1\), the inner products, or the rotational connection, which remains \(\omega=0\).

Therefore the ordinary discrete Hodge–Dirac and Hodge Laplacians remain
\[
D=d+d^*,\qquad
\Delta_k=d_{k-1}d_{k-1}^*+d_k^*d_k,
\]
with exactly the same matrices as before the coframe modification:
\[
\boxed{\Delta_k(\theta_\varepsilon,\omega=0)=\Delta_k(\theta_0,\omega=0).}
\]
In particular, no torsion-dependent correction can be inferred for this unchanged scalar Hodge Laplacian. This is an exact invariance/no-go statement, not a missing numerical term.

A genuine torsion-sensitive Bochner–Weitzenböck identity requires additional data: a metric vector bundle, a nontrivial metric connection \(\nabla^\varepsilon=\nabla^0+K_\varepsilon\), its adjoint, and a specified discrete Clifford/Weitzenböck operator. One must then calculate the curvature and contorsion contributions from those definitions. T380's \(\kappa\) is translation-sector coframe data, not an \(\mathfrak{so}(3)\)-valued \(K_\varepsilon\).

## 5. Status ledger

| Claim | Status |
|---|---|
| Fano row/column degrees are 3 | EXACT_CERTIFICATE |
| \(MM^T=M^TM=2I+J\) | EXACT_CERTIFICATE |
| \(MR=RM\), \(R^7=I\) | EXACT_CERTIFICATE |
| \(Mt_\pm=\pm(3\varepsilon/7){\bf1}\) | EXACT_CERTIFICATE |
| Uniform torsion is in the Singer-trivial / Fano eigenvalue-9 channel | EXACT_CERTIFICATE |
| Ordinary scalar Hodge matrices are unchanged by T380 alone | EXACT_CERTIFICATE |
| Torsion-sensitive Bochner–Weitzenböck identity for a nontrivial metric connection | OPEN |
| Physical induction of the connection from Jitterbug/Jessen hinges | OPEN |
| Full geometric \(GL(3,2)\)-equivariance of a spatial torsion connection | OPEN |

## 6. Reproduction

\`\`\`sh
python3 -m unittest tests.test_t381_fano_singer_torsion_reduction -v
python3 scripts/audits/t381_fano_singer_torsion_reduction.py
\`\`\`

The audit uses exact integer and rational arithmetic only.
