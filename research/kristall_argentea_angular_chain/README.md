# Kristall–Argentea: exact angular chain 22.5°–45°–90°

**Status:** exact local identities established; global panel/joint kinematics remains open.

## 1. Scope and epistemic status

This note formalizes the algebraic bridge between the three angles and the silver ratio. It deliberately does **not** claim that these identities alone prove a deployable or closed Kristall–Argentea mechanism.

- **PROVED (exact algebra):** the half-angle identity linking 22.5° and 45°.
- **PROVED (exact algebra):** the silver ratio and its reciprocal are the corresponding tangent and cotangent.
- **PROVED (Euclidean geometry):** the 45°–45°–90° local triangle has side ratio 1:1:√2.
- **OPEN:** derivation of these local ratios from the complete Kristall incidence/joint constraints, global compatibility, continuous motion, and cycle closure.

## 2. Exact angular identities

Let
\[
\theta=\frac{\pi}{4},\qquad \frac{\theta}{2}=\frac{\pi}{8}.
\]
The tangent half-angle formula gives
\[
\tan\frac{\theta}{2}
=\frac{\sin\theta}{1+\cos\theta}
=\frac{\sqrt2/2}{1+\sqrt2/2}
=\frac{1}{1+\sqrt2}
=\sqrt2-1.
\]
Therefore
\[
\boxed{\tan(22.5^\circ)=\sqrt2-1},\qquad
\boxed{\cot(22.5^\circ)=1+\sqrt2}.
\]

Define the silver ratio
\[
\delta_S=1+\sqrt2.
\]
Then
\[
\delta_S^{-1}=\sqrt2-1,\qquad
\boxed{\tan(22.5^\circ)=\delta_S^{-1}},\qquad
\boxed{\cot(22.5^\circ)=\delta_S}.
\]
Also
\[
\delta_S-\delta_S^{-1}=2,\qquad
\delta_S^2=2\delta_S+1.
\]
These are identities in \(\mathbb Q(\sqrt2)\), not numerical approximations.

## 3. The 45°–90° right-triangle certificate

For a right isosceles triangle with legs \(a,a\), Pythagoras gives
\[
h^2=a^2+a^2=2a^2,\qquad h=a\sqrt2.
\]
Its acute angles are both \(45^\circ\), and its angle sum is
\[
45^\circ+45^\circ+90^\circ=180^\circ.
\]
After normalizing \(a=1\), the exact side ratio is
\[
\boxed{1:1:\sqrt2}.
\]
Thus the local 45° geometry supplies the same quadratic field \(\mathbb Q(\sqrt2)\) as the silver ratio.

## 4. A normalized coordinate realization

Take orthonormal vectors \(e_1,e_2\) in a Euclidean plane. The rays
\[
u=e_1,\qquad v=e_2
\]
are perpendicular, so \(\angle(u,v)=90^\circ\). The unit bisector
\[
b=\frac{e_1+e_2}{\sqrt2}
\]
satisfies
\[
\angle(u,b)=\angle(b,v)=45^\circ.
\]
Bisecting the first 45° sector gives the unit ray
\[
c=\cos(\pi/8)e_1+\sin(\pi/8)e_2.
\]
Its slope in this chart is
\[
\frac{c\cdot e_2}{c\cdot e_1}
=\tan(\pi/8)=\delta_S^{-1}.
\]
This is an exact coordinate model of the angular subdivision
\[
90^\circ\longrightarrow45^\circ\longrightarrow22.5^\circ.
\]
The reverse order is the requested 22.5°–45°–90° chain.

## 5. Kristall and Argentea: what is and is not identified

The Kristall side of the proposed bridge is the local orthogonal/right-isosceles geometry and its incidence realization. The Argentea side is the exact metric parameter \(\delta_S=1+\sqrt2\). The equations above show that the half-angle slope is the reciprocal silver ratio.

This identifies a common exact number field and a compatible local angular chart. It does **not** yet establish that a specific Kristall panel edge, hinge, diagonal, or DAP variable must have length ratio \(\delta_S\). That requires deriving the ratio from the actual mechanism constraints, with the panel labels and joint incidences fixed.

## 6. Required global kinematic certificate

Let \(q\) denote all independent panel/joint coordinates and let
\[
F(q)=0
\]
be the complete system of closure and joint constraints. A full result must provide:

1. **Constraint provenance:** an explicit definition of every component of \(q\) and \(F\), tied to the Kristall–Argentea panel/joint graph.
2. **Algebraic derivation:** prove from \(F(q)=0\), rather than impose as an input, the occurrence of \(\delta_S\) or \(\delta_S^{-1}\).
3. **Local mobility:** determine the exact rank of the constraint Jacobian \(DF(q)\) at the claimed configurations, accounting for rigid motions and dependent constraints.
4. **Finite motion:** exhibit a continuous nonconstant path \(q(t)\) satisfying \(F(q(t))=0\) throughout its domain, or prove that no such path exists.
5. **Global closure:** prove return to the initial configuration, including orientation/sign data and every hinge compatibility condition.
6. **Independent checks:** exact symbolic residuals and, separately, numerical sampling as diagnostics only.

Until these are supplied, the global kinematic status remains **OPEN**. In particular, the number 48 of combinatorial graph isomorphisms, if used to relabel two panel–DAP graphs, is not by itself a proof of geometric or kinematic equivalence.

## 7. Conclusion

The exact bridge currently certified is
\[
\boxed{
\tan(22.5^\circ)=\sqrt2-1
=(1+\sqrt2)^{-1}
=\delta_S^{-1}
}
\]
together with the right-isosceles certificate \(1:1:\sqrt2\) and orthogonality at 90°.

The next theorem is not another trigonometric identity: it is the derivation of this ratio from the complete Kristall–Argentea joint equations, followed by an exact rank and finite-motion/closure analysis.
