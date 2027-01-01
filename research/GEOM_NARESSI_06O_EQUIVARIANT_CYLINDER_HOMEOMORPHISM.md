# GEOM-NARESSI-06O — Explicit equivariant homeomorphism: quadric cut torus to spectator cube belt

**Parent:** PR #2028, GEOM-NARESSI-06.  
**Cross-reference:** PR #2030, GEOM-NARESSI-29/30.  
**Depends on:** 06M (quadric torus normal form) and 29 (punctured spectator cube).  
**Status:** explicit piecewise-linear equivariant homeomorphism; abstract logical-bundle extension.

## 1. The two cylinders

From 06M, cutting the negative quadric torus along its primitive conic \(C\) gives
\[
A_Q=[0,1]_s\times S^1_t,
\qquad C\text{ is the cut locus }s=0\sim1.
\]
The reflection is
\[
\sigma(s,t)=(s,-t).
\]

From GEOM-NARESSI-29, removing the two opposite faces \(x_3=0,1\) from the spectator cube leaves the side belt
\[
A_B=\partial[0,1]^2\times[0,1]_{x_3},
\]
with reflection
\[
\rho(x_1,x_2,x_3)=(x_2,x_1,x_3).
\]
The two boundary circles of this cylinder are precisely the square perimeters at \(x_3=0\) and \(x_3=1\).

## 2. An explicit perimeter parametrization

Let \(q\in\mathbb R/4\mathbb Z\) be perimeter arclength on the unit square, starting at \((0,0)\) and moving along the bottom, right, top, and left sides. Define
\[
p(q)=
\begin{cases}
(q,0),&0\le q\le1,\\
(1,q-1),&1\le q\le2,\\
(3-q,1),&2\le q\le3,\\
(0,4-q),&3\le q\le4.
\end{cases}
\]
The endpoint values at \(q=0,4\) agree, so \(p\) is a continuous piecewise-linear homeomorphism
\[
p:\mathbb R/4\mathbb Z\longrightarrow\partial[0,1]^2.
\]
The diagonal coordinate swap acts on perimeter arclength by
\[
p(-q)=\operatorname{swap}(p(q)),
\qquad -q\text{ taken modulo }4.
\]
This follows directly on each of the four sides; equivalently, both sides are piecewise affine and agree at the four breakpoints \(q=0,1,2,3\).

## 3. The equivariant homeomorphism

Since \(q=4t\pmod4\) for \(t\in\mathbb R/\mathbb Z\), set
\[
\boxed{
F:A_Q\longrightarrow A_B,\qquad
F(s,t)=\bigl(p(4t),s\bigr).
}
\]
Here the first entry is the ordered pair \((x_1,x_2)\), and the last entry is \(x_3\).

It is a homeomorphism because it is the product of the circle homeomorphism \(t\mapsto p(4t)\) and the identity on the interval. Its inverse is
\[
F^{-1}\bigl((x_1,x_2),x_3\bigr)
=\left(x_3,\frac{p^{-1}(x_1,x_2)}4\right).
\]

The boundary correspondence is exact:
\[
s=0\longmapsto x_3=0,\qquad
s=1\longmapsto x_3=1.
\]
Thus the two banks of the cut along \(C\) map to the two boundary loops surrounding the removed opposite faces.

Most importantly,
\[
\begin{aligned}
F(\sigma(s,t))
 &=F(s,-t)\\
 &=\bigl(p(-4t),s\bigr)\\
 &=\bigl(\operatorname{swap}(p(4t)),s\bigr)\\
 &=\rho(F(s,t)).
\end{aligned}
\]
Therefore
\[
\boxed{F\circ\sigma=\rho\circ F.}
\]
This is an explicit \(C_2\)-equivariant PL homeomorphism, not merely an abstract classification of cylinders.

## 4. Infinite-dihedral action and the logical doublet

Let \(\gamma:t\mapsto t+1\) be the generator of the cylinder fundamental group. The reflection sends \(\gamma\) to \(\gamma^{-1}\). On the PR #2013 logical doublet, freeze
\[
X_M=-\sigma_x,\qquad
U_\gamma=iZ_M=\operatorname{diag}(-i,i).
\]
Then
\[
X_M^2=I,\qquad U_\gamma^2=-I,\qquad
X_MU_\gamma X_M^{-1}=U_\gamma^{-1}.
\]
This is the exact linear representation of
\[
D_\infty=\langle\gamma,r\mid r^2=1,\ r\gamma r^{-1}=\gamma^{-1}\rangle.
\]

There is now a canonical *abstract product-bundle extension* of the base homeomorphism. Give both trivial bundles the same logical fibre \(\mathcal H_{\rm log}\), with lifted involutions
\[
\widehat\sigma_Q(s,t,v)=(s,-t,X_Mv),
\]
\[
\widehat\rho_B((x_1,x_2),x_3,v)
=((x_2,x_1),x_3,X_Mv).
\]
Then \(\widehat F=F\times I_{\mathcal H_{\rm log}}\) satisfies
\[
\widehat F\circ\widehat\sigma_Q
=\widehat\rho_B\circ\widehat F.
\]
The loop holonomy \(U_\gamma\) is compatible with this lifted reflection by the displayed conjugation identity.

This extension is a mathematically consistent equivariant local-system model. It does **not** derive the fibre action \(X_M\) from a microscopic spectator-cube Hamiltonian or from the BB-31 binocular exchange. In particular, the physical bundle lift over the geometric reflection remains OPEN.

## 5. What this closes — and what it does not

**PROVED:** the cut quadric torus and the punctured spectator side belt are explicitly \(C_2\)-equivariantly PL-homeomorphic, with the conic cut banks matched to the two removed-face boundary loops.

**EXACT_CERTIFICATE:** the perimeter parametrization, the reflection intertwining identity, and the Gaussian-integer logical matrices are checked by the companion audit and regression tests.

**PROVED (abstract model):** the product-bundle lift with fibre \(X_M\) intertwines the two base reflections, and \(U_\gamma=iZ_M\) satisfies the infinite-dihedral relation.

**OPEN:** derive the physical fibre reflection from the spectator geometry; derive the edgewise connection from BGN/Q6/BB-31 data; identify the Heawood–Fano cellulation with this quadric torus in a way that sends a specified Heawood cycle to \(C\); construct a Fano-incidence-preserving map from the finite \(Q_6\) incidence complex; establish a physical protected braid or gate.

## 6. Guardrails

1. The homeomorphism is between cylinders obtained after cutting/puncturing; it is not a homeomorphism from a torus to a Möbius band.
2. The equivariant product-bundle lift uses the already specified logical matrix \(X_M\); it does not prove that the base geometry dynamically induces that matrix.
3. The Spin lift \(U_\gamma^2=-I\) is retained. It must not be replaced silently by the order-two Spin\(^c\) phase-adjusted class from 06E.
4. The Heawood torus, the quadric torus, and the finite Fano incidence complex remain distinct structured objects until an explicit cell map is constructed.
