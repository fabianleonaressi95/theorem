# Finite relative-frame transport integrated from HEUREKA hinge rates

**Date:** 5 December 2026  
**Status:** finite transport integrated along the specified one-dimensional Stachel M_O branch by a gauge-covariant right-trivialized ODE; not a connection on the full mechanism configuration space.

## 1. Relative-frame ODE

Let \(R_a(t),R_b(t)\in SO(3)\) be the world frames of the two triangular panels attached to a common binary DAP body, and define the relative panel-frame map
\[
Q_{ab}(t)=R_b(t)^T R_a(t).
\]
With spatial angular velocities \(\dot R_i=[\omega_i]_\times R_i\),
\[
\dot Q_{ab}
=R_b^T([\omega_a]_\times-[\omega_b]_\times)R_a
=Q_{ab}\,\Xi_{ab}(t),
\]
where the right-trivialized generator is
\[
\boxed{\Xi_{ab}(t)
=-R_a(t)^T[\Delta\omega_{ab}(t)]_\times R_a(t)\in\mathfrak{so}(3).}
\]
The common DAP angular velocity cancels. The 24 revolute constraints give
\[
\Delta\omega_{ab}
=\omega_b-\omega_a
=\dot\alpha_bu_b-\dot\alpha_au_a.
\]
Thus \(\Xi_{ab}\) is fixed by the signed hinge rates and the chosen panel-a body frame; no centroid-ray rotation is inserted.

## 2. Finite integration

The audit integrates
\[
\dot Q_{ab}=Q_{ab}\Xi_{ab}(t)
\]
from \(t_0=0.25\) to \(t_1=0.75\), using midpoint Lie-group steps
\[
Q_{j+1}=Q_j\exp\!\big(h\,\Xi_{ab}(t_{j+1/2})\big).
\]
The endpoint is compared with the independently reconstructed pose map \(R_b(t_1)^TR_a(t_1)\). Two step sizes, \(h=0.02\) and \(h=0.01\), test convergence. The exponential is evaluated by Rodrigues' formula, so each update is in \(SO(3)\) up to floating-point error.

## 3. Numerical results

On the interval \([0.25,0.75]\), the maximum endpoint frame error decreases from \(7.1067\times10^{-4}\) at \(h=0.02\) (25 steps) to \(1.7766\times10^{-4}\) at \(h=0.01\) (50 steps), a factor of approximately 4.00 consistent with second-order midpoint convergence. The fine-step orthogonality residual is \(1.48\times10^{-15}\), and the determinant residual is \(6.66\times10^{-16}\). All three regression tests and the integration audit passed in CI run 47542594551.

## 4. Interpretation boundary

This is a finite, path-ordered relative-frame transport **along the declared one-dimensional M_O branch**. It is stronger than the instantaneous generator alone, but it does not define transport for arbitrary paths in the full configuration space. Consequently it does not yet define a principal/Cartan connection on the full mechanism, a \(Q_6\) connection, or a curvature two-form. A nontrivial loop/holonomy claim would require a multi-dimensional base and independent path comparisons, not merely the one-dimensional branch.

Reproduction:
\`\`\`bash
python scripts/audit_vesica_jitterbug_hinge_relative_frame_transport.py
python -m unittest tests.test_vesica_jitterbug_hinge_relative_frame_transport -v
\`\`\`
