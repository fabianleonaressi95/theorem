# Soccer-ball Frank–Burgers SE(2) adapter (T092–T097 reuse)

## Purpose
This layer reuses the merged T092/T093/T094/T097 conventions on the inflated
soccer-ball dual mesh. It composes the discrete Levi-Civita link rotation from
PR #1476 with a separately supplied translational mismatch cochain.

## Ordered group law and frame convention
A directed dual link \(f\to g\) is represented by
\[
g_{gf}=(U_{g\leftarrow f},b_{gf})\in SE(2),
\]
where \(U_{g\leftarrow f}\in SO(2)\) maps source tangent coordinates to
destination tangent coordinates and \(b_{gf}\) is expressed in the destination
frame. Composition is
\[
(R_2,b_2)(R_1,b_1)=(R_2R_1,b_2+R_2b_1).
\]
The reverse link is \((R,b)^{-1}=(R^T,-R^Tb)\).

## Frank channel
The rotational factor is the piecewise-flat Levi-Civita transport already
constructed on the 92-vertex / 180-triangle shell. Its dual-loop angle is
compared with the intrinsic Regge defect at each primal vertex. This is a
finite-mesh NUMERIC consistency audit, not a new continuum theorem.

## Burgers channel: strict T097 gate
T097 does not define Burgers as a centroid displacement. It requires the
structured-gradient mismatch
\[
\mathsf D_h=\delta_0y-G_h,\qquad b_h(q)=q^TB_2^T\mathsf D_h,
\]
with compatible oriented cochains, chart transitions, and cut/interface traces.
Accordingly this adapter accepts an explicit directed dual-link mismatch
integral. It marks the resulting translation as a T097 Burgers closure only
when that input is supplied. With no mismatch input, the run is a zero-mismatch
null control and the Burgers channel remains OPEN.

The earlier centroid/solder development is reported separately. It is not
fed into the Burgers channel.

## Relation to Morandotti and T094
T094's sign convention remains the adapter contract for integrated core data:
if \(\log H=[[\Theta J,q],[0,0]]\), then Frank \(s=-\Theta\) and Burgers
\(b=-q\), followed by the existing build_defect_components source ordering.
The prescribed two-core JSON fixture remains a convention benchmark, not
measured ball data. This PR does not inject prescribed charges into the ball.

T097's polar-gradient Frank reconstruction is distinct from the
Levi-Civita/Regge Frank check. The former needs the actual kinematic \(G_h\);
the latter is supplied by the intrinsic triangulated surface. They can be
compared only after the same material configuration exports \(G_h\), branch
data, and the mismatch cochain.

## Epistemic status
- **EXACT_IDENTITY:** \(SE(2)\) semidirect product and inverse formulas.
- **NUMERIC:** finite-mesh SO(2)/Regge Frank-loop comparison and zero-mismatch
  null control.
- **CONDITIONAL:** translation is a T097 Burgers closure only if supplied from
  the correctly framed structured-gradient mismatch cochain.
- **OPEN:** extraction of \(G_h\), \(\mathsf D_h\), cut/interface traces and
  loop data from a solved physical deformation of the inflated ball; measured
  Frank/Burgers comparison; Morandotti constitutive coupling.

## Reproduction
python -m src.soccerball_frank_burgers_se2
python -m unittest tests.test_soccerball_frank_burgers_se2 -v
# Frank–Burgers SE(2) adapter on the inflated soccer-ball dual mesh

## Reuse of the established chain

This is an application adapter, not a new theory. It reuses T092 ordered SE(2) closure, T093 logarithmic coordinates and sign conventions, T094 separation of smooth connection audit from externally supplied core-loop data, and T097 rotation/mismatch kinematics.

The local SO(2) linear links are the discrete Levi-Civita transports already audited on the inflated triangulation. They are a geometric comparison channel; they are **not automatically** the gradient-derived polar frame of T097.

## Input and composition

For each oriented dual adjacency f->g, the translational input is an independently supplied T097 mismatch integral b_fg = integral_e D t ds, expressed in the target chart. It is not the developed centroid solder displacement. Reverse links are exact affine inverses.

The affine maps compose as (R2,b2)(R1,b1)=(R2 R1,b2+R2 b1). After a loop, H=(R,t). Recover the logarithmic block q from t=V(theta)q, with V(theta)=integral_0^1 exp(s theta J) ds, and then apply the T093 convention (Frank,Burgers)=(-theta,-q). This avoids treating raw group translation as the logarithmic Burgers coordinate.

## Evidence boundary

The default empty mismatch cochain is only a null control. Nonzero tests require explicitly supplied mismatch data. The current synthetic inflated shell does not export a physical kinematic pair (G_h,D_h), so measured Frank/Burgers charges on the ball remain OPEN. The adapter exposes the missing input rather than manufacturing it from Levi-Civita holonomy or centroid development.

Reproduction:
- python -m src.soccerball_frank_burgers_se2
- python -m unittest tests.test_soccerball_frank_burgers_se2 -v

Status: exact SE(2) group composition and logarithmic-coordinate conversion; NUMERIC evaluation on the current triangulation; physical T097 data extraction OPEN.
