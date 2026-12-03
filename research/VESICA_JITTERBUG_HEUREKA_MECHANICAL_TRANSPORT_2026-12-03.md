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
