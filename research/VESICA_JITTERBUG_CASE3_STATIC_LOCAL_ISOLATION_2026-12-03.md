# Case-3 augmented static lift: local rank audit

**Date:** 3 December 2026  
**Issue:** #767  
**Status:** analytic augmented Jacobian implemented; numerical local-rank result obtained; interval certification remains open.

## Constraint map

The static lift uses 12 labelled physical DAP joint centres, eight panel offsets, and the two Case-3 spherical parameters. Thus the variable vector has 46 entries. The residual contains 24 plane incidences and 24 unit panel-edge equations (48 entries). The 8 panel labels and all 12 physical joints are retained; no coincident coordinates or repeated normals are collapsed.

For a panel-plane residual F(f,e)=n_f(theta_C,theta_D) dot x_e-h_f, the derivatives are dF/dx_e=n_f, dF/dh_f=-1, and dF/dtheta_a=(d n_f/dtheta_a) dot x_e. For a panel metric residual G(f,e,e')=||x_e-x_e'||^2-1, the point derivatives are 2(x_e-x_e') and its negative. The graph-normal parameter derivatives are obtained analytically by differentiating the closing-azimuth construction, not by finite differences.

## Candidate result

At (theta_C,theta_D)=(2pi/3,2pi/3), using the exact-radical point coordinates already recorded in the lift audit:

- 48 residuals, 46 variables;
- residual 2-norm approximately 1.26e-15;
- analytic-vs-central-FD relative Frobenius gaps: 2.0504e-11 (step 1e-5), 3.3740e-11 (1e-6), and 4.6148e-10 (1e-7);
- raw Jacobian numerical rank: 43, nullity 3;
- the three null directions are global translations of all 12 physical joint centres;
- after fixing the first joint centre as translation gauge, the matrix is 48 by 43 and has full column rank 43;
- smallest gauge-fixed singular value approximately 7.0076e-2;
- gauge-fixed condition number approximately 60.3.

The rank is stable at relative SVD thresholds 1e-12, 1e-10, 1e-8, and 1e-6 with unit scaling (lengths normalized to the unit panel edge, angles in radians).

## Interpretation

This is stronger than the earlier graph-only and multistart results: in the full augmented static incidence/metric system, the central candidate has no detected infinitesimal deformation once translations are fixed. A certified nonsingular 43-row minor would, by the inverse-function theorem, imply local isolation of the root of the full residual map (the remaining five equations are additional constraints).

The current implementation establishes the analytic derivative and a well-conditioned numerical full-column-rank result, but it does not yet provide a rigorous interval enclosure for a 43-by-43 minor. Therefore the conclusion is NUMERICALLY SUPPORTED LOCAL ISOLATION, not a formal interval-certified theorem. It says nothing about other disconnected lifts or global infeasibility away from this candidate.

## Reproduction

Run: python scripts/audit_vesica_jitterbug_case3_static_local_isolation.py

Run tests: python -m unittest tests.test_vesica_jitterbug_case3_static_local_isolation -v


## Interval minor certification attempt

A follow-on script selects 43 independent residual rows from the translation-gauge-fixed 48x43 Jacobian using deterministic re-orthogonalized pivoting. It then reconstructs the selected minor with outward-rounded interval arithmetic at 80 decimal digits and performs interval Gaussian elimination. The certificate is accepted only if every pivot interval and the final determinant interval exclude zero. The row selection is numerical, but this does not weaken the determinant enclosure: once the row indices are fixed, the interval calculation encloses that exact minor.

The script is deliberately limited to the specified candidate and branch. A successful nonzero determinant enclosure certifies full column rank of the augmented static Jacobian at this point, and hence infinitesimal isolation modulo translations. It does not by itself establish global uniqueness, finite mechanical motion, or nonexistence of other lifts.
