# HEUREKA M_O and M_T: obstruction to a second internal infinitesimal direction

**Date:** 5 December 2026  
**Status:** numerical infinitesimal-mobility audit at five configurations; not a global finite-mobility proof.

## Question

Can either of the two analytically reconstructed Stachel HEUREKA branches, octahedral \(M_O\) or tetrahedral \(M_T\), supply two independent internal tangent directions, so that a curvature two-form can be evaluated on a genuine two-dimensional admissible base?

## Quotient construction

The full ideal mechanism has 120 body-twist coordinates and 120 scalar revolute-joint constraints. Let \(J(t)\) be the assembled constraint Jacobian and \(G(t)\in\mathbb R^{120\times6}\) the six global rigid-motion columns. A complete QR factorization gives an orthonormal basis \(Z(t)\in\mathbb R^{120\times114}\) of the complement of global \(SE(3)\).

The quotient Jacobian is
\[
J_{\rm red}(t)=J(t)Z(t).
\]
Its right nullity is the internal infinitesimal mobility after quotienting global rigid motions. The unique null vector is compared with the independently finite-differenced branch tangent. The next singular vector is the closest independent candidate direction and is tested directly against the joint constraints.

## Results

For \(M_O\), the audit samples \(t=0.25,\,(3-\sqrt5)/2,\,0.5,\,(\sqrt5-1)/2,\,0.75\). For the separate tetrahedral branch \(M_T\), it samples \(\lambda=0.1,\,0.2,\,1/3,\,0.4,\,0.49\). At each sample it requires:
- full Jacobian rank 113 and nullity 7;
- global rigid-motion rank 6;
- quotient dimension 114 and quotient rank 113;
- exactly one internal null direction;
- alignment of that direction with the corresponding independently finite-differenced branch tangent;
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

For the tetrahedral branch the quotient result is:

| \(\\lambda\) | full rank | full nullity | quotient internal nullity | nearest nonzero quotient singular value | tangent alignment |
|---:|---:|---:|---:|---:|---:|
| 0.100000 | 113 | 7 | 1 | 0.1841238636 | 1.000000000000000 |
| 0.200000 | 113 | 7 | 1 | 0.1613561697 | 1.000000000000000 |
| 0.333333 | 113 | 7 | 1 | 0.1092861630 | 1.000000000000000 |
| 0.400000 | 113 | 7 | 1 | 0.0707202723 | 1.000000000000000 |
| 0.490000 | 113 | 7 | 1 | 0.0074192918 | 1.000000000000000 |

We also probed the approach to the excluded M_T endpoint from below:

| \(\lambda\) | quotient internal nullity | nearest nonzero quotient singular value |
|---:|---:|---:|
| 0.49900 | 1 | \(7.4230370\times10^{-4}\) |
| 0.49990 | 1 | \(7.4230745\times10^{-5}\) |
| 0.49999 | 1 | \(7.4230749\times10^{-6}\) |

The gap decreases by approximately a factor of ten whenever \(0.5-\lambda\) decreases by a factor of ten. This is strong numerical evidence for a singular loss of rank in the limit, but \(\lambda=1/2\) is excluded from the reconstruction and **the endpoint Jacobian rank has not been evaluated**. We therefore do not claim that a second tangent exists at the endpoint.

Thus both separately audited branches have one internal infinitesimal DOF, not two. On \(M_T\), the gap narrows toward the excluded \(\\lambda=1/2\) endpoint, which the geometric reconstruction identifies as a singular double-covered-panel limit; the current samples do not establish the rank at that endpoint. The expanded M_O/M_T quotient audit, including the three near-endpoint M_T probes, and all regression tests passed in CI run **47549655066**.

The script reports singular values, tangent alignment and constraint residuals in machine-readable form.

## Mathematical consequence

At the audited configurations, each of the ideal constrained \(M_O\) and \(M_T\) branches has one internal infinitesimal degree of freedom, not two. They are two separately parameterized one-dimensional branches, not evidence for a two-dimensional smooth admissible family or a configuration-space intersection. Therefore the proposed second independent tangent cannot be introduced while preserving either branch's current constraints. A curvature two-form restricted to either one-dimensional branch vanishes identically; this is a dimensional statement, not a measured zero-curvature result.

To study nonzero curvature, one must first define a different, genuinely two-dimensional admissible base. Possible model extensions must be explicit—for example, a second independent actuator/constraint parameter with a revised linkage, or a compliant/deformable model with specified extra coordinates and constitutive constraints. Merely adding an unconstrained parameter would measure an off-manifold artifact.

## Epistemic boundary

This audit is local and numerical at five configurations on each branch. It does not prove the global configuration space consists only of these two curves, does not establish whether the two branches meet in the full finite configuration space, does not determine the singular endpoint rank at \(\\lambda=1/2\), and does not establish a physical Cartan connection or curvature. The singular gap is a Jacobian-coordinate diagnostic, not a stiffness or energy.

Reproduction:
\`\`\`bash
python scripts/audit_vesica_jitterbug_mobility_obstruction.py
python -m unittest tests.test_vesica_jitterbug_mobility_obstruction -v
\`\`\`
