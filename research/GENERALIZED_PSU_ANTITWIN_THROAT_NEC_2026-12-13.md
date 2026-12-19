# Generalized rotating PSU–Anti-Twin throat: local Einstein/NEC audit

**Status: NUMERIC/EXACT_CERTIFICATE for the local Levi-Civita geometry only; torsion and nonlocal dynamics remain OPEN.**

We generalize the ultrastatic Ellis-type ansatz to
\[
 ds^2=-N(l)^2dt^2+dl^2+r(l)^2d\theta^2
 +r(l)^2\sin^2\theta[d\phi-\Omega(l)dt]^2.
\]
At a reflection-symmetric throat the local data are
\[
 r(0)=r_0>0,\quad r'(0)=0,\quad r''(0)=r_2>0,
\]
\[
 N(0)=N_0>0,\quad N'(0)=0,\quad N''(0)=N_2,
\quad \Omega(0)=0,\quad \Omega'(0)=\omega_1.
\]
The workflow computes the exact symbolic throat-frame Einstein tensor from the Levi-Civita connection and evaluates radial and azimuthal null contractions over a grid in \((N_2,r_2,\omega_1)\).

This is a local throat audit, not a solution of field equations. The metric ansatz does not contain independent Cartan torsion: Levi-Civita torsion vanishes identically. To test Einstein–Cartan one must introduce an independent connection and a specified spin-current/matter action, then solve its connection equation. In covariant teleparallel gravity one must instead specify a tetrad and its inertial spin connection; torsion is then a representation of the same GR dynamics in TEGR unless the action is modified.

Likewise, no Frolov–Zelnikov nonlocal correction is inserted here. A legitimate next stage needs a defined operator/form factor, sign convention for the relevant d'Alembertian, boundary conditions on both ends, and the corresponding nonlocal field equations. A spectral multiplier alone on this metric is not a derived stress tensor.

**Interpretation gate:** only if the generalized Levi-Civita audit identifies throat data for which the selected radial NEC contraction changes sign do we proceed to solve a matter/modified-gravity model. A positive or negative value at the throat alone does not establish global traversability or the full NEC.
