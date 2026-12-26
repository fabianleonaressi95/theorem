# Vesica–triphase–icosahedral geometry and the Q6 comparison

**Prepared:** 26 December 2026  
**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN) / RIFOR  
**Related work:** Pellis Functions / Golden Spheres Resonance; Q6 antipodal and spectral audits  
**Status:** exact finite-dimensional lemmas are separated below from exploratory representation-theoretic and physical questions. This note does **not** claim a derivation of the fine-structure constant.

## 1. Scope and epistemic status

This note records a Cartesian model joining:

1. a vesica-piscis lens and a balanced three-phase configuration;
2. the twelve vertices of a regular icosahedron on the unit sphere;
3. the antipodal involution;
4. a spectral comparison with the six-cube Q6.

The purpose is to formulate reproducible finite-dimensional calculations. No physical interpretation is assumed.

Labels used here:

- **PROVED:** follows from the definitions and the displayed algebra.
- **EXACT_CERTIFICATE:** a finite exact matrix identity or characteristic polynomial.
- **CONDITIONAL:** depends on an explicitly stated choice or normalization.
- **NUMERIC:** numerical evidence only.
- **OPEN:** requires a further proof or computation.

## 2. Vesica and the balanced three-phase configuration

Let the two closed unit discs in the Euclidean plane be centred at
\[
c_- = (-1/2,0),\qquad c_+=(1/2,0).
\]
Their intersection is the lens
\[
\mathcal V=\{(x,y):(x+1/2)^2+y^2\leq1,\ (x-1/2)^2+y^2\leq1\}.
\]
The circle intersections are \((0,\pm\sqrt3/2)\).

Define three unit phase vectors
\[
u_k=(\cos(2\pi k/3),\sin(2\pi k/3)),\qquad k=0,1,2,
\]
and their half-scale representatives \(q_k=u_k/2\). Explicitly,
\[
q_0=(1/2,0),\quad
q_1=(-1/4,\sqrt3/4),\quad
q_2=(-1/4,-\sqrt3/4).
\]
Each \(q_k\) lies in \(\mathcal V\), and
\[
q_0+q_1+q_2=0.
\]
The unit-vector Gram matrix and the scaled Gram matrix are
\[
G_3=(u_k\cdot u_l)_{k,l}
=\begin{pmatrix}1&-1/2&-1/2\\-1/2&1&-1/2\\-1/2&-1/2&1\end{pmatrix},
\qquad
G_q=\frac14G_3.
\]
The cycle-graph Laplacian is
\[
L_3=\begin{pmatrix}2&-1&-1\\-1&2&-1\\-1&-1&2\end{pmatrix},
\qquad G_3=L_3/2.
\]
Thus \(\operatorname{Spec}(G_3)=\{0,3/2,3/2\}\) and \(\operatorname{Spec}(L_3)=\{0,3,3\}\). The zero mode is the balanced phase relation. **PROVED.**

The planar antipodal map sends \(\{q_0,q_1,q_2\}\) to the distinct set \(\{-q_0,-q_1,-q_2\}\); it does not preserve the original three-point set. The union is a six-direction, two-triad configuration. **PROVED.**

## 3. Cartesian icosahedron adapted to a fivefold axis

Put
\[
\varphi=(1+\sqrt5)/2,\qquad N=\sqrt{1+\varphi^2}=\sqrt{\varphi+2}.
\]
Use the orthonormal frame
\[
e_1=(1,0,0),\quad
e_2=(0,\varphi,-1)/N,\quad
e_3=(0,1,\varphi)/N.
\]
The standard icosahedral vertex set is
\[
\mathcal W=\frac1N\left\{
(0,\pm1,\pm\varphi),\ (\pm1,\pm\varphi,0),\ (\pm\varphi,0,\pm1)
\right\}.
\]
It lies on \(S^2\). Relative to the \(e_3\)-axis it consists of two poles \(\pm e_3\) and two regular pentagonal rings at heights \(\pm1/\sqrt5\), each of radius \(2/\sqrt5\). Hence the vertex count is \(1+5+5+1=12\). **PROVED** by direct substitution.

For any vertex ordering \(w_1,\ldots,w_{12}\), define the frame operator
\[
S=\sum_{i=1}^{12}w_iw_i^T.
\]
Direct sign-pair cancellation in the displayed coordinates gives
\[
\boxed{S=4I_3.}
\]
This is an exact tight-frame identity. **EXACT_CERTIFICATE.**

Embed the vesica plane into \(\mathbb R^3\) using \(e_1,e_2\), and write
\[
p_k=\cos(2\pi k/3)e_1+\sin(2\pi k/3)e_2,\qquad q_k=p_k/2.
\]
Define the \(3\times12\) cross-Gram matrix \(D\) by \(D_{ki}=q_k\cdot w_i\). Then
\[
DD^T=\left(q_k^TSq_l\right)_{kl}
=4(q_k\cdot q_l)_{kl}
=G_3=L_3/2.
\]
In particular \(\operatorname{rank}D=2\), and its nonzero singular values are both \(\sqrt{3/2}\). **EXACT_CERTIFICATE.**

The Gram matrix of the fifteen vectors \((q_0,q_1,q_2,w_1,\ldots,w_{12})\) is positive semidefinite and has rank exactly three, since it is the Gram matrix of vectors spanning \(\mathbb R^3\). **PROVED.**

## 4. Icosahedral graph Laplacian and antipodal parity

Let \(A_I\) be the adjacency matrix of the icosahedral edge graph and
\[
L_I=5I_{12}-A_I.
\]
The graph is 5-regular. Its adjacency spectrum is
\[
5^{(1)},\quad (\sqrt5)^{(3)},\quad (-1)^{(5)},\quad
(-\sqrt5)^{(3)},
\]
so
\[
\operatorname{Spec}(L_I)=
0^{(1)},\quad (5-\sqrt5)^{(3)},\quad
6^{(5)},\quad (5+\sqrt5)^{(3)}.
\]
**EXACT_CERTIFICATE** (the characteristic polynomial is \((x-5)(x+1)^5(x^2-5)^3\) for \(A_I\)).

Let \(J_I\) be the antipodal permutation, \((J_If)(w)=f(-w)\). Since antipodal vertices have the same adjacency relations,
\[
J_I^2=I,\qquad [J_I,L_I]=0.
\]
The parity spaces each have dimension six. The restricted spectra are
\[
\operatorname{Spec}(L_I|_{H_I^+})=\{0^{(1)},6^{(5)}\},
\]
\[
\operatorname{Spec}(L_I|_{H_I^-})=
\{(5-\sqrt5)^{(3)},(5+\sqrt5)^{(3)}\}.
\]
Thus the full golden-conjugate pair lies in the antipodally odd sector. **EXACT_CERTIFICATE.**

Writing \(L_-=L_I|_{H_I^-}\), its minimal polynomial is
\[
L_-^2-10L_-+20I=0,
\]
and therefore
\[
L_-^{-1}=(10I-L_-)/20.
\]
For the two eigenvalues,
\[
5-\sqrt5=2\sqrt5\,\varphi^{-1},\qquad
5+\sqrt5=2\sqrt5\,\varphi,
\]
\[
\frac{5+\sqrt5}{5-\sqrt5}=\varphi^2,\qquad
(5-\sqrt5)(5+\sqrt5)=20.
\]
The scalar involution \(d(\lambda)=10-\lambda=20/\lambda\) exchanges the two eigenvalues. This scalar exchange does not by itself specify a canonical map between their eigenspaces. **PROVED.**

## 5. Q6 antipodal Fourier decomposition

Let \(V=(\mathbb Z_2)^6\), with antipodal translation
\[
J_6(v)=v+\mathbf1,\qquad \mathbf1=(1,1,1,1,1,1).
\]
For \(S\subseteq\{1,\ldots,6\}\), the Walsh character
\[
\chi_S(v)=(-1)^{\sum_{i\in S}v_i}
\]
satisfies
\[
J_6\chi_S=(-1)^{|S|}\chi_S.
\]
Consequently the even and odd antipodal sectors each have dimension 32. The Hamming Laplacian
\[
L_{Q_6}=6I-A_{Q_6}
\]
has eigenvalue \(2|S|\) on \(\chi_S\), and its spectrum is \(0,2,4,6,8,10,12\) with binomial multiplicities.

The equality of parity-sector dimensions (\(6+6\) for the icosahedron versus \(32+32\) for Q6) is only a comparison of involution decompositions. It is not an isomorphism, an equivalence of representations, or an intertwining theorem. **PROVED as a dimension statement; stronger identification OPEN.**

## 6. A spectral embedding candidate, and its limitation

On the odd Q6 Fourier sector define the affine operator
\[
B_Q=\left(5-\frac{3\sqrt5}{2}\right)I
+\frac{\sqrt5}{4}L_{Q_6}.
\]
It has eigenvalue \(5-\sqrt5\) on weight-one characters and \(5+\sqrt5\) on weight-five characters. This follows because \(L_{Q_6}\chi_S=2|S|\chi_S\). **EXACT_CERTIFICATE.**

The weight-one and weight-five spaces each have dimension six. Selecting any three-dimensional subspace from each produces a six-dimensional invariant subspace for \(B_Q\) whose eigenvalue multiplicities are \(3+3\), matching the dimensions of the two eigenspaces of \(L_I|_{H_I^-}\). An abstract isometry can therefore be chosen to intertwine these two self-adjoint operators.

However:
- the affine coefficients in \(B_Q\) were chosen to match the two eigenvalues;
- the choice of three-dimensional subspaces is not canonical;
- no \(A_5\)-equivariant map has been constructed;
- no compatibility with the cross-Gram matrix \(D\) has been proved.

Accordingly this is a **CONDITIONAL spectral matching**, not an independent geometric derivation or a canonical icosahedron–Q6 correspondence.

## 7. The proposed block operator

The finite symmetric block matrix
\[
\mathcal K=
\begin{pmatrix}
aL_3&gD\\
gD^T&bL_I+c(I-J_I)
\end{pmatrix}
\]
is well-defined for real parameters \(a,b,c,g\). Its symmetry guarantees a real spectrum. Positivity, parameter selection, and a physically meaningful interpretation are not automatic and remain **OPEN**. Since \(D\) has rank two, one trifase combination is uncoupled by this cross-Gram block.

The antipodal correction shifts the odd icosahedral eigenvalues by \(2c\) and leaves the even sector unchanged. A common shift generally destroys the reciprocal product-20 relation unless additional conditions are imposed.

## 8. Audit of the Pellis expression

The expression under discussion is
\[
\alpha_P^{-1}
=360\varphi^{-2}-2\varphi^{-3}+(3\varphi)^{-5}.
\]
Using \(\varphi^{-2}=2-\varphi\), \(\varphi^{-3}=2\varphi-3\), and \(\varphi^{-5}=5\varphi-8\), it equals
\[
\boxed{\frac{264373-88447\sqrt5}{486}}.
\]
This is an exact algebraic simplification of the stated expression, not a derivation of the physical fine-structure constant.

The geometric model currently supplies:
- a three-phase equilibrium relation and a rank-two Gram matrix;
- an icosahedral spectrum containing \(5\pm\sqrt5\);
- an antipodal odd sector carrying the golden-conjugate pair;
- an exact scalar ratio \(\varphi^2\).

It does **not** derive the coefficients 360, 2, 3 or the exponent 5 in the Pellis expression. In particular, 360 as a number of degrees is convention-dependent (one full turn is \(2\pi\) radians); it cannot be used as an intrinsic dimensionless geometric coefficient without an independently specified counting or normalization argument. The proposed readings of 2 as sheet number, 3 as phase number, and 5 as pentagonal order remain hypotheses, not proofs.

## 9. Next proof obligations

1. Produce exact coordinate/matrix data for \(A_I\), \(J_I\), \(D\), and verify the characteristic polynomials independently.
2. Determine the real \(A_5\)-module decomposition of the antipodally odd icosahedral vertex space and compare it with a specified action on Q6.
3. Either construct an explicit \(A_5\)-equivariant isometric embedding or prove an obstruction; do not infer equivariance from matching eigenvalues.
4. Couple the vesica-triphase block equivariantly, including the phase-plane stabilizer.
5. Establish positivity and parameter identifiability for \(\mathcal K\) without fitting the target constant.
6. Only then test whether a dimensionless invariant yields the Pellis coefficients independently.

## 10. Epistemic summary

| Claim | Status |
|---|---|
| Vesica contains the scaled balanced three-phase triple | PROVED |
| Icosahedral tight-frame identity \(\sum_iw_iw_i^T=4I_3\) | EXACT_CERTIFICATE |
| Cross-Gram identity \(DD^T=L_3/2\) | EXACT_CERTIFICATE |
| Icosahedral Laplacian spectrum and parity split | EXACT_CERTIFICATE |
| Golden ratio between \(5+\sqrt5\) and \(5-\sqrt5\) | PROVED |
| Q6 antipodal Fourier split 32+32 | PROVED |
| Canonical or \(A_5\)-equivariant icosahedron–Q6 intertwiner | OPEN |
| Derivation of the Pellis fine-structure expression from this geometry | OPEN |

**No merge is implied by this note.** The branch and pull request are for review and subsequent exact computational verification.
