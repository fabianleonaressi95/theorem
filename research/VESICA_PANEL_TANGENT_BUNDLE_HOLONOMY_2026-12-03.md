# Induced tangent-plane bundle and Vesica C6 holonomy

**Date:** 3 December 2026  
**Scope:** the actual Gray-continuation panel frames on the six-panel Vesica cycle.  
**Status:** exact bundle construction from numerical panel frames; initial holonomy analytically fixed at 120 degrees; physical hinge connection and Cartan torsion remain open.

## 1. Why this is the correct intermediate object

Each rigid triangular panel has an oriented tangent plane in ambient R3. The existing frame audit supplies
[
R_a(s)=[q_{a1}(s) q_{a2}(s) n_a(s)]in SO(3),
qquad Q_a=[q_{a1} q_{a2}]in V_2(R^3).
]
Thus Q_a is a rank-two Stiefel coframe: Q_a^T Q_a=I_2 and Q_a^T n_a=0. It is not a square 2x2 coframe on one common fibre chart. That distinction prevents an unjustified identification with the phi^i_m(y) of issue #400.

## 2. Canonical discrete connection on the normal sphere

For adjacent panels a,b on the Vesica C6, define S_ab in SO(3) as the unique shortest rotation taking n_b to n_a. This is parallel transport along the shortest geodesic on the unit sphere of normals. Restrict it to the tangent planes:
[
U_{ab}=Q_a^T S_{ab}Q_bin SO(2).
]
The construction is well-defined provided adjacent normals are not antipodal. It is the Levi-Civita connection of the unit normal sphere pulled back to the six panel labels. It is a canonical geometric convention, not a mechanical law inferred from a point joint.

Under local tangent-frame rotations Q_a -> Q_a G_a, G_a in SO(2),
[
U_{ab}mapsto G_a^T U_{ab}G_b.
]
The cycle product therefore transforms by conjugation at its base panel:
[
H_{C6}=U_{01}U_{12}cdots U_{50}
mapsto G_0^T H_{C6}G_0.
]
Its rotation angle is gauge invariant.

## 3. Holonomy and spherical area

For the unit sphere, Gaussian curvature is one. The Levi-Civita holonomy around a geodesic polygon equals its oriented spherical area modulo 2 pi, up to the orientation convention. The audit evaluates the area by a fan triangulation using
[
Omega(a,b,c)=2 atan2(det[a b c], 1+a.b+b.c+c.a).
]

At the cuboctahedral initial pose the six panel normals are
[
n_j=(epsilon_{j1},epsilon_{j2},epsilon_{j3})/sqrt3,
]
with the selected sign-triple cycle from the exact graph audit. The oriented fan area is 10 pi/3; modulo 2 pi, this is -2 pi/3. Therefore
[
|angle(H_{C6})|=2 pi/3=120 degrees.
]
This is an exact geometric consequence of the initial normal polygon, independently checked against the computed SO(2) product. Along the Gray continuation, the audit tracks the angle and verifies area/holonomy agreement at every sampled configuration.

## 4. What this establishes — and what it does not

Established by construction and numerical checks:
- an oriented rank-two tangent bundle over the six selected panel labels;
- proper SO(2) link transports from the normal-sphere Levi-Civita connection;
- local-frame gauge covariance of the connection and conjugacy covariance of its holonomy;
- equality of loop holonomy with spherical Gauss-map area;
- a 120-degree initial holonomy.

Not established:
- a 2D fibre coordinate y or an invertible common-chart coframe phi^i_m(y);
- a mechanical HEUREKA hinge transport (the C6 panels share point contacts in the Gray model);
- a Cartan torsion component T^i_jk;
- physical spacetime curvature, electromagnetic U(1), or a T dot B_perp source.

The 120-degree value is a Gauss-map/Levi-Civita holonomy. It must not be relabelled as torsion or as a physical gauge-field flux.

## 5. Relation to PR #756 and issue #400

PR #756 independently reconstructs the local Stachel DAP frames for the special Case-3 static lift. Its successful Jacobian reconciliation and stable nonzero second-order left-null projection show that the particular Case-3 candidate does not pass the second-order mechanism-integrability condition. That obstruction is separate from the C6 tangent-bundle holonomy above.

For issue #400, the next missing datum remains a fibre realization: coordinates on the internal two-dimensional fibres and a map from those coordinates to the panel tangent planes. Only after that map is defined can the Stiefel frames descend to a square phi, and only after specifying the relevant connection can one evaluate T=dE+omega wedge E.

## Reproduction

python scripts/audit_vesica_panel_tangent_bundle.py --ds 0.02

python -m unittest tests.test_vesica_panel_tangent_bundle -v
