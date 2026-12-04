# Induced tangent-plane bundle and Vesica C6 holonomy

**Date:** 3 December 2026  
**Scope:** actual Gray-continuation panel frames on the six-panel Vesica cycle.  
**Status:** rank-two tangent bundle and induced Levi-Civita connection constructed; the full C6 holonomy is exactly trivial by antipodal cancellation. The continuous fibre coframe and Cartan torsion remain open.

## 1. Panel tangent bundle, not yet the fibre coframe

Each rigid triangular panel has an oriented tangent plane in ambient R3. The frame audit supplies
[
R_a(s)=[q_{a1}(s) q_{a2}(s) n_a(s)]in SO(3),
qquad Q_a=[q_{a1} q_{a2}]in V_2(R^3).
]
The normal is oriented outward using the panel-centroid radial direction. If a frame's third column points inward, its second and third columns are both flipped, preserving det(R)=+1.

Thus Q_a is a rank-two Stiefel frame with Q_a^T Q_a=I_2 and Q_a^T n_a=0. It is not a square 2x2 coframe on one common fibre chart. This prevents an unjustified identification with the phi^i_m(y) required by issue #400.

## 2. Canonical discrete connection on the normal sphere

For adjacent panels a,b on the Vesica C6, let S_ab in SO(3) be the unique shortest rotation taking n_a to n_b. This is parallel transport along the shortest geodesic on the unit sphere of normals. Its tangent restriction is
[
U_{ab}=Q_b^T S_{ab}Q_ain SO(2),
]
which maps tangent coordinates at a to tangent coordinates at b.

Under local tangent-frame rotations Q_a -> Q_a G_a, G_a in SO(2),
[
U_{ab}mapsto G_b^T U_{ab}G_a.
]
The cycle product H=U_50 ... U_01 transforms by conjugation at its base panel:
[
Hmapsto G_0^T H G_0.
]
Its rotation angle is gauge invariant.

## 3. Exact antipodal cancellation

For the selected C6 order, the outward panel normals satisfy
[
n_{a_{i+3}}=-n_{a_i},qquad i=0,1,2.
]
This holds along the sampled Gray continuation, with maximum residual below 1.2e-16. The shortest rotation taking n_i to n_(i+1) is unchanged when both normals are negated, hence
[
S_{i+3,i+4}=S_{i,i+1},qquad i=0,1,2.
]
Let
[
P=S_{2,3}S_{1,2}S_{0,1}.
]
It maps n_0 to n_3=-n_0. Since P is a proper rotation, this is a half-turn, so P^2=I. The second half of the C6 repeats the same three rotations; therefore
[
oxed{S_{5,0}S_{4,5}S_{3,4}S_{2,3}S_{1,2}S_{0,1}=P^2=I.}
]
The induced SO(2) holonomy is consequently the identity as well. The numerical audit verifies the antipodal pairing, repeated link rotations, half-turn square, full ambient product, SO(2) structure, and local-frame gauge covariance at every sampled configuration.

A tempting fan triangulation from one C6 vertex is invalid here because that vertex has an antipodal partner among the other vertices; triangles containing an antipodal pair are degenerate and cannot be used to assign the claimed 600-degree area. The correct result is trivial holonomy, not 120 degrees.

## 4. What this establishes — and what it does not

Established:
- an oriented rank-two tangent bundle over the six selected panel labels;
- proper SO(2) link transports from the unit-sphere Levi-Civita connection;
- local-frame gauge covariance;
- exact antipodal cancellation and trivial C6 loop holonomy along the audited Gray path.

Not established:
- a 2D fibre coordinate y or an invertible common-chart coframe phi^i_m(y);
- a mechanical HEUREKA hinge transport;
- a Cartan torsion component T^i_jk;
- physical spacetime curvature, electromagnetic U(1), or a T dot B_perp source.

Trivial loop holonomy does not imply that all local connection coefficients vanish in every frame. It only says that the chosen connection has identity transport around this particular closed C6.

## 5. Relation to PR #756 and issue #400

PR #756 independently reconstructs local Stachel DAP frames for the special Case-3 static lift. Its successful Jacobian reconciliation and stable nonzero second-order left-null projection show that this particular Case-3 candidate does not pass the second-order mechanism-integrability condition. That obstruction is separate from the C6 tangent-bundle result above.

For issue #400, the missing datum remains a fibre realization: coordinates on the internal two-dimensional fibres and a map from those coordinates to the panel tangent planes. Only after that map is defined can the Stiefel frames descend to a square phi, and only after specifying the relevant connection can one evaluate T=dE+omega wedge E.

## Reproduction

python scripts/audit_vesica_panel_tangent_bundle.py --ds 0.02

python -m unittest tests.test_vesica_panel_tangent_bundle -v
