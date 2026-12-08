# T209 — Q6 Cut-and-Project Geometry for PSU and Discrete Hodge

Script: `scripts/audit_q6_t209_cut_project.py`
Data: `audits/Q6_T209_CUT_PROJECT.json`

## TASK A — Decompositions (projector identities exact)

Two orthogonal decompositions R^6 = E_par (+) E_perp, 3+3,
verified: P^2=P, PP'=0, P+P'=I, symmetric, rank 3 — all
residuals 0.0 (dyadic entries, exact in floating point).

- **D1 sector**: E_par=span(e0,e1,e2) (sign bits),
  E_perp=span(e3,e4,e5) (rep bits).  Preserves the FULL
  G0 = B3 x B3 symmetry and the product structure
  Q3_sign square Q3_rep exactly.
- **D2 diagonal**: E_par=span{(e_i+e_{i+3})/sqrt2},
  E_perp=span{(e_i-e_{i+3})/sqrt2}.  Preserves only the
  diagonal B3 (simultaneous signed permutations); the
  independent sector actions are broken.  Recorded as the
  symmetry trade-off.

## TASK B — Projected vertices

| | sector | diagonal |
|---|---|---|
| unique X_par | 8 (mult 8 each) | 27 (mult 1,2,4,8) |
| unique X_perp | 8 (mult 8 each) | 27 |
| \|X_par\| range | {0.866} const | [0, 1.225] |
| \|X_perp\| range | {0.866} const | [0, 1.225] |

Sector projection is the trivial product projection: each
factor sees a cube vertex set {±1/2}^3 on the sphere
r=sqrt(3)/2.  Diagonal gives a genuinely mixed 27-point
projection with collisions.

## TASK C — Windows and throat

- **Sector**: X_perp takes only 8 values, multiplicity 8 —
  NO ball or cube window can select 20 vertices.  Exact
  throat selection impossible at vertex level.
- **Diagonal**: 27 distinct X_perp values; no ball/cube
  window selects exactly the 20 lat=0 vertices
  (`ball_exact_throat=null`, `cube_exact_throat=null`).
- **Throat geometry (sector)**: all 20 throat vertices lie
  ON the sphere |X_par|=sqrt(3)/2 — `on_sphere=true`.
  They occupy the 8 cube directions with angular
  distances spanning [0, pi], mean 1.65 rad: the throat
  covers S^2 with multiplicities (antipodal pairs present).
- **Diagonal throat**: NOT on a sphere (radius 0..1);
  angular distances include 0 (direction collisions).
- Radial coordinate vs popcount-l: sector throat radius is
  CONSTANT (corr undefined) — the popcount l is NOT the
  geometric radius in E_par; it is a combinatorial level
  function.  This is the honest geometric meaning:
  popcount = combinatorial latitude, |X_par| = metric
  radius; they coincide only at the throat (l=0 <->
  equator) by construction of the level sets, not by
  isometry.

## TASK D — Metric and dual

G = blkdiag(g_par I_3, g_perp I_3) in (E_par,E_perp)
coordinates — nondegenerate, PSU-inspired anisotropy
deferred (limitation).

Dual complex: **still algebraic only**.  Cubical cells have
no cubical barycentric dual, and cut-and-project of the
finite vertex set does not cellulate I^6.  No star built —
obstruction documented per TASK D.15, not manufactured.

## TASK E — V6 transport

Vertex shadow on 20 equatorial vertices: rank 5,
five singular values 0.612372435695794 (identical),
one ~5.8e-16 — reproduces T206-W6.

Transport to projected clouds (fiber-averaged channel):
- sector: 8 parallel points, transported sv all ~1e-17
  (numerically rank 0 — fiber averaging kills the channel)
- diagonal: 27 points, rank 4, sv = {0.75 x3, ~0 x3}
  (equilateral 3-dim shadow + collapse)

Vertex-space restriction only; no chain-level or
cohomology-class claim.  No V6->H^2 coupling asserted.

## Verdict

The sector decomposition is the symmetry-compatible choice
and gives the cleanest throat picture: the 20 equatorial
vertices project onto S^2 in E_par as the 8 cube directions
with multiplicities — a finite, highly symmetric "throat
sphere".  However NO window in E_perp selects exactly those
20 vertices, so the cut-and-project does not yet yield a
quasiperiodic throat.  The geometric radial coordinate is
constant on the throat (sphere), while popcount-l is a
combinatorial level function — they agree only at l=0.
The DEC star remains obstructed: no valid dual mesh exists
yet.  Next missing datum: a window/acceptance domain in
E_perp adapted to the throat (possibly PSU-metric-induced)
plus a genuine dual cellulation.
