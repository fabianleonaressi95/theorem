# T309 — Extended Jitterbug: algebraic audit and interfaces

**Status:** exact derivations where stated; numerical regression tests where evaluated; geometric identifications remain open.

**Scope.** This note formalizes the piecewise coordinate model supplied for the Extended Jitterbug. It does not claim that the model is identical to Kabai's eight-circle construction (T308), the Jessen polyhedron, a Vesica intersection, the 600-cell, or the PSU/Anti-Twin spacetime model.

## 1. Conventions and internal branch

Angles in the source model are in degrees. Implementations should convert to radians before evaluating trigonometric functions.

For \(0^\circ\leq\theta\leq60^\circ\) and \(180^\circ\leq\theta\leq240^\circ\), define
\[
s=\begin{cases}\theta-60^\circ,&0\leq\theta\leq60,\\
\theta-180^\circ,&180\leq\theta\leq240.
\end{cases}
\]
Then
\[
a=\frac{1}{\sqrt2}\left(\cos s+\frac{\sin s}{\sqrt3}\right),\qquad
b=\frac{1}{\sqrt2}\left(\cos s-\frac{\sin s}{\sqrt3}\right).
\]
The vertex family is given by cyclic permutations of \((\pm a,\pm b,0)\), with the sign/permutation convention inherited from the geometric source.

The supplied identities are
\[
2a^2+2b^2-2ab=1,\quad
R^2=a^2+b^2=\frac13+\frac23\cos^2s,
\]
\[
d_\triangle=\sqrt{\frac23}\cos s,\qquad
g=\sqrt2\left(\cos s-\frac{|\sin s|}{\sqrt3}\right)=2\min(a,b).
\]
The rigidity identity is an algebraic identity of these coordinates. The distance formula for \(d_\triangle\) is used on the stated angular domain, where \(\cos s\geq0\).

## 2. External branch

For \(60^\circ\leq\theta\leq180^\circ\), let \(\alpha\in[0^\circ,90^\circ]\) satisfy
\[
\sin(120^\circ-\theta)=\sqrt{\frac32}\cos(\alpha+45^\circ),
\]
and set
\[
a=\frac{\cos\alpha}{\sqrt2},\qquad
b=\frac{\sin\alpha}{\sqrt2}.
\]
The positive solution of
\[
h^2-(a+b)h-ab=0
\]
is
\[
h=\frac{a+b+\sqrt{(a+b)^2+4ab}}2.
\]
The 24 vertices are the cube-rotation orbit of \((h,a,b)\). The supplied observables are
\[
R^2=h^2+\frac12,\quad
d_\triangle^2=h^2+\frac16,\quad d_\square=h,
\]
\[
g=\min\left\{\sqrt{2(h-a)^2+4b^2},\sqrt{2(h-b)^2+4a^2}\right\}.
\]

## 3. Exact algebraic landmarks

### 3.1 Icosahedral landmark and golden ratio

At the icosahedral parameter (approximately \(\theta=37.76^\circ\)), the supplied internal coordinates give
\[
\frac ba=\varphi=\frac{1+\sqrt5}{2},
\]
not \(a/b=\varphi\), for the present naming convention. Equivalently \(a/b=1/\varphi\). The associated angle identity is
\[
\tan|s|=\frac{\sqrt3}{\varphi^3}.
\]
The ratio direction matters; exchanging the labels \(a,b\) exchanges the displayed ratio.

### 3.2 Snub-cube landmark and Tribonacci constant

Let \(t>1\) be the unique positive root of
\[
t^3=t^2+t+1.
\]
At the snub-cube landmark, the coordinate ratios are
\[
\frac ha=t,\qquad\frac ab=t,
\]
so \((h,a,b)\) is proportional to \((t,1,t^{-1})\). Consequently
\[
\tan\alpha=\frac1t,\qquad
\alpha=\arctan(1/t)
=45^\circ-\arctan\left(\frac{t-1}{t+1}\right).
\]
This is an exact algebraic characterization conditional on the supplied snub-cube coordinate relation.

### 3.3 Rhombicuboctahedral landmark and silver ratio

At \(\alpha=45^\circ\), \(a=b=1/2\). The positive root equation becomes
\[
h^2-h-\frac14=0,
\qquad h=\frac{1+\sqrt2}{2}.
\]
Therefore
\[
\boxed{\frac ha=1+\sqrt2=\delta_S}.
\]
Also
\[
R^2=h^2+\frac12=\frac{5+2\sqrt2}{4},
\qquad R=\frac12\sqrt{5+2\sqrt2}.
\]
This is an exact coordinate ratio in the external branch, not a numerical resemblance.

## 4. Branch boundaries and symmetry

At \(\theta=60^\circ\), the internal formula has \(s=0\), hence \(R=1\); the external formula has \(\alpha=0^\circ\), \(a=1/\sqrt2\), \(h=1/\sqrt2\), hence again \(R=1\). At \(\theta=180^\circ\), the external endpoint \(\alpha=90^\circ\) and the internal endpoint \(s=0\) likewise give \(R=1\).

The gap observable is branch-dependent at these endpoints: the internal formula gives \(g=\sqrt2\), while the external formula gives \(g=0\). Do not silently identify these values or describe \(g\) as a single-valued continuous function across the branch switch. The branch label is part of the observable.

The mirror operation is
\[
\theta\longmapsto240^\circ-\theta,
\]
with external coordinate action
\[
\alpha\longmapsto90^\circ-\alpha.
\]
It exchanges \(a\) and \(b\) and is an involution. This is a kinematic angular involution. It is not, without a defined full state space and operator, a proof of equivariance of the PSU Anti-Twin map.

## 5. Triangle-motion channel

The supplied triangle angles are
\[
\varphi_A=\theta,
\qquad
\varphi_B=\begin{cases}
-\theta,&0\leq\theta\leq60,\\
\theta-120,&60\leq\theta\leq180,\\
240-\theta,&180\leq\theta\leq240.
\end{cases}
\]
The function \(\varphi_B\) is continuous at both joins, with values \(-60^\circ\) and \(+60^\circ\), and slopes \(-1,+1,-1\). This is a piecewise-linear triangular-wave kinematic channel. Calling it a physical three-phase system would require a separately defined dynamics, state variables, and energy/action.

## 6. Interfaces: proved versus open

- **Exact algebraic consequences:** the silver-ratio identity at \(\alpha=45^\circ\); the positive-root formula for \(h\); the involutive label exchange under the stated mirror map; the branch endpoint radius identities.
- **Conditional on the supplied landmark parametrizations:** the Tribonacci coordinate ratios at the snub cube; the golden ratio coordinate ratio at the icosahedron.
- **Numerical regression only:** floating-point sampling of rigidity, radii, branch-angle relation, and landmark values (see the companion script).
- **Open:** a coordinate-level isometry between this Jitterbug model and T308's eight circles; a distance-preserving map to the Jessen/Vesica construction; an identification with a 600-cell or Frolov geometry; and an operator-level intertwining with PSU/Anti-Twin or Q6.

The known equality of the angle \(120^\circ\) at the rhombicuboctahedral Jitterbug landmark and the Jessen/Vesica intersection angle is only an angular coincidence until an explicit map preserving the relevant points, planes, and distances is constructed.

## 7. Reproducibility

Run: python3 scripts/audits/t309_extended_jitterbug_audit.py

The script uses only the Python standard library. Its numerical tolerances are regression checks, not substitutes for the exact derivations above.
