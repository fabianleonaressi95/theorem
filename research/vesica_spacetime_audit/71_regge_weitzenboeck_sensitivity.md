# Controlled curvature sensitivity: Regge 12° versus Q6 Weitzenboeck

## Question

Does the nonzero strict-interior Hodge-versus-(rough + curvature) mismatch
respond to controlled bundle curvature, or does it persist independently of
curvature?

## Important distinction

The soccer-ball value 12° is a Regge disclination concentrated at a
pentagonal vertex of the truncated-icosahedral shell. The 10°, 12°, and 15°
values in this audit are instead RMS SO(3) plaquette-holonomy angles on the
K1 cubical complex. They are controlled curvature probes, not a geometric
identification with the soccer-ball defect. A bridge between the two would
require an explicit discrete immersion/transport map and is not assumed here.

## Method

The existing smooth non-Abelian so(3) connection is multiplied by a scalar
amplitude. For each target angle, the amplitude is calibrated on K1 so that
the RMS rotation angle of its 15 plaquette holonomies equals 10°, 12°, or 15°.
The same calibrated amplitude is then held fixed at K1/K2/K3. The actual RMS
holonomy angle is reported at every level because it changes with refinement.

For each mesh, independently assemble:

- the weighted degree-one Hodge operator;
- the transported graph rough operator;
- the plaquette-log curvature action.

Report the global mismatch and its strict-interior principal block. The flat
amplitude-zero row is the null-curvature control. An edge is strict-interior
only when both endpoints lie strictly inside the open cube in all six
coordinates; expected counts at K1/K2/K3 are 0/0/192, hence 0/0/576 interior
edge degrees of freedom.

## Reproduction

`python -m pytest -q tests/test_q6_regge_weitzenboeck_sensitivity.py`

Call `regge_weitzenboeck_sensitivity_report()` to obtain the complete
machine-readable report.

## Interpretation

- If the interior residual changes with controlled SO(3) curvature while the
  flat row remains nonzero, curvature sensitivity and a curvature-independent
  baseline coexist.
- If the residual is invariant within numerical tolerance, this connection
  family does not explain the bulk mismatch through curvature amplitude.
- A correlation with the 12° target is not evidence that the soccer-ball
  Regge defect causes the Q6 residual.
- The curvature-action matrix is an independent discretization proposal, not
  a term defined by subtracting the residual.

## Epistemic status

All matrix norms and response curves are **NUMERIC**. The calibrated family
tests sensitivity to one smooth SO(3) connection only. A compatible rough
operator, exact discrete Weitzenboeck identity, a map from soccer-ball
disclination to Q6 bundle curvature, and operator convergence remain **OPEN**.
