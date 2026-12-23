# T312 — Continuous 2π panel loop and SU(2) lift

## Result

The T307 parametrized panel can be continued from its ordinary interval to a complete 2π loop. For each of the eight oriented tetrahedral axes, the three labelled vertices return to their initial positions. The continuous rotational lift
\[
q_u(\gamma)=\cos(\gamma/2)+n_u\sin(\gamma/2)\in SU(2),\quad n_u=u/\sqrt3,
\]
satisfies
\[
q_u(0)=+1,\qquad q_u(2\pi)=-1,\qquad q_u(4\pi)=+1.
\]
This is an exact Spin(3) lift of the stated panel-frame path. It does not prove that the complete bar-and-joint linkage mechanically realizes this full loop.

## 1. Panel coordinates

For edge length L and an orthonormal frame (e1,e2,n), the three vertices are
\[
P_j(\gamma)=\frac{L}{\sqrt3}\big(e_1\cos(\gamma+2\pi j/3)+e_2\sin(\gamma+2\pi j/3)\big)
+L\sqrt{\frac23}n\cos\gamma,\quad j=0,1,2.
\]
Every coordinate is a linear combination of sin(gamma) and cos(gamma), hence
\[
P_j(\gamma+2\pi)=P_j(\gamma),\qquad P_j(\gamma+\pi)=-P_j(\gamma).
\]
Subtracting adjacent vertices and using their 120-degree azimuth separation gives edge length L identically. Therefore each parametrized labelled panel is a closed loop over 2π.

## 2. Continuous quaternion lift

The in-plane frame rotates by gamma about n. Its lift from +1 is
\[
q_u(\gamma)=\left(\cos\frac\gamma2,n_x\sin\frac\gamma2,n_y\sin\frac\gamma2,n_z\sin\frac\gamma2\right).
\]
The quaternion action v -> q v q^{-1} rotates the initial radial direction by gamma. Thus the projected frame returns after 2π while its lift changes sign. It returns to +1 after 4π. This is the standard nontrivial loop in SO(3), not a claim that a triangle is a physical spin-1/2 particle.

## 3. Rational chart and monodromy

With t=tan(gamma/2),
\[
\cos\gamma=\frac{1-t^2}{1+t^2},\quad \sin\gamma=\frac{2t}{1+t^2},\quad
q_u(t)=\frac{(1-t^2,2tn_x,2tn_y,2tn_z)}{1+t^2}.
\]
The chart transition through infinity is essential. The projected rotation closes there, but the continuous lift moves to the other sheet. Identifying both ends of this chart as the same quaternion would erase the monodromy.

## 4. Audit

The standard-library script scripts/audits/t312_continuous_panel_spin_monodromy.py checks all eight oriented panels over 2,401 samples of [0,2π], including 57,624 edge instances, quaternion normalization, and the frame action. The endpoint signs follow exactly from the half-angle formula; sampled residuals are numerical.

Run:
    python3 scripts/audits/t312_continuous_panel_spin_monodromy.py

## 5. Epistemic labels

- PROVED_FROM_STATED_PARAMETRIZATION: panel coordinates, constant edge lengths and 2π/π periodicity.
- EXACT_ANALYTIC_IDENTITY: continuous SU(2) lift and endpoint signs +1 -> -1 -> +1.
- NUMERIC: finite-grid audit of all eight panels.
- OPEN: whether all panels and hinges assemble into the same closed mechanical linkage throughout this loop.
- NOT_CLAIMED: a global GL(3,2) lift or a physical spin-1/2 interpretation.

## References

- Robert W. Gray, The Jitterbug Motion (2002), pp. 4–11: https://rwgrayprojects.com/rbfnotes/polyhed/jitterbug/paper01/jbCurve.pdf
- Joseph D. Clinton, Intersecting Cylinders and the Jitterbug, BRIDGES 2004: https://archive.bridgesmathart.org/2004/bridges2004-345.pdf
