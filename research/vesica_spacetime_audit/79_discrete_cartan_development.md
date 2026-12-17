# Discrete Levi-Civita connection and Cartan development on the inflated ball

## Purpose

The previous affine-development module integrated a user-supplied pair
\((A_t,b_t)\). This audit supplies a geometrically defined *linear* connection
for the triangulated inflated shell: piecewise-flat Levi-Civita parallel
transport across shared triangle edges. It then computes a Cartan/developed
translation along dual loops, while explicitly refusing to call that
translation torsion.

## Triangulated shell

Use the same 60 seam vertices and 32 bulged panel-centre landmarks as the
binocular audit. Fan triangulation gives 92 mesh vertices and 180 triangles.
For each oriented triangle \(f\), construct a local orthonormal tangent frame
\(E_f=(e_{f1},e_{f2})\) and unit normal \(n_f\).

## Discrete Levi-Civita transport

For adjacent triangles \(f,g\) sharing a primal edge, let \(R_{g\leftarrow f}\)
be the minimal 3-D rotation carrying \(n_f\) to \(n_g\). For a piecewise-flat
surface this rotation is about the common hinge edge. Restrict it to the
local tangent frames:
\[
U_{g\leftarrow f}=E_g^T R_{g\leftarrow f}E_f\in SO(2).
\]
The reverse link is its transpose. This is a discrete Levi-Civita transport,
not the pure-gauge ambient frame transition \(Q_g^TQ_f\) used by the earlier
flat null control.

For each mesh vertex, the incident triangles form a dual cycle. The product
of the link transports around that cycle is the discrete tangent holonomy.
Its rotation angle must agree, up to orientation convention, with the
intrinsic angle defect
\[
\delta_v=2\pi-\sum_{f\ni v}\alpha_{f,v}.
\]
This is the Regge curvature check.

## Cartan/developed translation

For a dual step \(f\to g\), define the solder displacement in the current
triangle frame by
\[
s_{fg}=E_f^T(c_g-c_f),
\]
where \(c_f\) is the triangle centroid. If \(P_{f\leftarrow f_0}\) denotes
parallel transport from the base triangle to \(f\), the developed loop
translation in the base tangent plane is
\[
\Xi_\gamma=\sum_{(f,g)\in\gamma}
P_{f\leftarrow f_0}^{-1}s_{fg}.
\]
The report records \(\Xi_\gamma\) separately from the linear holonomy.

This is a path-developed solder-form integral. It is frame/path dependent in
the expected way. A nonzero \(\Xi_\gamma\) does not establish torsion:
Levi-Civita transport is torsion-free, and a loop development can have a
nonzero translational component because of curvature and the chosen path.

## Why this is not yet teleparallelism

The earlier flat pure-gauge control has zero linear holonomy and zero
centroid-coframe closure by telescoping. The present connection is instead
the intrinsic Levi-Civita connection and recovers Regge curvature. These are
two different connections. A teleparallel construction would require a
third, independently defined flat connection and a compatible coframe, with
the contortion relation audited rather than inferred from the developed
translation.

## Epistemic status

- Mesh combinatorics: exact finite construction.
- Link transports, holonomies and developed translations: NUMERIC computations
  on the specified triangulation.
- Agreement of discrete holonomy with angle defect: a geometric consistency
  check, not a new continuum theorem.
- Nonzero teleparallel torsion and a material law for inflation: OPEN.

## Reproducibility

\`python -m src.soccerball_discrete_cartan_development\`
\`python -m unittest tests.test_soccerball_discrete_cartan_development -v\`
