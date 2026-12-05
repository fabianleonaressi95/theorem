# Mechanical hinge-rate field on the HEUREKA octahedral branch

**Date:** 3 December 2026  
**Status:** numerical reconstruction of the instantaneous hinge-rate field; not a finite Cartan connection.

## Construction

The merged 20-body/24-revolute-joint Jacobian has, at five audited points on Stachel's M_O branch, six global SE(3) modes plus one non-rigid tangent. Differentiate the analytical body poses along the branch parameter t. For each panel–DAP revolute pair, with oriented hinge axis u, extract

\[
\dot\alpha(t)=u\cdot(\omega_{\rm panel}-\omega_{\rm DAP}).
\]

The revolute constraints require the remaining transverse relative angular velocity to vanish and require equality of the two hinge-point velocities. The 24 signed rates are invariant under a common global rigid-body twist.

## Comparison with centroid-ray transport

At each DAP sector, compare the axis of the relative angular velocity of its two incident panels with the axis of the shortest-arc rotation taking one joint-to-centroid ray to the other. The code reports the absolute cosine of this alignment at each of the 12 sectors. This is a diagnostic comparison: a finite ray rotation is not the same mathematical object as an infinitesimal hinge-rate field. Even exact axis alignment would be compatibility evidence, not proof that the mechanism uniquely selects the finite transport.

## Numerical protocol

Five t values are checked: 0.25, (3-sqrt(5))/2, 0.5, (sqrt(5)-1)/2, 0.75. Central differences use eps=2e-6 and are repeated at eps=1e-6. Acceptance requires 24 hinge rates, small point-velocity and transverse-angular-velocity residuals, and stable rates under refinement. Run `python scripts/audit_vesica_jitterbug_mechanical_transport.py`; tests: `tests/test_vesica_jitterbug_mechanical_transport.py`.

## Boundaries

Derivatives are per unit branch parameter t, not physical time. The audit reconstructs kinematics on ideal analytical M_O geometry; it does not supply an actuator/dynamics model, measured CAD tolerances, a finite SO(3) transporter, a connection on Q6, or curvature. A Cartan connection still requires a declared base/fibre/gauge structure and a transport law; curvature requires well-defined closed-loop transport that is not merely a telescoping frame change.

**Epistemic status:** NUMERICALLY RECONSTRUCTED hinge-rate data; finite mechanical connection and curvature remain OPEN.
# Mechanically reconstructed transport data on the HEUREKA M_O branch

**Date:** 3 December 2026  
**Status:** implementation and numerical audit of the tangent-induced hinge-rate field; not a finite Cartan connection.

## 1. Purpose

The merged 20-body / 24-revolute-joint Jacobian audit established, at five sampled positions on Stachel's octahedral branch M_O, a 7-dimensional kernel: six global SE(3) motions and one non-rigid branch tangent. This follow-up extracts the mechanical data carried by that non-rigid tangent.

For each of the 24 revolute axes, the relative angular velocity of the incident panel and binary DAP body is projected onto the hinge axis. The resulting signed scalar is the instantaneous hinge rate with respect to the branch parameter t. The transverse component must vanish, and the two body point velocities at the joint must agree.

## 2. Definitions

For a panel body A and its DAP body B, with hinge point p and oriented unit axis u, let (v_A, omega_A) and (v_B, omega_B) be the spatial twists of the branch tangent. Define

[
dotalpha_{AB}(t)=ucdot(omega_A-omega_B).
]

The ideal revolute constraints require

[
(omega_A-omega_B)-dotalpha_{AB}u=0,
]

and

[
v_A+omega_A	imes(p-o_A)
=
v_B+omega_B	imes(p-o_B).
]

The 24 scalars `dot(alpha)` are invariant under a common global SE(3) infinitesimal motion. Their parameter is t, not physical time.

At each binary DAP sector, the two incident panel twists also define a relative panel angular velocity. We compare its axis with the axis of the shortest-arc rotation mapping the two joint-to-centroid rays. This comparison tests whether the candidate centroid-ray rule is mechanically selected at the infinitesimal level; it does not equate a finite ray rotation with a hinge-rate connection.

## 3. Numerical protocol

The body-pose curve is centrally differentiated at eps = 2e-6 and repeated at eps = 1e-6. The audit covers t = 0.25, (3-sqrt(5))/2, 0.5, (sqrt(5)-1)/2, and 0.75. It checks:
- 24 signed hinge rates at each sample;
- joint point-velocity mismatch;
- transverse relative angular velocity at every revolute axis;
- stability of the hinge rates under finite-difference refinement;
- per-DAP alignment between mechanical relative-spin axis and centroid-ray shortest-arc axis.

Run with `python scripts/audit_vesica_jitterbug_mechanical_transport.py`; regression tests are in `tests/test_vesica_jitterbug_mechanical_transport.py`.

## 4. Interpretation boundaries

A successful audit means that the differentiated analytical M_O body-pose curve satisfies the 24 ideal revolute-joint tangent constraints and yields a reproducible 24-component hinge-rate field. It does **not** by itself define a finite SO(3) transporter between different configurations, a connection on the Q6 complex, or a curvature two-form.

The centroid-ray rule is a finite rotation convention. Its axis can be compared with the mechanical relative-spin axis, but even perfect alignment at sampled configurations would be evidence of compatibility, not a proof that the mechanism uniquely selects that finite transport. A connection still requires a specified base space, fibres, gauge action, and a transport law with composition and regularity properties. Curvature requires a well-defined closed-loop transport on that base, not merely multiplying frame changes that telescope.

No physical time law, actuator model, load response, material constitutive law, CAD tolerance, or experimental validation is included.

## 5. Epistemic status

**NUMERICALLY RECONSTRUCTED:** branch tangent, 24 hinge rates, point-velocity and transverse-angular-velocity residuals, and finite-difference refinement.

**CANDIDATE / OPEN:** identification of the finite centroid-ray transporter with a mechanical connection; construction of a principal-bundle or Cartan connection; holonomy and curvature; continuum limit and physical interpretation.


## Hinge-derived relative panel spin: an exact elimination identity

For one binary DAP sector, let the two incident panel hinge axes be the oriented unit vectors \\(u_0,u_1\\), and let the corresponding signed hinge rates along the Stachel branch parameter be \\(\\dot\\alpha_0,\\dot\\alpha_1\\). The revolute constraints give

\\[
\\omega_{p_0}-\\omega_D=\\dot\\alpha_0u_0,
\\qquad
\\omega_{p_1}-\\omega_D=\\dot\\alpha_1u_1.
\\]

Subtracting eliminates the unobserved/common DAP angular velocity:

\\[
\\boxed{\\omega_{p_1}-\\omega_{p_0}
=\\dot\\alpha_1u_1-\\dot\\alpha_0u_0.}
\\]

This is the mechanically induced relative angular-velocity vector for that panel pair, not a guessed centroid-ray axis. The updated audit now exports both the direct body-twist difference and the hinge-rate reconstruction, the two world hinge axes, and the panel identifiers; the regression test checks their agreement at the reference configuration and the full five-point audit checks the residual gate.

**Interpretation boundary:** this identity determines an instantaneous relative spin on the ideal HEUREKA M_O branch, with derivatives per unit branch parameter. It does not by itself define a finite transporter between configurations. A finite \\(SO(3)\\) link requires integrating a specified angular-velocity field along a parameterized path, with a declared left/right trivialization and endpoint convention. The Stachel branch parameter is not physical time, and the 12 binary DAP sectors have not yet been identified with the six selected Vesica C6 contacts. Therefore no C6 holonomy or P2 spectral quotient is claimed here.
