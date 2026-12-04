# Theorem: anisotropic triplet transport and Hodge-energy splitting

## 1. Setting

Let
\[
(C_c^0\xrightarrow{d_c^0}C_c^1\xrightarrow{d_c^1}C_c^2),\qquad
(C_f^0\xrightarrow{d_f^0}C_f^1\xrightarrow{d_f^1}C_f^2)
\]
be finite-dimensional cochain complexes, with positive-definite mass matrices
\(M_{k,c},M_{k,f}\). Let \(I_k:C_c^k\to C_f^k\) satisfy

\[
d_f^0 I_0=I_1d_c^0,\qquad d_f^1I_1=I_2d_c^1,
\qquad I_k^TM_{k,f}I_k=M_{k,c},\quad k=0,1,2.
\tag{1}
\]

The mass adjoint of \(I_0\) is
\[
I_0^*=M_{0,c}^{-1}I_0^TM_{0,f}.
\]
Define the codifferentials
\[
\delta_c=M_{0,c}^{-1}(d_c^0)^TM_{1,c},\qquad
\delta_f=M_{0,f}^{-1}(d_f^0)^TM_{1,f}.
\]
The degree-one Hodge energies are
\[
\mathcal E_{1,\bullet}(x)=
\|\delta_\bullet x\|_{M_{0,\bullet}}^2+
\|d_\bullet^1x\|_{M_{2,\bullet}}^2.
\]
The associated symmetric stiffness matrices are
\[
A_{1,\bullet}^{\rm exact}
=M_{1,\bullet}d_\bullet^0M_{0,\bullet}^{-1}(d_\bullet^0)^TM_{1,\bullet},
\qquad
A_{1,\bullet}^{\rm coexact}
=(d_\bullet^1)^TM_{2,\bullet}d_\bullet^1,
\]
and \(A_{1,\bullet}=A_{1,\bullet}^{\rm exact}
+A_{1,\bullet}^{\rm coexact}\), so that
\(\mathcal E_{1,\bullet}(x)=x^TA_{1,\bullet}x\).

## 2. Theorem (finite-dimensional anisotropic transport)

Under (1), the following statements hold.

**(a) Projected codifferential intertwining.**
\[
I_0^*\delta_f I_1=\delta_c.
\tag{2}
\]
In general, the stronger identity \(\delta_fI_1=I_0\delta_c\) need not hold.

**(b) Orthogonal fine-scale remainder.** Set
\[
R=\delta_fI_1-I_0\delta_c.
\]
Then
\[
I_0^TM_{0,f}R=0.
\tag{3}
\]
Consequently, for every \(x\in C_c^1\),
\[
\|\delta_fI_1x\|_{M_{0,f}}^2
=\|\delta_cx\|_{M_{0,c}}^2+\|Rx\|_{M_{0,f}}^2.
\tag{4}
\]

**(c) Exact/coexact Hodge-energy identity.** For every \(x\in C_c^1\),
\[
\boxed{\mathcal E_{1,f}(I_1x)
=\mathcal E_{1,c}(x)+\|Rx\|_{M_{0,f}}^2.}
\tag{5}
\]
In particular, the pulled-back fine Hodge energy dominates the coarse Hodge energy, and its excess is positive semidefinite. Equality for a vector \(x\) holds if and only if \(Rx=0\).

**(d) Triplet anisotropy and inter-triplet coupling.** Let \(Y_A,Y_B\in\mathbb R^{N_c^1\times3}\) have full column rank, and put \(Y=[Y_A\;Y_B]\). Define
\[
G_s=Y_s^TM_{1,c}Y_s,\quad W_s=G_s^{-1/2},\quad
Z_s=Y_sW_s,\quad s\in\{A,B\}.
\]
Thus \(Z_s^TM_{1,c}Z_s=I_3\). For a symmetric Hodge stiffness \(A_c\), define the whitened triplet tensors
\[
H_s=Z_s^TA_cZ_s,\quad
D_s=H_s-\tfrac13\operatorname{tr}(H_s)I_3.
\tag{6}
\]
The triplet is anisotropic exactly when \(D_s\ne0\), equivalently when its three generalized principal values are not all equal. The basis-independent anisotropy invariants are
\[
\operatorname{tr}(D_s^2),\qquad \det D_s.
\]
The normalized cross-energy tensor is
\[
C_{AB}=Z_A^TA_cZ_B.
\tag{7}
\]
The two triplets are energy-decoupled if and only if \(C_{AB}=0\). Orthogonality in the cochain metric, \(Y_A^TM_{1,c}Y_B=0\), does not by itself imply energy decoupling.

**(e) Quantitative anisotropy stability under a positive excess.**
Let \(E_s=Z_s^T(I_1^TA_{1,f}^{\rm exact}I_1-A_{1,c}^{\rm exact})Z_s\).
By (5), \(E_s\succeq0\), and the transported exact-energy tensor is
\(H_s^{\rm exact}+E_s\). Its traceless part obeys
\[
\|\operatorname{dev}(H_s^{\rm exact}+E_s)\|_F
\ge
\|\operatorname{dev}(H_s^{\rm exact})\|_F
-\|\operatorname{dev}(E_s)\|_F,
\tag{8}
\]
where \(\operatorname{dev}(X)=X-\tfrac13\operatorname{tr}(X)I_3\).
Thus anisotropy is guaranteed to survive whenever the right-hand side is strictly positive. Positivity of the excess alone does not force anisotropy to survive: an isotropic positive excess can shift all three principal values equally, while an anisotropic excess can reinforce or partially cancel the original traceless tensor.

## 2.1. Exact hypothesis audit and general identity

The isometry of (I_0) in (1) is essential for the stated remainder-only
splitting. To make the dependence explicit, retain the commuting identities,
the degree-one isometry, and the degree-two isometry, but do not assume
(I_0^TM_{0,f}I_0=M_{0,c}). Define the level-zero metric defect
[
Delta_0=I_0^TM_{0,f}I_0-M_{0,c}.
]
Using (R=delta_fI_1-I_0delta_c), the exact transport of the (d^1)
contribution and the expansion of the codifferential contribution give
[
egin{aligned}
I_1^TA_{1,f}I_1-A_{1,c}
={}&delta_c^TDelta_0delta_c
+delta_c^TI_0^TM_{0,f}R\
&+R^TM_{0,f}I_0delta_c
+R^TM_{0,f}R.
end{aligned}
	ag{5a}
]
Thus, if (I_0) is not an isometry, the formula containing only the cross
term and the residual is incomplete: it must also contain the metric-defect
term (delta_c^TDelta_0delta_c). Under the full hypotheses (1),
(Delta_0=0), and the projected codifferential identity (2) implies
(I_0^TM_{0,f}R=0); (5a) then reduces to (5).

This separates the roles of the assumptions: the degree-two isometry and
(d_f^1I_1=I_2d_c^1) preserve the (d^1)-energy; the degree-zero isometry
and projected codifferential identity remove the metric-defect and mixed
terms. The degree-one isometry is used in the projected codifferential
intertwining (2).

## 3. Proof

For (a), use the commuting identity and the degree-one mass isometry:
\[
\begin{aligned}
I_0^*\delta_fI_1
&=M_{0,c}^{-1}I_0^TM_{0,f}
 M_{0,f}^{-1}(d_f^0)^TM_{1,f}I_1\\
&=M_{0,c}^{-1}I_0^T(d_f^0)^TM_{1,f}I_1\\
&=M_{0,c}^{-1}(d_c^0)^TI_1^TM_{1,f}I_1\\
&=M_{0,c}^{-1}(d_c^0)^TM_{1,c}=\delta_c.
\end{aligned}
\]
Here \((d_f^0I_0)^T=(I_1d_c^0)^T\) was used in the third equality.

For (b), (2) gives
\[
I_0^TM_{0,f}R
=I_0^TM_{0,f}\delta_fI_1-I_0^TM_{0,f}I_0\delta_c
=M_{0,c}\delta_c-M_{0,c}\delta_c=0.
\]
Hence \(I_0\delta_cx\) and \(Rx\) are orthogonal in the fine \(M_0\) inner product. The isometry of \(I_0\) then gives (4).

For (c), the coexact part is exactly preserved:
\[
\begin{aligned}
\|d_f^1I_1x\|_{M_{2,f}}^2
&=\|I_2d_c^1x\|_{M_{2,f}}^2\\
&=\|d_c^1x\|_{M_{2,c}}^2.
\end{aligned}
\]
Add this to (4) to obtain (5). The excess quadratic form is
\(R^TM_{0,f}R\succeq0\).

For (d), positive definiteness of \(G_s\) gives the unique symmetric positive inverse square root and makes \(Z_s\) an orthonormal frame. A real symmetric \(3\times3\) matrix is scalar exactly when its deviatoric part vanishes, proving the anisotropy criterion. The cross term in the quadratic form on \(Z=[Z_A\;Z_B]\) is exactly \(C_{AB}\), proving the decoupling criterion.

For (e), (5) gives \(E_s\succeq0\). The deviatoric map is linear and the Frobenius norm satisfies the reverse triangle inequality, yielding (8). This completes the proof. \(\square\)

## 4. Application to the two RGS triplets

For the Q6 square-stratum FEEC refinement, the hypotheses are the commuting identities
\[
d_f^0I_0=I_1d_c^0,\qquad d_f^1I_1=I_2d_c^1,
\]
and the assembled mass isometries \(I_k^TM_{k,f}I_k=M_{k,c}\), with
\(I_k=P_k/n^2\). The RGS triplets are inserted through the explicit edge-cochain map
\(Y_A=Q_{\rm tangent}J_A\), \(Y_B=Q_{\rm tangent}J_B\).

The theorem proves the exact/coexact splitting and positivity of the exact fine-scale excess for every vector in either triplet and for every linear combination of the six columns. It also supplies the correct invariant objects: the two deviatoric tensors \(D_A,D_B\), and the cross-energy tensor \(C_{AB}\). The reported nonzero A/B coupling and nonzero anisotropy are finite-level evaluations of these theorem-defined tensors, not premises of the theorem.

## 5. What remains open

The theorem is exact and finite-dimensional. It does not assert that the anisotropy has a nonzero limit as \(n\to\infty\), that the coupling converges to a continuum interaction, or that the sequence of Q6 stratified complexes converges to a smooth manifold. Those require uniform estimates, a common Hilbert-space identification, and a suitable compactness/variational convergence theorem. Nor does it identify the triplets with physical polarizations without an additional model map.
