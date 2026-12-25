# Singer–Supergolden–Golden Metric Bridge

**Status:** exact finite/algebraic certificate for the stated matrix; interpretation as a PSU scale law remains **OPEN**.

## 1. One integral matrix, two geometries

Consider
\[
M=\begin{pmatrix}
1&0&1\\
1&0&0\\
0&1&0
\end{pmatrix}\in GL(3,\mathbb Z).
\]
Its characteristic polynomial is
\[
p_M(x)=x^3-x^2-1.
\]
Its unique real root greater than one is the supergolden number
\[
\Psi=1.465571231876768\ldots.
\]
Thus \(M\) is an integral lift of the supergolden recurrence.

Reduce the same matrix modulo two:
\[
\bar M=\begin{pmatrix}
1&0&1\\
1&0&0\\
0&1&0
\end{pmatrix}\in GL(3,\mathbb F_2).
\]
Its characteristic polynomial is \(x^3+x^2+1\) over \(\mathbb F_2\). This cubic has no root in \(\mathbb F_2\), hence is irreducible. Since every nonzero element of \(\mathbb F_8\) has order dividing seven and \(\bar M\ne I\), \(\bar M\) has order exactly seven. It is therefore a Singer cycle in \(GL(3,2)\): it acts regularly on the seven nonzero vectors of \(\mathbb F_2^3\).

This gives a precise bridge:
- over \(\mathbb F_2\), the reduction is a finite-order Singer symmetry;
- over \(\mathbb R\), the integral lift is not finite order and has a nontrivial metric distortion.

The finite Singer action and the real metric dynamics are two realizations of the **same integer matrix**, in different characteristics. They must not be conflated.

## 2. The golden ratio is in the Euclidean metric distortion

The Euclidean metric distortion of \(M\) is encoded by its Gram matrix:
\[
G=M^TM=
\begin{pmatrix}
2&0&1\\
0&1&0\\
1&0&1
\end{pmatrix}.
\]
The middle coordinate is an invariant unit direction. On the first and third coordinates the block is
\[
B=\begin{pmatrix}2&1\\1&1\end{pmatrix},
\qquad
\det(xI-B)=x^2-3x+1.
\]
With \(\varphi=(1+\sqrt5)/2\), the two roots are \(\varphi^2\) and \(\varphi^{-2}\). Consequently
\[
\operatorname{spec}(G)=\{\varphi^2,1,\varphi^{-2}\},
\qquad
\operatorname{SingVal}(M)=\{\varphi,1,\varphi^{-1}\}.
\]
The orthonormal principal directions can be chosen proportional to
\[
v_+=(1,0,\varphi^{-1}),\quad
v_0=(0,1,0),\quad
v_-=(1,0,-\varphi).
\]
Thus the unit sphere is sent to an ellipsoid with semiaxes
\(\varphi,1,\varphi^{-1}\). Since \(\det M=-1\), the volume is preserved: the expansion and contraction compensate.

**Geometric meaning:** the golden ratio is not an eigenvalue of the supergolden recurrence matrix. It is the exact singular-value scale of its Euclidean integral lift.

## 3. Relation to Singer anisotropy

The finite-field Singer cycle has order seven, while its chosen integral lift is not an orthogonal transformation of the standard Euclidean metric. In particular, finite-order behavior after reduction modulo two does not imply Euclidean isometry before reduction.

The relevant metric defect is
\[
G-I=M^TM-I=
\begin{pmatrix}
1&0&1\\
0&0&0\\
1&0&0
\end{pmatrix}.
\]
It is nonzero and records the failure of this lift to preserve the standard Euclidean quadratic form.

For a specified Singer action \(\sigma\) on a real vector space \(V\), the induced action on quadratic forms is
\[
(\sigma\cdot Q)(x)=Q(\sigma^{-1}x).
\]
The invariant/an-isotropic decomposition is meaningful only after the real representation and its metric have been specified. One must not identify the matrix \(M\) over \(\mathbb R\) with the order-seven operator \(\bar M\) over \(\mathbb F_2\), nor infer that \(\varphi^{\pm2}\) are automatically eigenvalues of a Singer-character component. The exact statement established here is the common integral lift and its Gram spectrum.

A future equivariant comparison should specify:
1. the real representation carrying the Singer action;
2. the chosen positive-definite metric;
3. the induced representation on \(\operatorname{Sym}^2(V^*)\);
4. the invariant projector and the anisotropic complement;
5. the precise intertwiner relating that representation to the real lift \(M\).

Only then can one test whether the golden principal directions lie in a particular Singer-isotypic component.

## 4. Supergolden and golden scales are different algebraic data

The supergolden number satisfies
\[
\Psi^3=\Psi^2+1,
\]
whereas the golden ratio satisfies
\[
\varphi^2=\varphi+1.
\]
The former is the dominant eigenvalue of \(M\); the latter is obtained from the singular values of \(M\). This is a dynamical/metric distinction, not a direct algebraic identity \(\varphi=f(\Psi)\).

The complex conjugate eigenvalues of \(M\) have modulus \(\Psi^{-1/2}\), since \(|\det M|=1\). This is a separate contraction statement and should not be confused with the singular contraction \(\varphi^{-1}\).

## 5. PSU–Anti-Twin: proposed test, not a result

For a two-sheet operator
\[
\mathcal K=\begin{pmatrix}K_+&T\\T^*&K_-\end{pmatrix}
\]
and a specified Anti-Twin involution \(J\), compute
\[
\mathcal D_J=J\mathcal KJ^{-1}-\mathcal K.
\]
The present \(3\times3\) calculation does not define \(K_\pm\), \(T\), or \(J\), and therefore proves no PSU spectral splitting and no physical golden scale.

The next valid test is to construct the real Singer representation and its quadratic-form action explicitly, then compare its invariant/an-isotropic decomposition with the Gram tensor \(G\). A separate, geometry-derived two-sheet operator is required for the PSU question.

## 6. Epistemic ledger

- **EXACT_CERTIFICATE:** \(p_M(x)=x^3-x^2-1\); \(\bar M\) has order seven in \(GL(3,2)\); \(G=M^TM\); \(\operatorname{spec}(G)=\{\varphi^2,1,\varphi^{-2}\}\); singular values \(\{\varphi,1,\varphi^{-1}\}\); \(\det M=-1\).
- **INTERPRETATION:** one integral matrix has a Singer-cycle reduction modulo two and a golden anisotropic Euclidean metric lift.
- **OPEN:** placement of the golden directions in Singer-isotypic components; compatibility with \(H_4\), the 600-cell or Jessen geometry; any derivation of PSU–Anti-Twin spectra or vacuum energy.

## Reproduction

Run:
\`python3 scripts/audits/singer_supergolden_golden_metric.py\`

The audit uses only the Python standard library and exact integer arithmetic for the finite-field and matrix identities.