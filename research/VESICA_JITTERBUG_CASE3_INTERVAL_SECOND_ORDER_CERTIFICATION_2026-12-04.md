# Case-3 second-order obstruction: exact and interval certificate

**Tracking issue:** #795  
**Implementation:** PR #805  
**Baseline:** merged PR #792  
**Status:** CERTIFIED FOR THE STATED IDEAL MODEL AND THE SPECIFIED INTERNAL TANGENT

## 1. Exact configuration

The certified configuration is the exact radical static candidate at
\[
\theta_C=\theta_D=\frac{2\pi}{3}.
\]
The six spherical normals simplify to
\[
\begin{aligned}
A&=(0,0,1),&
B&=(2\sqrt2/3,0,1/3),\\
C=E&=(-\sqrt2/3,\sqrt6/3,1/3),&
D=F&=(\sqrt2/3,\sqrt6/3,-1/3).
\end{aligned}
\]
The 12 shared physical DAP points are the radical coordinates in the existing Case-3 lift audit. All eight panel triangles have unit sides. Every physical edge has adjacent panel-normal dot product exactly \(1/3\).

The 20 rigid-body poses and 24 panel/DAP attachment frames are reconstructed in the algebraic number field
\[
K=\mathbb Q(\sqrt2,\sqrt3,\sqrt{42}).
\]
The implementation verifies exactly:
- every panel and DAP rotation matrix is orthogonal;
- every shared hinge point closes;
- both hinge axes align at each revolute joint;
- all panel side lengths are one;
- every DAP axis-pair cosine is \(1/3\).

Thus the base configuration is an exact zero of the stated 120-component closure map, not merely a floating-point near-zero.

## 2. Exact internal tangent and rank upper bound

Let \(J\in K^{120\times120}\) be the exact analytic closure Jacobian. Let \(G\in K^{120\times6}\) contain the six global translation/rotation modes.

The script solves a bordered algebraic system over \(K\), fixing the gauge by
\[
G^Tv=0,\qquad v_{117}=1.
\]
It then verifies by exact field arithmetic that
\[
J G=0,\qquad Jv=0,\qquad G^Tv=0,\qquad v_{117}=1.
\]
The first six rows of \(G\) have determinant one, so \(\operatorname{rank}G=6\). Since \(v\ne0\) and \(G^Tv=0\), \(v\) is independent of the six rigid modes. Therefore
\[
\dim\ker J\ge7,\qquad \operatorname{rank}J\le113.
\]

This internal tangent is an exact algebraic vector, not an SVD vector widened after the fact.

## 3. Outward-rounded interval rank certificates

All exact algebraic entries are embedded into 100-decimal-digit outward-rounded `mpmath.iv` intervals. The algebraic-number-field representation is evaluated by interval Horner arithmetic. Floating-point pivoting was used only to select the fixed row/column minors; every pivot and determinant is independently checked with interval arithmetic.

### Jacobian minor

A \(113\times113\) minor of \(J\) has determinant enclosure
\[
\begin{aligned}
\det J_{113}\in[&
-0.121528284585664535587722505241236638217641873730507582224050399531214554582934855604100626403217198373638,\\
&
-0.121528284585664535587722505241236638217641873730507582224050399531214554582934855604100626402892154332552].
\end{aligned}
\]
The interval excludes zero; the minimum absolute lower bound over elimination pivots is \(0.3781126996104664\). Hence \(\operatorname{rank}J\ge113\). Together with the exact kernel argument,
\[
\boxed{\operatorname{rank}J=113.}
\]

### Augmented minor

Let \(H=D^2F(q_0)[v,v]\), using the exact analytic directional Hessian from the same ideal revolute closure model. A \(114\times114\) minor of \([J\mid H]\) has determinant enclosure
\[
\begin{aligned}
\det [J\mid H]_{114}\in[&
-1.2235657689992575396379862454420743450832787427822291991832078136722153562723847616472746361915839850169,\\
&
-1.22356576899925753963798624544207434508327874278222919918320781367221535627238476164727463602850393547302].
\end{aligned}
\]
This interval also excludes zero; the minimum absolute lower bound over elimination pivots is \(0.4506029443212164\). Thus
\[
\operatorname{rank}[J\mid H]\ge114>\operatorname{rank}J.
\]
Consequently
\[
\boxed{H\notin\operatorname{Col}(J).}
\]

## 4. Mathematical conclusion

A twice differentiable exact motion with initial tangent \(v\) would require an acceleration \(a\) satisfying
\[
Ja+D^2F(q_0)[v,v]=0.
\]
The certified augmented-rank inequality proves that this equation has no solution. Therefore:

**There is no \(C^2\) exact-motion branch through this exact configuration with the specified internal tangent, for the ideal 20-body / 24-revolute-joint DAP model.**

This is stronger than the previous floating-point left-null projection: both the base closure and the internal tangent are exact algebraic objects, and the two rank inequalities are certified by outward-rounded interval determinants.

## 5. Reproduction

Run the following commands:

    python scripts/certify_vesica_jitterbug_case3_second_order_interval.py
    python -m unittest tests.test_vesica_jitterbug_case3_second_order_interval -v

CI:
- Push run #47347372794 — success.
- Pull-request run #47347414873 — success.
- Three certificate regression tests pass.

## 6. Scope and exclusions

- Exact/validated closure is established.
- The tangent is enclosed and satisfies all 120 linearized constraints.
- The six rigid modes are verified independently.
- A 113x113 Jacobian minor interval excludes zero.
- The rank upper bound is established structurally.
- A 114x114 augmented minor interval excludes zero.
- Every interval pivot/determinant is reproducible and excludes zero.
- Any failed enclosure returns INCONCLUSIVE, never PASS.
# Case-3 second-order obstruction: exact and interval certificate

**Tracking issue:** #795 (completed by merged PR #805)  
**Implementation:** merged PR #805  
**Baseline:** merged PR #792  
**Status:** CERTIFIED FOR THE STATED IDEAL MODEL AND THE SPECIFIED INTERNAL TANGENT

## 1. Exact configuration

The certified configuration is the exact radical static candidate at
\[
\theta_C=\theta_D=\frac{2\pi}{3}.
\]
The six spherical normals simplify to
\[
\begin{aligned}
A&=(0,0,1),&
B&=(2\sqrt2/3,0,1/3),\\
C=E&=(-\sqrt2/3,\sqrt6/3,1/3),&
D=F&=(\sqrt2/3,\sqrt6/3,-1/3).
\end{aligned}
\]
The 12 shared physical DAP points are the radical coordinates in the existing Case-3 lift audit. All eight panel triangles have unit sides. Every physical edge has adjacent panel-normal dot product exactly \(1/3\).

The 20 rigid-body poses and 24 panel/DAP attachment frames are reconstructed in the algebraic number field
\[
K=\mathbb Q(\sqrt2,\sqrt3,\sqrt{42}).
\]
The implementation verifies exactly:
- every panel and DAP rotation matrix is orthogonal;
- every shared hinge point closes;
- both hinge axes align at each revolute joint;
- all panel side lengths are one;
- every DAP axis-pair cosine is \(1/3\).

Thus the base configuration is an exact zero of the stated 120-component closure map, not merely a floating-point near-zero.

## 2. Exact internal tangent and rank upper bound

Let \(J\in K^{120\times120}\) be the exact analytic closure Jacobian. Let \(G\in K^{120\times6}\) contain the six global translation/rotation modes.

The script solves a bordered algebraic system over \(K\), fixing the gauge by
\[
G^Tv=0,\qquad v_{117}=1.
\]
It then verifies by exact field arithmetic that
\[
J G=0,\qquad Jv=0,\qquad G^Tv=0,\qquad v_{117}=1.
\]
The first six rows of \(G\) have determinant one, so \(\operatorname{rank}G=6\). Since \(v\ne0\) and \(G^Tv=0\), \(v\) is independent of the six rigid modes. Therefore
\[
\dim\ker J\ge7,\qquad \operatorname{rank}J\le113.
\]

This internal tangent is an exact algebraic vector, not an SVD vector widened after the fact.

## 3. Outward-rounded interval rank certificates

All exact algebraic entries are embedded into 100-decimal-digit outward-rounded mpmath.iv intervals. The algebraic-number-field representation is evaluated by interval Horner arithmetic. Floating-point pivoting was used only to select the fixed row/column minors; every pivot and determinant is independently checked with interval arithmetic.

### Jacobian minor

A \(113\times113\) minor of \(J\) has determinant enclosure
\[
\begin{aligned}
\det J_{113}\in[&
-0.121528284585664535587722505241236638217641873730507582224050399531214554582934855604100626403217198373638,\\
&
-0.121528284585664535587722505241236638217641873730507582224050399531214554582934855604100626402892154332552].
\end{aligned}
\]
The interval excludes zero; the minimum absolute lower bound over elimination pivots is \(0.3781126996104664\). Hence \(\operatorname{rank}J\ge113\). Together with the exact kernel argument,
\[
\boxed{\operatorname{rank}J=113.}
\]

### Augmented minor

Let \(H=D^2F(q_0)[v,v]\), using the exact analytic directional Hessian from the same ideal revolute closure model. A \(114\times114\) minor of \([J\mid H]\) has determinant enclosure
\[
\begin{aligned}
\det [J\mid H]_{114}\in[&
-1.2235657689992575396379862454420743450832787427822291991832078136722153562723847616472746361915839850169,\\
&
-1.22356576899925753963798624544207434508327874278222919918320781367221535627238476164727463602850393547302].
\end{aligned}
\]
This interval also excludes zero; the minimum absolute lower bound over elimination pivots is \(0.4506029443212164\). Thus
\[
\operatorname{rank}[J\mid H]\ge114>\operatorname{rank}J.
\]
Consequently
\[
\boxed{H\notin\operatorname{Col}(J).}
\]

## 4. Mathematical conclusion

A twice differentiable exact motion with initial tangent \(v\) would require an acceleration \(a\) satisfying
\[
Ja+D^2F(q_0)[v,v]=0.
\]
The certified augmented-rank inequality proves that this equation has no solution. Therefore:

**There is no \(C^2\) exact-motion branch through this exact configuration with the specified internal tangent, for the ideal 20-body / 24-revolute-joint DAP model.**

This is stronger than the previous floating-point left-null projection: both the base closure and the internal tangent are exact algebraic objects, and the two rank inequalities are certified by outward-rounded interval determinants.

## 5. Reproduction

Run the following commands:

    python scripts/certify_vesica_jitterbug_case3_second_order_interval.py
    python -m unittest tests.test_vesica_jitterbug_case3_second_order_interval -v

CI:
- Push run #47347372794 — success.
- Pull-request run #47347414873 — success.
- Three certificate regression tests pass.

The merged implementation is in PR #805.

## 6. Scope and exclusions

The theorem is local to the stated exact configuration, exact tangent, and ideal DAP/revolute-joint closure equations. It is not a global rigidity theorem. It does not exclude other tangent directions at other configurations, disconnected branches, or other static realizations. It does not certify collision clearance, panel thickness, manufacturing tolerances, loads, or dynamic behaviour.
