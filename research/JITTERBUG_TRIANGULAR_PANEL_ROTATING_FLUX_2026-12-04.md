# Actual Jitterbug triangular panels in a rotating three-phase field

**Date:** 2026-12-04  
**Status:** exact triangular geometry at each supplied configuration; numerical Gray-path continuation; conditional uniform-field electromagnetic model. No measured apparatus validation.

## Geometry from the mechanism

The repository already contains Gray/Jitterbug 12-vertex kinematics and eight ordered triangular panels. This extension removes the extra circular-disk geometry assumption at the flux stage: it takes the three actual panel vertices from each Jitterbug configuration and derives the oriented surface area vector directly.

For each panel label ε in {±1}³, the vertex indices come from rigid_triangles. At continuation frame k, the three physical coordinates are p(ε,0)^k, p(ε,1)^k, p(ε,2)^k after applying the declared length scale a_J. The oriented area vector is

A_ε^k = 1/2 (p_ε,1^k - p_ε,0^k) × (p_ε,2^k - p_ε,0^k),
n_ε^k = A_ε^k / ||A_ε^k||.

Neither normal nor panel surface is independently prescribed. The edge-length regression checks that all three panel edges retain the declared length.

## Rotating field and flux linkage

The ideal balanced Ferraris field is prescribed as

B(t) = (3 B_p / 2) (cos(ω_e t + φ), s sin(ω_e t + φ), 0), s ∈ {+1,-1}.

Here B_p is the peak amplitude of one phase contribution; the resultant field magnitude is 3 B_p / 2. The sign s reverses the phase sequence.

For a uniform field and an ideal N-turn winding spanning a panel surface,

λ_ε(t) = N A_ε(t) · B(t).

This is the exact surface integral under the uniform-field assumption. The winding is an idealized panel-spanning flux linkage; this does not specify a manufacturable conductor route, insulation, support or lead routing.

## Separate the two Faraday contributions

The total emf contains both panel motion and field rotation:

E_ε = -dλ_ε/dt = -N (dA_ε/dt · B + A_ε · dB/dt).

For each sampled interval, the code uses the exact endpoint identity

Δ(A · B) = ΔA · B_mid + A_mid · ΔB,

so the discrete emf splits into a panel-motion term and a rotating-field term whose sum is exactly the finite-difference emf. This identity does not eliminate time-discretization error of the sampled Gray path.

The Gray path parameter is pseudo-arclength. The model converts it to physical time using explicit constant speed v, so t_k is built from a_J Δs_k / v. This is a declared kinematic clock, not a time law derived by the mechanism.

## 4. A kinematic result: panel normals remain fixed on the sampled Gray branch

The first full workflow report (23 frames, eight panels, edge scale 0.1 m, 100 turns, 0.1 T phase peak, 50 Hz) gives:

- maximum panel-edge length residual: 2.78e-17 m;
- maximum change of any panel area-vector component from its initial value: 1.31e-18 m²;
- maximum panel-motion emf: 2.92e-17 V;
- maximum total emf: 1.031e-1 V, entirely accounted for by the rotating-field contribution to the displayed precision.

This is a nontrivial geometric observation of the sampled Gray/Jitterbug branch: the triangular panels translate while their oriented area vectors/normals remain invariant to numerical precision. Consequently, in a **spatially uniform static field**, their flux linkages do not change and rigid-panel translation alone produces no net closed-loop Faraday emf. In the present rotating-field model, the nonzero emf comes from the time dependence of B, not mechanical panel rotation.

Classification: NUMERICALLY VERIFIED on the sampled continuation path, not yet an all-parameter analytic theorem. It does not rule out emf from a spatially nonuniform field, flexible/non-rigid windings, changing conductor geometry, or a different mechanical branch. The current model must not be presented as extracting electrical work from the Jitterbug motion.

## 5. Epistemic status

| Claim | Status |
|---|---|
| Eight panel labels and vertex triples | EXACT finite combinatorial definition |
| Panel area vector and normal from embedded vertices | EXACT at each supplied configuration |
| Rigid edge lengths along sampled Gray path | NUMERICALLY VERIFIED by regression |
| Uniform balanced three-phase field | EXACT ideal field model |
| Flux linkage for uniform field | EXACT under the stated ideal winding assumption |
| Discrete motion/field emf decomposition | EXACT algebraic identity for sampled endpoints |
| Full continuous-time emf convergence | OPEN; requires path/time refinement study |
| Nonuniform field from finite stator/source geometry | OPEN in this module |
| Copper winding route, mutual inductance, resistance, full coupled RL solve | OPEN for this triangular winding geometry |
| Actuator, source-supply and total mechanical/electrical energy closure | OPEN |

The existing finite-source Biot-Savart receiver-disk model remains a separate conditional engineering branch; its circular receivers are not silently identified with these triangular panel surfaces. This module is the geometry-first uniform-field interface that can later be coupled to a calibrated stator field and realizable winding layout.

## Reproduction

Run: python -m unittest tests.test_jitterbug_triangular_panel_flux -v

Run: python audits/jitterbug_triangular_panel_flux.py --ds 0.08 --output jitterbug-triangular-panel-flux.json

The CI workflow runs these tests alongside existing Jitterbug eight-coil and actual-field suites.
