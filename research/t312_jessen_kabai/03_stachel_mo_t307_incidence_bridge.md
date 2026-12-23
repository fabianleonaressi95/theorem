# T312 — Stachel M_O / T307 eight-panel incidence bridge

## Result

The Stachel octahedral HEUREKA branch M_O and the T307 Gray panel path have
the same panel-coordinate family after a face-dependent orientation sign
and a fixed in-plane phase gauge. The parameter relation is

\[
\tan\gamma_\epsilon(t)=\epsilon\,2\sqrt3(t-1/2),\qquad
\epsilon=s_xs_ys_z.
\]

The factor epsilon is the bipartite face-orientation sign. It is essential:
one common direction of gamma for all eight faces gives the wrong
correspondence.

## 1. Derivation

Stachel's unscaled face vertices lie on octahedron edges. After
normalization by ell(t)=sqrt(3t^2-3t+1), the face centroid has signed
distance h(t)=1/(sqrt(6) ell(t)) along its outward unit normal.
The T307 panel centroid height is h(gamma)=sqrt(2/3) cos(gamma).
Equating them gives cos(gamma)=1/(2 ell(t)). Since
4 ell(t)^2=1+12(t-1/2)^2, we obtain
tan(gamma)=2 sqrt(3)(t-1/2). The octahedral face orientation reverses
on the two bipartite classes, giving the signed formula above.

The map sends t=1/2 to gamma=0 (cuboctahedral state) and t approaching
0 or 1 to |gamma| approaching pi/3. The two golden-ratio values map to
opposite, face-parity-dependent angles.

## 2. Vertex-level comparison

At t=1/2, the audit calibrates one constant in-plane phase per face and
one vertex permutation. These are then frozen. At all other parameter
values, it compares all three Stachel vertices directly with the T307
panel formula. No refitting is performed.

The standard-library audit checks nine t-values on all eight faces:
72 face-panel comparisons, including both icosahedral values. It also
clusters the 24 face-vertex occurrences into 12 shared octahedron-edge
joints, each incident to exactly two faces.

The scalar parameter relation and incidence counts follow analytically
from the source construction. The fixed-gauge coordinate comparisons are
floating-point checks, not a formal symbolic proof.

## 3. Mechanical interpretation

The Stachel construction supplies 8 rigid triangular face-links, 12
shared octahedral-edge vertices, 12 binary DAP sectors, and 24 revolute
axes. The repository already contains the separate full 20-body /
24-revolute instantaneous Jacobian audit:
- scripts/audit_vesica_jitterbug_stachel_reconstruction.py
- scripts/audit_vesica_jitterbug_revolute_jacobian.py
- research/VESICA_JITTERBUG_STACHEL_ANALYTICAL_RECONSTRUCTION_2026-12-03.md
- research/VESICA_JITTERBUG_HEUREKA_REVOLUTE_JACOBIAN_2026-12-03.md

That prior audit reports rank 113 and nullity 7 at five M_O
configurations, with six global SE(3) modes and one internal branch
tangent. It is a numerical instantaneous-kinematics result for the ideal
Stachel linkage, not proof of global finite closure or physical CAD
agreement.

## 4. Boundary

The correspondence identifies the Stachel M_O parameter interval with
the ordinary T307 panel interval, face by face, after a fixed gauge.
It does not license extending the isolated T307 panel's full 2pi
continuation to the entire 20-body HEUREKA linkage. Beyond M_O, all
shared joints, DAP link poses, and revolute constraints must be continued
together and rechecked. The earlier T312 2pi SU(2) monodromy is therefore
a panel-frame result, not yet a full-linkage 720-degree motion.

## 5. Reproduction

    python3 scripts/audits/t312_stachel_mo_t307_incidence_bridge.py

## Epistemic labels

- EXACT_ANALYTIC_IDENTITY: scalar parameter map.
- EXACT_FINITE_INCIDENCE_CERTIFICATE: eight faces and twelve shared joints.
- NUMERIC: fixed-gauge vertex comparison at nine parameter values.
- NUMERIC (prior audit): rank 113 / nullity 7 of the 120x120 Jacobian at
  five configurations.
- OPEN: finite global continuation of all 20 bodies over a full 2pi/4pi
  loop, and physical/CAD/dynamic validation.

## Sources

- H. Stachel, The HEUREKA-Polyhedron, Intuitive Geometry 63 (1991;
  publ. 1994), pp. 447-459, especially pp. 448-450, Fig. 3:
  https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf
- Robert W. Gray, The Jitterbug Motion (2002), equations (1)-(3):
  https://rwgrayprojects.com/rbfnotes/polyhed/jitterbug/paper01/jbCurve.pdf
