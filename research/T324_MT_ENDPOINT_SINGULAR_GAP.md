# T324 — One-sided singular-gap audit at the M_T endpoint

**Status: NUMERIC.** This extends the existing M_T mobility audit toward the singular octahedral endpoint \(\lambda=1/2\).

## Method

For each \(\delta\in\{10^{-2},10^{-3},\ldots,10^{-8}\}\), set
\[
\lambda=\frac12-\delta.
\]
Construct the full \(120\times120\) instantaneous Jacobian for the 20-body, 24-revolute linkage. Remove the six global \(SE(3)\) modes by an orthogonal QR complement, giving a \(120\times114\) quotient Jacobian. Compute its singular values.

## Observed phenomenon

At every interior sample the quotient has one null direction, the known finite-branch tangent. The next singular value is nonzero but collapses linearly with \(\delta\). The script records the ratio
\[
\sigma_{\mathrm{coll}}(\lambda)/(1/2-\lambda)
\]
and checks that it stabilizes across the last four samples. The next singular value after the collapsing one is recorded separately; this audit does not assert a uniform positive lower bound for it.

This is evidence that the continuous labelled Jacobian limit at \(\lambda=1/2\) has at least one additional infinitesimal direction: the quotient nullity is at least two in the limit, provided the endpoint Jacobian is taken as the continuous limit of the same body/joint labelling.

## What this does — and does not — establish

- **NUMERIC:** two nearly equal nonzero quotient singular values collapse linearly toward the M_T endpoint.
- **NUMERIC INFERENCE:** the limiting labelled Jacobian has at least two extra infinitesimal null directions.
- **OPEN:** exact endpoint Jacobian rank.
- **OPEN:** whether the extra infinitesimal direction integrates to a finite motion.
- **OPEN:** whether such a motion can satisfy the endpoint panel-plane coincidences and cross-DAP axis identifications and continue onto the M_O branch.

In particular, an extra infinitesimal endpoint mode is necessary evidence for a possible branch switch, not proof of a branch switch. The distinct endpoint incidence fingerprints established in T312/T315 still have to be reconciled by an actual finite 20-body path.
