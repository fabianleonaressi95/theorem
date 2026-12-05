# HEUREKA M_O: obstruction to a second internal infinitesimal direction

**Date:** 5 December 2026  
**Status:** numerical infinitesimal-mobility audit at five configurations; not a global finite-mobility proof.

## Question

Can the mechanically constrained Stachel HEUREKA branch \(M_O\) supply two independent internal tangent directions, so that a curvature two-form can be evaluated on a genuine two-dimensional admissible base?

## Quotient construction

The full ideal mechanism has 120 body-twist coordinates and 120 scalar revolute-joint constraints. Let \(J(t)\) be the assembled constraint Jacobian and \(G(t)\in\mathbb R^{120\times6}\) the six global rigid-motion columns. A complete QR factorization gives an orthonormal basis \(Z(t)\in\mathbb R^{120\times114}\) of the complement of global \(SE(3)\).

The quotient Jacobian is
\[
J_{\rm red}(t)=J(t)Z(t).
\]
Its right nullity is the internal infinitesimal mobility after quotienting global rigid motions. The unique null vector is compared with the independently finite-differenced branch tangent. The next singular vector is the closest independent candidate direction and is tested directly against the joint constraints.

## Results

The audit samples \(t=0.25,\,(3-\sqrt5)/2,\,0.5,\,(\sqrt5-1)/2,\,0.75\). At each sample it requires:
- full Jacobian rank 113 and nullity 7;
- global rigid-motion rank 6;
- quotient dimension 114 and quotient rank 113;
- exactly one internal null direction;
- alignment of that direction with the \(M_O\) tangent;
- a nonzero singular gap to the nearest independent direction.

The computed results are identical at all five samples:

| (t) | full rank | full nullity | quotient internal nullity | nearest nonzero quotient singular value | tangent alignment |
|---:|---:|---:|---:|---:|---:|
| 0.250000 | 113 | 7 | 1 | 0.2364906241338105 | 1.000000000000000 |
| 0.381966 | 113 | 7 | 1 | 0.2364906241338102 | 1.000000000000000 |
| 0.500000 | 113 | 7 | 1 | 0.2364906241338106 | 1.000000000000000 |
| 0.618034 | 113 | 7 | 1 | 0.2364906241338104 | 1.000000000000000 |
| 0.750000 | 113 | 7 | 1 | 0.2364906241338104 | 1.000000000000000 |

The unique quotient-kernel direction is the branch tangent to floating-point precision. The second independent candidate has linearized constraint residual (0.2364906241) at every sample. The CI run **47549131407** passed the audit and all regression tests.

The script reports the full singular values, tangent alignment and constraint residuals in machine-readable form.

## Mathematical consequence

At the audited configurations, the ideal constrained \(M_O\) mechanism has one internal infinitesimal degree of freedom, not two. Therefore the proposed second independent tangent cannot be introduced while preserving the same constraints. A curvature two-form restricted to this one-dimensional base vanishes identically; this is a dimensional statement, not a measured zero-curvature result.

To study nonzero curvature, one must first define a different, genuinely two-dimensional admissible base. Possible model extensions must be explicit—for example, a second independent actuator/constraint parameter with a revised linkage, or a compliant/deformable model with specified extra coordinates and constitutive constraints. Merely adding an unconstrained parameter would measure an off-manifold artifact.

## Epistemic boundary

This audit is local and numerical at five configurations. It does not prove the global configuration space is a single smooth curve, does not cover the separate \(M_T\) branch, and does not establish a physical Cartan connection or curvature. The singular gap is a Jacobian-coordinate diagnostic, not a stiffness or energy.

Reproduction:
\`\`\`bash
python scripts/audit_vesica_jitterbug_mobility_obstruction.py
python -m unittest tests.test_vesica_jitterbug_mobility_obstruction -v
\`\`\`
