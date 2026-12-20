# Issue #1581 / P1 — Jitterbug configuration-space certificate

**Status:** NUMERIC_CONFIGURATION_SPACE_CERTIFICATE for the explicit constrained model; GLOBAL_FINITE_MOBILITY_AND_COMPONENTS remain OPEN.

## 1. Configuration space

The audited model is the ideal Stachel HEUREKA/Jitterbug linkage, not a sequence of static polyhedra. It has:

- 20 rigid bodies: 8 triangular face-links and 12 binary DAP links;
- 24 revolute joints;
- 120 body-twist coordinates;
- 120 scalar constraints: for each joint, three point-velocity coincidence equations and two relative-angular-velocity equations transverse to the joint axis.

The configuration space is the zero set \(C(q)=0\) of these constraints. Local mobility is measured by \(\operatorname{nullity}J-6\) after quotienting the six global SE(3) rigid modes.

## 2. Explicit path and named configurations

The M_O branch is reconstructed analytically by `scripts/audit_vesica_jitterbug_stachel_reconstruction.py::reconstruct(t)` for \(t\in(0,1)\). Named configurations include the cuboctahedron at \(t=1/2\) and the icosahedral positions at \(t=(3-\sqrt5)/2\) and \(t=(\sqrt5-1)/2\). A separate tetrahedral M_T branch is audited with parameter \(\lambda\in(0,1/2)\).

## 3. Certificate content

The wrapper audit imports `scripts/audit_vesica_jitterbug_mobility_obstruction.py::audit()` and asserts:

- every audited M_O and M_T sample has `full_nullity = 7`, `global_SE3_rank = 6`, and `internal_nullity_after_SE3_quotient = 1`;
- the unique non-rigid kernel direction aligns with the finite-difference branch tangent;
- no second independent internal direction is admissible at the sampled regular configurations;
- the M_T endpoint singular gap closes monotonically as \(\lambda\to1/2\).

## 4. What this proves and what remains open

**Certified:** the constrained model has an explicit configuration space and is locally one-dimensional modulo SE(3) at the audited regular configurations. The named polyhedra are points on an explicit analytic branch, not independent rigid similarities.

**Not proved:** global finite continuation over a nontrivial interval, connected-component decomposition, collision clearance, physical tolerances/actuation, and any two-dimensional admissible family or nonzero curvature. T170’s open items remain open; T241’s fixed-vertex metric obstruction is not contradicted because this model allows moving panels and variable edge lengths.

## 5. Reproduction

```bash
PYTHONPATH=. python3 scripts/audits/devin1581_jitterbug_configuration_space.py --output reports/DEVIN1581_P1_JITTERBUG_CONFIGURATION_SPACE.json
PYTHONPATH=. python3 -m unittest tests.test_devin1581_jitterbug_configuration_space -v
```
