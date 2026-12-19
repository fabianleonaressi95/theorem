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
