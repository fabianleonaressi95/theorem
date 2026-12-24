# T321 — Full finite-pose lift of the Stachel \(M_O\) branch

## Result and scope

The analytical Stachel construction lifts to a finite one-parameter family
\[
\Phi_O:(0,1)\longrightarrow SE(3)^{20}
\]
of **20 rigid-body poses**: eight triangular panel links and twelve binary DAP links. Every one of the 24 panel–DAP revolute incidences is satisfied along this family.

This is the finite-pose curve on the \(M_O\) branch. It is not the still-open global continuation from \(M_O\) to \(M_T\).

## Explicit pose construction

Put
\[
Q(t)=3t^2-3t+1,\qquad 0<t<1.
\]
For each signed face label \(s=(s_x,s_y,s_z)\in\{\pm1\}^3\), the panel vertices are
\[
\begin{aligned}
v_0(s,t)&=((1-t)s_x,\;t s_y,\;0)/\sqrt{2Q(t)},\\
v_1(s,t)&=(0,\;(1-t)s_y,\;t s_z)/\sqrt{2Q(t)},\\
v_2(s,t)&=(t s_x,\;0,\;(1-t)s_z)/\sqrt{2Q(t)}.
\end{aligned}
\]
The three side lengths are identically one because
\[
\|v_1-v_0\|^2=\|v_2-v_1\|^2=\|v_0-v_2\|^2=1.
\]
The panel origin is its centroid. An oriented orthonormal frame is obtained from its first edge and outward unit normal; hence every panel has an explicit pose in \(SE(3)\).

There are twelve signed coordinate edges, indexed by \(i<j\) and signs \((s_i,s_j)\). Their DAP joint point is
\[
p_{ij}(t)=
\frac{(1-e)s_i\,e_i+e s_j\,e_j}{\sqrt{2Q(t)}},
\quad
e=\begin{cases}1-t,&(i,j)=(0,2),\\t,&\text{otherwise.}\end{cases}
\]
The two incident panel labels differ in the unused sign \(s_k=\pm1\). Their outward unit normals \(n_+(t),n_-(t)\) are the two revolute-axis directions of that DAP. Both axes pass through the same point \(p_{ij}(t)\). The angle is constant:
\[
n_+(t)\cdot n_-(t)=\frac13,
\qquad
\angle(n_+,n_-)=\arccos(1/3).
\]
A DAP body frame is obtained by taking its first axis as the first frame vector, the normalized component of the second axis orthogonal to the first as the second, and their cross product as the third. This gives an explicit DAP pose in \(SE(3)\).

For each of the 24 panel–DAP incidences, the panel's local joint point and axis transform to exactly the same world line as the corresponding DAP-local point and axis. Thus the five revolute constraints (three point-coincidence and two angular) hold by construction. Since \(Q(t)>0\) on the real line, all normalizations are nonsingular and the pose family is smooth on \((0,1)\).

## Relation to the exact Jacobian result

T320 establishes
\[
\operatorname{rank}J(t)=113,\qquad \dim\ker J(t)=7
\quad(0<t<1)
\]
for the instantaneous 120-by-120 Jacobian of this branch. Six kernel directions are global \(SE(3)\) motions; the remaining direction is the non-rigid tangent to \(\Phi_O\).

T321 adds an executable dense regression of the finite pose lift and its tangent residual. The regression is numerical; the existence of the finite \(M_O\) curve follows from the explicit analytical construction above.

## What remains open

The endpoint branch \(M_T\) has four distinct tetrahedral support planes, each carrying a pair of coincident panels with opposite material normals. The \(M_O\) branch has eight distinct panel support planes. The prior T312/T315 endpoint and incidence audits obstruct a direct labelled endpoint identification, but do not rule out a route through another branch or a singular stratum.

The next global problem is therefore to solve the full nonlinear revolute-constraint variety, with pose variables in \(SE(3)^{20}\), and determine whether a connected component or singular branch joins the \(M_O\) family to the \(M_T\) family. T321 does **not** claim that connection.

## Reproduction

    python scripts/audits/t321_full_mo_pose_curve.py

CI installs NumPy and checks 1001 parameter samples, all 24 revolute incidences, pose continuity between adjacent samples, and seven tangent/Jacobian samples.

## Epistemic labels

- **ANALYTIC:** explicit finite \(M_O\) pose family satisfying all ideal revolute incidences.
- **EXACT (T320):** constant instantaneous Jacobian rank 113 on \(0<t<1\).
- **NUMERIC (T321 regression):** dense pose residual and tangent checks.
- **OPEN:** nonlinear global continuation from \(M_O\) to \(M_T\), including any singular branch switch; physical/CAD tolerances and dynamics.
