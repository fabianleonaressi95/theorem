# Case-3 augmented static lift: local isolation certificate

**Date:** 4 December 2026  
**Issue:** #767  
**Implementation PR:** #783  
**Status:** interval-certified infinitesimal isolation at the specified candidate, modulo translations.

## Constraint map

The static lift uses 12 labelled physical DAP joint centres, eight panel offsets, and the two Case-3 spherical parameters. The variable vector therefore has 46 entries. The residual contains 24 panel-plane incidences and 24 unit panel-edge equations (48 entries). All eight labelled panels and all 12 physical joints are retained; coincident coordinates and repeated normals are not collapsed.

For a panel-plane residual
\[
F_{f,e}=n_f(\theta_C,\theta_D)\cdot x_e-h_f,
\]
the derivatives are \(\partial_{x_e}F=n_f\), \(\partial_{h_f}F=-1\), and \(\partial_{\theta_a}F=(\partial_{\theta_a}n_f)\cdot x_e\). For a panel metric residual
\[
G_{f,e,e'}=\|x_e-x_{e'}\|^2-1,
\]
the point derivatives are \(2(x_e-x_{e'})\) and its negative. The graph-normal parameter derivatives are obtained analytically by differentiating the closing-azimuth construction.

## Candidate and numerical cross-check

At \((\theta_C,\theta_D)=(2\pi/3,2\pi/3)\), using the exact-radical point coordinates recorded in the Case-3 lift audit:

- 48 residuals and 46 variables;
- residual 2-norm approximately \(1.25944\times10^{-15}\);
- analytic-vs-central-FD relative Frobenius gaps: \(2.0504\times10^{-11}\) (step \(10^{-5}\)), \(3.3740\times10^{-11}\) (\(10^{-6}\)), and \(4.6148\times10^{-10}\) (\(10^{-7}\));
- raw Jacobian numerical rank 43 and nullity 3;
- the three null directions are global translations, including the corresponding plane-offset shifts;
- after fixing the first physical joint centre as translation gauge, the Jacobian is \(48\times43\), with numerical full column rank;
- smallest gauge-fixed singular value approximately \(7.0076\times10^{-2}\), condition number approximately 60.3.

## Interval certificate

The certificate script selects 43 residual rows deterministically using re-orthogonalized greedy pivoting on the floating-point analytic Jacobian. This floating-point calculation selects the row indices only. The selected \(43\times43\) minor is then independently reconstructed with outward-rounded mpmath.iv interval arithmetic from the analytic expressions, with interval inputs for the exact constants and \(2\pi/3\).

At 80 decimal digits, interval Gaussian elimination completed with all 43 pivot intervals excluding zero. The resulting determinant enclosure is strictly negative, approximately
\[
\det J_{\mathrm{minor}}\in
[-1.345323635257292\times10^6,
 -1.345323635257290\times10^6],
\]
where the displayed bounds are rounded outward for readability; the full-precision enclosure is emitted by the script and CI log. Thus this selected minor is nonsingular, and the gauge-fixed augmented Jacobian has full column rank 43.

The selected 43 residual components define a square map from the 43 gauge-fixed variables to \(\mathbb R^{43}\). Its derivative is nonsingular at the candidate. By the inverse-function theorem, the candidate is an isolated zero of that square subsystem in a neighbourhood. Since every zero of the full 48-component residual map is also a zero of this subsystem, the candidate is therefore **locally isolated in the full augmented static lift**, modulo translations.

## Scope and limitations

This is a local statement about the specified exact candidate and the stated static incidence/metric constraint map. It does not establish global uniqueness, exclude disconnected lifts, prove a finite mechanical motion, certify collision freedom or thickness, or imply global infeasibility at other parameter values. It is not a certificate for the separate 20-body/24-revolute-joint dynamic mechanism.

## Reproduction

Run the numerical and interval audits:

python scripts/audit_vesica_jitterbug_case3_static_local_isolation.py

python scripts/audit_vesica_jitterbug_case3_static_minor_interval.py

Run regression tests:

python -m unittest tests.test_vesica_jitterbug_case3_static_local_isolation -v

The dedicated GitHub Actions workflow runs both audits and the regression tests.
