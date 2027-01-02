# GEOM-NARESSI-06W — Explicit Fano quotient-to-A2 intertwiner

**Parent:** PR #2028. **Depends on:** 06S, 06T, 06U and the PR #2013 logical Pauli convention.

## Result

This dossier removes the remaining abstract identification between the Fano homology representation and the \(A_2\) module. It selects two actual elements of the left stabilizer of \(L=\{1,2,3\}\subset\mathbb F_2^3\), records their induced matrices on the canonical 06T quotient basis, and gives the exact basis transformation to the \(A_2\) simple-root basis used in 06U.

The two stabilizer elements are given by their columns:
\[
A_R=(3,1,4),\qquad A_S=(1,3,4).
\]
They preserve \(L\), have orders three and two, and satisfy
\[
A_R^3=A_S^2=I,\qquad A_SA_RA_S=A_R^{-1}.
\]

The 06T chain-homology computation induces the following matrices on its canonical quotient coordinates \(q=(q_1,q_2,q_3)^T\), with matrices displayed by rows:
\[
M_R=\begin{pmatrix}0&0&1\\0&0&0\\0&1&0\end{pmatrix}
\quad\text{(row bit encodings }(4,1,2)\text{)},\qquad
M_S=\begin{pmatrix}0&1&0\\0&0&1\\0&0&0\end{pmatrix}
\quad\text{(row bit encodings }(2,1,4)\text{)}.
\]
A row encoding \(m\in\{0,\ldots,7\}\) represents its three binary digits, least-significant bit first.

## Explicit quotient basis map

The distinguished Wilson class is \(w=(1,1,1)\). The even-weight plane is
\[
E_2=\langle c_1,c_2\rangle,\qquad c_1=(1,1,0),\quad c_2=(0,1,1).
\]
For every quotient coordinate vector \(q\in\mathbb F_2^3\), define
\[
\lambda=q_1+q_2+q_3,\qquad
a=q_1+\lambda,\qquad b=q_3+\lambda.
\]
Then
\[
q=\lambda w+a c_1+b c_2.
\]
Equivalently, the inverse coordinate map is
\[
(\lambda,a,b)\longmapsto
(\lambda+a,\lambda+a+b,\lambda+b).
\]
This is an invertible linear change of basis over \(\mathbb F_2\), not an identification inferred from dimensions.

In the split basis \((w,c_1,c_2)\), the two chain-induced matrices become
\[
\widetilde M_R=
\begin{pmatrix}1&0&0\\0&0&1\\0&1&1\end{pmatrix}
=1\oplus\bar R,\qquad
\widetilde M_S=
\begin{pmatrix}1&0&0\\0&1&1\\0&0&1\end{pmatrix}
=1\oplus\bar S.
\]
Here
\[
\bar R=\begin{pmatrix}0&1\\1&1\end{pmatrix},\qquad
\bar S=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
\]
These are exactly the mod-two reductions of the integral \(A_2\) matrices in 06U:
\[
R_{A_2}=\begin{pmatrix}0&-1\\1&-1\end{pmatrix},\qquad
S_{A_2}=\begin{pmatrix}-1&1\\0&1\end{pmatrix}.
\]
Thus the selected geometric generators act by precisely the 06U matrices in its declared simple-root basis.

The one-dimensional Wilson sector is fixed by both generators. The two-dimensional complement is the \(A_2\) module. The Wilson character \(-1\) and the binary-dihedral central spinor element \(-I\) remain distinct representations.

## Exact certificate and scope

The standard-library audit scripts/audit_geom_naressi_06w_explicit_a2_intertwiner.py checks:
- both selected \(GL(3,2)\) elements preserve the chosen Fano line;
- their exact orders and dihedral relation in the left stabilizer;
- the two \(H_1\) matrices pinned by the 06T chain-complex audit;
- the quotient/split basis maps in both directions for all eight vectors;
- conjugation to the block matrices \(1\oplus\bar R\) and \(1\oplus\bar S\);
- the \(S_3\) relations and order-six generated image.

**EXACT_CERTIFICATE:** the 06T canonical quotient representation, restricted to these selected actual stabilizer generators, is intertwined exactly with the 06U \(A_2\) reduction.

**PROVED:** the displayed decomposition and generator relations over \(\mathbb F_2\).

**OPEN:** the geometric realization of these Fano stabilizer elements as local Q6/CSS transports; a chain map from the Fano complex to the cubical Q6 defect complex; and a global Spin/Spin\(^c\) bundle identification across the Q6 singlet sectors. This is an exact representation-theoretic bridge, not yet a microscopic gate compilation.

## Reproduction

Run:
python scripts/audit_geom_naressi_06t_fano_h1_representation.py
python scripts/audit_geom_naressi_06w_explicit_a2_intertwiner.py
