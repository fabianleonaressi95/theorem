# T329 — Endpoint Jacobians for the 64 M_T pairings

**Epistemic status: NUMERIC_ENDPOINT_JACOBIAN_AUDIT.**

T329 advances beyond the incidence graphs of T328 by constructing an explicit ideal rigid-body endpoint model for every one of the 64 matching assignments.

## Endpoint construction

At \(\lambda=1/2\), the two complementary panel triangles on each tetrahedron face coincide geometrically. They remain **distinct labelled rigid bodies**: the branch-0 and branch-1 panel copies have opposite oriented axis normals. Each of the six tetrahedron-edge midpoints has four panel incidences. A matching bit chooses one of the two perfect matchings between the two panel copies on the incident faces.

- bit 0: complementary branch labels across the faces; this is the continuation matching inherited from the interior \(M_T\) family;
- bit 1: equal branch labels; this is the alternative matching.

The six bits produce 64 labelled endpoint incidence choices. For each choice, T329 builds 8 panel bodies, 12 DAP bodies, and 24 panel–DAP revolute incidences.

## Jacobian

Each revolute incidence contributes five scalar constraints. The script constructs the \(120\times120\) body-twist Jacobian and removes the six global \(SE(3)\) modes using an orthogonal QR complement, giving a \(120\times114\) quotient matrix.

The script reports:
- full Jacobian rank and nullity for all 64 assignments;
- quotient rank and nullity after global rigid motions;
- the rank histograms across all assignments;
- the continuation endpoint's smallest singular values;
- one-sided singular-spectrum comparisons with the existing interior \(M_T\) Jacobian at \(\lambda=1/2-\delta\), for \(\delta=10^{-3},10^{-4},10^{-5}\).

The rank threshold is the standard machine-epsilon SVD threshold. These are floating-point numerical diagnostics, not exact algebraic rank certificates.

## Scope

**Established by the script if CI passes:** construction and dimension checks for all 64 endpoint Jacobians; annihilation of the six global rigid modes; numerical rank/quotient-rank classification; one-sided spectrum comparison for the continuation matching.

**Not established:** exact endpoint Jacobian rank; nonlinear integrability of any extra infinitesimal mode; physical realizability of every matching; a collision-free finite path; or a finite \(M_T\to M_O\) branch switch.

In particular, an endpoint nullity increase is only an infinitesimal compatibility signal. It does not by itself prove a finite reconfiguration.
