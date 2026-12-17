# Binocular reconstruction of inflated soccer-ball landmarks

## Purpose

This audit adds the missing material/observational distinction to the soccer-ball
programme. The truncated-icosahedron combinatorics (60 seam vertices, 90 edges,
12 pentagons and 20 hexagons) remain fixed, while each polygonal panel is given
a controlled outward bulge at its centre. Two calibrated pinhole cameras then
observe the visible panel-centre landmarks and reconstruct their 3-D positions.

This is a synthetic geometric experiment, not a measured soccer ball and not a
physiological model of human vision.

## Material shell model

For each polygon face \(f\), let \(m_f\) be its planar centroid, \(n_f\) its
outward unit normal, and \(\ell\) the mean edge length of the polyhedron. Define

\[
X_f(q)=m_f+q\,\beta\ell\,n_f,
\]

where \(q\) is the inflation parameter and \(\beta=0.08\) by default. Seam
vertices remain fixed. The panel is represented by a fan triangulation from
the raised centre to the unchanged boundary vertices. Its area is recomputed
and used as the positive T171 reference weight.

This is deliberately a minimal, explicit sagitta model. It does not solve
elasticity, membrane stress, pressure equilibrium, seam compliance, or contact.

## Binocular observation model

Two calibrated pinhole cameras are placed symmetrically around the optical
axis, aimed at the origin. A panel-centre landmark is retained only if it has
positive depth in both cameras. Exact corresponding image coordinates are
triangulated by intersecting the two calibrated viewing rays in the
least-squares closest-ray sense.

The audit records:
- visible common landmark IDs;
- left/right image coordinates and disparity;
- triangulation error against the known material point;
- the barycentre and covariance computed from reconstructed points;
- the difference from the same weighted barycentre computed on material points.

No noise, false correspondences, occlusion reasoning, eye movements, Panum
fusional area, or neural inference is simulated.

## BARYCENTER-GRADIENT-001 / T171

For the moving material landmarks, with instantaneous panel areas \(a_f(q)\),
the tilted weights are

\[
p_f(q,\tau)=
\frac{a_f(q)e^{\tau g\cdot X_f(q)}}
{\sum_j a_j(q)e^{\tau g\cdot X_j(q)}}.
\]

The existing T171 moving-configuration identity is applied without changing
the theorem:

\[
\frac{\partial c}{\partial q}
=
\mathbb E_p[\partial_q X]
+\operatorname{Cov}_p\left(
X,\partial_q\log a+\tau\,g\cdot\partial_q X
\right).
\]

The right-hand side is compared with a centred finite difference in \(q\).
Separately, at fixed material configuration, the affine tilt response remains
\(\partial_\tau c=\Sigma g\). The report does not identify observational
confidence weights with physical mass.

## Curvature accounting

The unbulged regular truncated icosahedron has the familiar planar-face
vertex angle sum \(348^\circ\), hence the \(12^\circ\) Regge defect at each
of its 60 vertices. That value is a property of the reference polyhedral
metric; it must not be imposed on the bulged surface.

For the explicit bulged fan triangulation, the audit recomputes angle defects
at all 60 seam vertices and 32 panel-centre vertices. It checks

\[
\sum_v \delta_v=4\pi
\]

for the closed genus-zero triangulated shell. The distribution of defect can
change while the Gauss–Bonnet total remains fixed.

## Epistemic status

- Combinatorial counts: inherited exact finite geometry.
- Sagitta deformation, panel areas, projections, triangulation, covariance
  and defect distribution: NUMERIC synthetic model.
- T171 finite-landmark and moving-configuration identities: PROVED in the
  existing theorem; not modified here.
- Stereo reconstruction: exact up to floating-point error for the noiseless
  calibrated synthetic camera model.
- Human binocular perception, Panum/Vieth–Müller physiological interpretation,
  real pressure mechanics, nonzero teleparallel torsion, and Q6 transfer: OPEN.

## Reproducibility

Run:

\`python -m scripts.soccerball_binocular_inflated_landmarks\`

and

\`python -m unittest tests.test_soccerball_binocular_inflated_landmarks -v\`.
