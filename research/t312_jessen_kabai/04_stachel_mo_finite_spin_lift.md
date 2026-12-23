# T312 — Finite Stachel M_O joint transforms and bodywise Spin lifts

## Question

Does the analytical Stachel octahedral branch M_O satisfy all 24 revolute
joint constraints as a finite 20-body motion, and does its endpoint path
define the previously discussed 2pi Spin(3) monodromy?

## 1. Finite revolute-joint compatibility

The source-derived pose curve consists of 8 triangular face links and 12
binary DAP links. For each of the 24 revolute joints, the joint attachment
point and axis are expressed in the local frame of each incident body.

The audit takes t=1/2 as a single reference configuration and compares
those local point/axis data at 2401 samples over 10^-6 <= t <= 1-10^-6.
No local joint coordinates are re-fitted at later samples.

Results:
- 8 panel bodies and 12 DAP bodies;
- 24 revolute-joint records (two body incidences per DAP sector);
- maximum fixed-local-transform residual: 4.9960 × 10⁻¹⁶ over all 24 joint incidences and 2401 samples;
- every panel retains three unit-separated hinge points and three parallel
  local hinge axes;
- each DAP retains two axes through its local origin, with direction dot
  product 1/3, hence included angle arccos(1/3).

The panel-side local hinge point and axis, and the DAP-side local hinge
point and axis, are invariant along the finite M_O curve. This is stronger
than checking only the 120x120 instantaneous Jacobian: it verifies that
the sampled body poses are compatible with fixed revolute-joint geometry.

The exact geometric content is source-derived from Stachel's construction.
The numerical script checks the body-frame invariants in floating point;
it is not a formal proof assistant certificate.

## 2. Bodywise Spin lifts along M_O

The script samples each of the 20 body orientation paths and lifts each
small SO(3) increment continuously to a unit quaternion. It reports the
endpoint lift and the endpoint rigid-body pose displacement.

Observed endpoint behavior:
- each of the 8 panel centroids returns to its initial position, but its
  ordered material frame rotates by 2pi/3;
- each of the 12 DAP frames returns to its initial orientation, but the
  DAP origin (the intersection of its two hinge axes) moves by one unit.

Thus the full labelled 20-body pose curve is **not closed** on the
Stachel parameter interval 0<t<1. The endpoint is not a closed loop in
the full rigid-body configuration space. Consequently there is no
gauge-invariant closed-loop Spin holonomy to report for this M_O interval.

The panel-body open-path lifts end at quaternions with scalar part
0.50000075 (limit 1/2), corresponding to 120-degree rotations; the
DAP-body open-path lifts end at +1 to numerical precision. The panel
endpoint-angle error from 2π/3 is 1.73 × 10⁻⁶ rad, and every DAP-origin
displacement is 0.9999995 (limit 1). These are open-path transport data, not a 2pi -> -1
monodromy. The earlier isolated T307 panel loop cannot be transferred
to the complete Stachel linkage without constructing and validating an
additional closed continuation of all 20 bodies.

## 3. CI result

GitHub Actions run #57 completed successfully. All eight T312 workflow
audits passed, including this 2401-sample finite-joint and bodywise Spin
lift check. The preceding run #56 stopped at the new audit because NumPy
was not installed in the workflow environment; the workflow now installs
NumPy explicitly before executing the Stachel pose audit.

## 4. Interpretation and limits

This audit establishes a finite kinematic compatibility check along the
published M_O branch, in addition to the prior rank-113/nullity-7
instantaneous Jacobian audit. It does not construct a closed global loop,
the separate tetrahedral branch M_T, or a full 2pi/4pi motion. It also
does not validate physical CAD tolerances, actuation, loads, collisions,
or dynamics.

## 5. Reproduction

    python3 scripts/audits/t312_stachel_mo_finite_spin_lift.py

## Epistemic labels

- **EXACT_GEOMETRIC_MODEL:** Stachel's ideal panel and DAP axis construction.
- **NUMERICALLY_VERIFIED:** fixed local revolute-joint transforms sampled
  along the finite M_O pose curve.
- **NUMERICALLY_TRACKED:** individual body open-path SU(2) lifts.
- **OPEN:** a closed full-linkage continuation and its Spin holonomy;
  physical/CAD/dynamic validation.

## Sources

- H. Stachel, “The HEUREKA-Polyhedron,” *Intuitive Geometry* 63
  (1991; publ. 1994), pp. 447–459, especially pp. 448–450, Fig. 3:
  https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf
- G. Kiper, *Design Methods for Planar and Spatial Deployable Structures*
  (2011), §6.1.1 and pp. 54–56:
  https://open.metu.edu.tr/bitstream/handle/11511/21175/index.pdf
- G. Kiper and E. Söylemez, “Homothetic Jitterbug-like linkages,”
  *Mechanism and Machine Theory* 51 (2012), 145–158:
  https://doi.org/10.1016/j.mechmachtheory.2011.11.014
