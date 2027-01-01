# GEOM-BB-32 — Exchange-compatible Q6 transport of the binocular 4-form

## 1. Question

GEOM-BB-31 constructs a nonzero 4-form
\[
\Xi_{\rm bino}=\frac19e_{0123}+\frac49e_{0124}
-\frac89e_{0125}-e_{0345}
\]
fixed by the order-four Majorana exchange
\[
E=\begin{pmatrix}0&M\\-M&0\end{pmatrix},\qquad E^2=-I_6.
\]
The next question is not whether this form is constant in one basis, but whether it is transported covariantly by the discrete connection on the cubical complex Q6.

This dossier uses the already documented two-coordinate spherical chart on Q6. It does **not** claim a canonical map Q6 to the sphere or a full Fano-equivariant connection.

## 2. Exchange-compatible edge connection

Let \(R_e\in SO(3)\) be the left-channel edge transport. Define the right-channel transport by conjugation with the fixed T306/binocular matrix M:
\[
U_e=\operatorname{diag}(R_e,MR_eM),\qquad M^T=M,\quad M^2=I.
\]
Then
\[
EU_e=U_eE
\]
for every edge. Thus each link preserves the exchange structure and transports the compensator plane consistently.

This is a genuine restriction on the two-channel connection. The previously used diagonal connection \(\operatorname{diag}(R_e,R_e)\) commutes with E only if \(R_eM=MR_e\). In particular, the sampled nontrivial \(R_z\) links of the spherical chart do not satisfy that condition. Therefore the exchange-compatible connection is a **modified two-channel connection**, not a relabelling of the old diagonal one.

## 3. Exact Q6 sample

Use the existing chart:
- coordinate 0 samples \(\theta\in\{\pi/3,\pi/2\}\);
- coordinate 1 samples the azimuthal segment \(\Delta\phi=\pi/4\);
- coordinates 2,3,4,5 are spectators.

For positive axis-1 edges based at \(x_0=0\), take
\[
R_e=R_z(-\pi/8);
\]
for all other positive links take identity; reverse links are inverses. This is exactly the same left-channel sample as the earlier Q6 discrete-sphere dossier. The right channel is now \(MR_eM\).

The audit enumerates all:
- 64 vertices;
- 192 positively oriented edges;
- 240 square plaquettes;
- 160 cubical 3-cells.

Exact results:
- all 192 links are in \(SO(6)\) and commute with E;
- 224 plaquettes have identity holonomy;
- 16 plaquettes in coordinate plane (0,1) have nontrivial curvature;
- all 240 plaquette holonomies commute with E;
- all 160 oriented cube-boundary products are identity.

The cube result is exact for this sampled abelian one-generator connection (left \(R_z\), right \(MR_zM\)); it is not a proof of a general non-Abelian cubical Bianchi theorem.

## 4. Covariance is not parallelism

For a 4-form field, edge covariance is
\[
\Xi(y)=\Lambda^4(U_e)\Xi(x).
\]
Exchange compatibility of U_e ensures that if \(\Xi(x)\) is E-invariant, then its transported value is also E-invariant.

However, setting the same coefficient form \(\Xi_{\rm bino}\) at every vertex does **not** make it parallel. The 16 nontrivial links rotate its baseline direction, and the 16 active plaquette holonomies move the baseline. In particular, the active plaquette based at \((0,0,0,0,0,0)\) has left-channel holonomy \(R_z(\pi/4)\), which does not fix \(e_1\).

Consequently a globally parallel nonzero baseline section cannot exist for this connection with the chosen baseline line: its value would have to be fixed by every plaquette holonomy, including this active one. This is a genuine curvature obstruction, not a failure of exchange covariance.

One can still define a perfectly valid covariant 4-form field by choosing its value at a root and transporting it along a spanning tree. The result is path-independent on all of Q6 only if every loop holonomy fixes the chosen form; the active plaquette proves that this is false for the selected baseline. Thus the field is locally covariant but has nontrivial holonomy/curvature.

## 5. Relation to Fano equivariance

No full \(GL(3,2)\)-equivariance is claimed.

The existing results remain decisive:
\[
\operatorname{Hom}_{GL(3,2)}(V_6,\Lambda^2V_6)=0,
\]
while the 14-dimensional Fano incidence module \(W=V_6\oplus V_8\) has a six-dimensional space of equivariant maps into \(\Lambda^2W\). Those six maps have not yet been explicitly constructed or projected to the physical \(\Lambda^2V_6\).

Choosing a baseline vector and a channel soldering M reduces the symmetry. Abstractly, the stabilizer of a nonzero Fano point in \(GL(3,2)\) has order 24 and is isomorphic to \(S_4\), but no canonical identification between that finite stabilizer and the concrete real baseline/M data has been established. GEOM-BB-32 therefore treats Fano compatibility as an open associated-bundle problem, not as a consequence of the present link audit.

## 6. Exact audit

The companion script uses exact SymPy algebraic numbers (no floating-point tolerances) and verifies:
1. \(M^T=M\), \(M^2=I\), \(\det M=1\), \(E^T=-E\), \(E^2=-I\);
2. 192 edge transports in \(SO(6)\), each commuting with E;
3. all 240 square holonomies, with exactly 16 nontrivial (0,1)-plaquettes;
4. all 160 cubical boundary products equal identity;
5. the active plaquette moves the chosen baseline, obstructing a globally parallel baseline section;
6. the original diagonal \(R\oplus R\) sampled link does not commute with E.

## 7. Epistemic status

- **PROVED:** if \(U_e=\operatorname{diag}(R_e,MR_eM)\), then every link commutes with E and transports the exchange-invariant 4-form covariantly.
- **EXACT_CERTIFICATE:** the 64/192/240/160 finite audit for the specified spherical-chart sample, including 16 nontrivial plaquettes and all cube boundary identities.
- **PROVED:** the chosen nontrivial plaquette holonomy moves the binocular baseline; hence no globally parallel section of that baseline line exists for this sampled connection.
- **CONDITIONAL:** interpreting M as the physical left/right channel soldering and the sampled chart as a geometric model of the observer bundle.
- **OPEN:** deriving M and the baseline globally from Fano incidence; constructing/projecting the six Fano intertwiners; a full Fano-equivariant associated connection; non-Abelian all-axis transport; coupling to BBGN Dirac/Bochner dynamics; CSS preservation; full Lorentz boosts.

## 8. Consequence

GEOM-BB-32 establishes a clean separation:
- **exchange covariance** is achieved by the conjugate-channel connection;
- **parallelism** fails because the sampled curvature rotates the baseline;
- **Fano equivariance** remains a separate representation-theoretic construction.

The nonzero curvature is not a defect. It is the geometric information measured by the covariant variation of the binocular 4-form.
