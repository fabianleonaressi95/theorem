# Affine-cocycle reduction for every Q6 antipodal A5 action

**Programme:** Baldi–Borgi–Guadagnuolo–Naressi (BBGN) / RIFOR  
**Related:** Pellis/Q6 notes 15–20  
**Status:** exact structural reduction; classification and enumeration of affine cocycles OPEN.

## 1. The universal problem

We seek faithful representations
\[
\rho:A_5\longrightarrow GL(V),\qquad V\cong\mathbb F_2^6,
\]
together with a nonzero invariant vector \(j\in V\), i.e. \(\rho(g)j=j\) for every \(g\). The antipodal odd sector is
\[
\mathcal A_j=\{c\in V^*:c(j)=1\},\qquad |\mathcal A_j|=32.
\]
The ordinary character of the permutation action on this affine hyperplane is
\[
\Theta_j(g)=|\operatorname{Fix}_{\mathcal A_j}(g)|.
\]
The two icosahedral irreducible characters occur with multiplicities
\[
m_3=\frac{1}{60}\left(3\Theta(1)-15\Theta(2A)
+12\varphi\Theta(5A)+12\varphi'\Theta(5B)\right),
\]
\[
m_{3'}=\frac{1}{60}\left(3\Theta(1)-15\Theta(2A)
+12\varphi'\Theta(5A)+12\varphi\Theta(5B)\right),
\]
where \(\varphi=(1+\sqrt5)/2\), \(\varphi'=(1-\sqrt5)/2\). The order-three term is zero because both 3D characters vanish on that class.

## 2. Block form with a fixed antipodal vector

Choose any vector-space complement \(C\) to \(\langle j\rangle\), not assumed invariant, and a basis beginning with \(j\). Since \(j\) is fixed, every group matrix has block form
\[
\rho(g)=
\begin{pmatrix}
1 & b_g\\
0 & A_g
\end{pmatrix},
\qquad A_g\in GL_5(2),\quad b_g\in\mathbb F_2^{1\times5}.
\]
Every odd covector has a unique form \(c=(1,x)\), with \(x\in\mathbb F_2^{1\times5}\). Under the right covector action,
\[
(1,x)\rho(g)=(1,\ b_g+xA_g).
\]
Consequently
\[
\boxed{\Theta_j(g)=
\#\{x\in\mathbb F_2^5:xA_g+b_g=x\}.}
\]
Thus the full 32-state odd-sector test is exactly a fixed-point count for an affine transformation of \(\mathbb F_2^5\). The extension data \(b_g\) cannot be discarded: it records whether the six-dimensional module splits over its invariant line.

The homomorphism condition on the block matrices is
\[
A_{gh}=A_gA_h,\qquad b_{gh}=b_h+b_gA_h
\]
for this right-action convention. Equivalently, \(b\) is a 1-cocycle for the 5D quotient action. Changing the complement changes \(b\) by a coboundary; the affine action and the fixed-point counts are unchanged up to affine conjugacy.

## 3. Composition-factor constraint

Andersen–Oliver–Ventura identify exactly three simple \(\mathbb F_2[A_5]\)-modules: the trivial module and two non-isomorphic 4D modules \(W_1,W_2\). Hence any faithful six-dimensional representation has at least one 4D composition factor. Since \(6=4+1+1\), it has exactly one 4D composition factor and two trivial composition factors.

This narrows the module problem, but it does **not** by itself imply the involution-rank hypothesis of AOV Lemma A.8: off-diagonal extension blocks can increase the rank of \(\rho(x)-I\). Therefore the three 6D modules listed after Lemma A.8 are not automatically an exhaustive list for the present problem. AOV's classification is conditional on \(\dim[x,V]=2\) for every involution.

## 4. A complete computational route

For generators \(s,t\in A_5\) with \(s^2=t^3=(st)^5=1\), enumerate pairs
\[
A_s,A_t\in GL_5(2),\qquad b_s,b_t\in\mathbb F_2^5
\]
such that the two corresponding 6-by-6 block matrices satisfy the presentation and generate a group of order 60. Quotient by simultaneous affine conjugacy in \(AGL(5,2)\). For each surviving affine action, enumerate the 32 points and compute the five class fixed-point values. The character formula above then decides both 3D multiplicities exactly.

A direct enumeration of all \(GL_5(2)\) pairs is far too large. The next implementation should therefore use the three simple-module composition-factor constraint, extension groups \(H^1(A_5,M)\), and GAP's reps package (which provides CompositionFactorsRep, FixedPoints, HomBasis, Decompose, RadicalSeries, and SocleSeries). The package documentation warns that its meataxe and hom-space routines have dimension and field-of-definition limitations; every claimed classification must include independent checks.

## 5. Immediate candidate families

The already audited families are:
- \(W_1\oplus\mathbb F_2^2\) and \(W_2\oplus\mathbb F_2^2\);
- the three AOV indecomposable 6D modules satisfying the involution-rank hypothesis.

Still to be enumerated:
- all extension classes 0→1→V→Q→0 for the four possible 5D quotient types Q;
- quotient identifications under Aut_A5(Q) and rescaling of the fixed line.

## 6. Epistemic status

| Claim | Status |
|---|---|
| Odd sector is an affine 5-space and \(\Theta_j(g)\) is its affine fixed-point count | PROVED |
| Faithful 6D modules have composition factors (4,1,1) | PROVED from the list of simple modules |
| Every 5D quotient Q=V/⟨j⟩ satisfies AOV's involution-rank hypothesis | PROVED: square-zero rank bound plus the 4D factor |
| At most four 5D quotient types need be considered | PROVED from AOV Lemma A.8 and its dimension-5 indecomposable count |
| AOV's three 6D modules exhaust all faithful 6D modules with fixed \(j\) | FALSE / not implied |
| Both icosahedral multiplicities vanish for the three audited AOV 6D modules | EXACT_CHARACTER_CERTIFICATE |
| Universal vanishing for all faithful actions fixing \(j\) | OPEN |
