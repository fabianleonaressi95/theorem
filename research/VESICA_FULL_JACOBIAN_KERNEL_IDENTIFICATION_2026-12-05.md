# Full 20-body Jacobian kernel identification for the Stachel M_O branch

**Date:** 5 December 2026  
**Status:** numerical subspace identification at five regular branch samples.

## Question

The previous full revolute-joint audit found a 120 by 120 instantaneous Jacobian of rank 113 (nullity 7) at five sample configurations. A known Stachel branch tangent was admissible, but that alone did not establish that no additional infinitesimal modes existed.

This audit compares the **entire numerical kernel** with the span of the six global Euclidean rigid-body generators and the independently reconstructed Stachel branch tangent.

## Method

For each sampled parameter
\[
t\in\left\{0.25,\frac{3-\sqrt5}{2},0.5,
\frac{\sqrt5-1}{2},0.75\right\},
\]
form the full hinge Jacobian \(J(t)\in\mathbb R^{120\times120}\), compute its SVD kernel \(K(t)=\ker J(t)\), and construct
\[
E(t)=\operatorname{span}\{\text{six global }SE(3)\text{ generators},
\;\dot q_{\rm Stachel}(t)\}.
\]
The comparison uses principal cosines and the Frobenius norm of the difference of the two orthogonal projectors. Thus it tests equality of the two seven-dimensional subspaces, rather than only testing \(J\dot q_{\rm Stachel}\approx0\).

## Result and interpretation

The script reports, at each sample:
- Jacobian rank and nullity;
- rank of the seven expected generators;
- rank of the SVD kernel;
- all principal cosines between the expected and computed subspaces;
- normalized projector defect and relative residuals.

The audit passes only if the Jacobian has rank 113 and nullity 7, both candidate subspaces have dimension 7, and their principal-angle/projector comparison is within the stated numerical tolerance.

If the run passes, the supported conclusion is: **at these five sampled configurations, the full instantaneous kernel of the declared ideal 20-body/24-revolute-joint model is exactly the six global rigid motions plus the known Stachel tangent, to numerical precision.** This rules out an additional first-order infinitesimal mode at those samples in this model.

It does not prove global rigidity or global uniqueness of the motion; it does not exclude singular configurations between samples, disconnected assembly branches, finite-amplitude alternatives, or extra controls/constraints in a physical realization. The underlying model is analytical ideal geometry, not CAD metrology or an experimental mechanism.

## Reproduction

\`\`\`bash
python scripts/audit_vesica_full_jacobian_kernel_identification.py
python -m pytest -q tests/test_vesica_full_jacobian_kernel_identification.py
\`\`\`

**Epistemic status:** NUMERICALLY VERIFIED FULL-KERNEL IDENTIFICATION AT FIVE SAMPLES; NOT A GLOBAL MOBILITY OR PHYSICAL VALIDATION THEOREM.
