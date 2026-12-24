# Candidate curvature moments for Rizzo's characteristic radius

**Status: CONDITIONAL_DEFINITION / SCALING_IDENTITY / PHYSICAL_IDENTIFICATION_OPEN.**

This note proposes testable definitions for the two scalar-curvature moments mentioned in Rizzo's letter. They are hypotheses, not a reconstruction of an unstated formula in that letter.

## 1. Primary candidate: fourth spatial moment of a positive Weyl-curvature density

For a rotating vacuum exterior, the Ricci scalar vanishes, \(R=0\), while the Weyl curvature is nonzero. Therefore a Ricci-scalar-only moment would fail to measure the Kerr exterior.

Set
\[
\mathcal E=C_{\mu\nu\rho\sigma}C^{\mu\nu\rho\sigma},\qquad
\mathcal P={}^{\star}C_{\mu\nu\rho\sigma}C^{\mu\nu\rho\sigma},
\]
and define the nonnegative scalar
\[
\mathcal W=(\mathcal E^2+\mathcal P^2)^{1/2}.
\]
Both \(\mathcal E\) and \(\mathcal P\) have dimension \(L^{-4}\), so \(\mathcal W\) has dimension \(L^{-4}\). It includes parity-even and parity-odd Weyl information and is nonzero for generic Kerr curvature.

On a spatial slice \(\Sigma\), let \(l\) be signed proper distance from the throat and \(dV_\Sigma\) the induced proper volume. Define
\[
I_n=\int_\Sigma l^n\mathcal W^2\,dV_\Sigma.
\]
Since \([\mathcal W^2]=L^{-8}\), \([dV]=L^3\), and \([l^n]=L^n\),
\[
[I_n]=L^{n-5}.
\]
Thus \([I_4/I_2]=L^2\), and the primary candidate is
\[
\boxed{\bar r_{\rm W}=\sqrt{\frac{I_4}{I_2}}.}
\]
It is a fourth-to-second spatial moment radius of the Weyl-curvature density. It is not the Kerr horizon radius.

For a regular two-sided geometry, split the moments into the two sides:
\[
I_n^{\rm AT}=\int_{l<0}|l|^n\mathcal W^2dV,\qquad
I_n^{\rm PSU}=\int_{l>0}l^n\mathcal W^2dV.
\]
Here the labels follow the current signed-l convention: \(l<0\) Anti-Twin and \(l>0\) PSU. The signed third moment
\[
I_3^{\rm signed}=I_3^{\rm PSU}-I_3^{\rm AT}
\]
is an asymmetry diagnostic. It vanishes for an exactly reflection-symmetric profile; nonzero value signals side asymmetry, not rotation by itself.

## 2. Scaling test against Rizzo's two configurations

Assume a one-parameter family of geometrically similar profiles:
\[
\mathcal W_\lambda(l,\theta,\phi)
=\lambda^{-4}\mathcal W_1(l/\lambda,\theta,\phi),
\]
with the spatial volume scaling as \(dV_\lambda=\lambda^3dV_1\). Then
\[
I_n(\lambda)=\lambda^{n-5}I_n(1).
\]
In particular,
\[
I_2(\lambda)=\lambda^{-3}I_2(1),\qquad
I_4(\lambda)=\lambda^{-1}I_4(1),
\]
and hence
\[
\boxed{\bar r_{\rm W}(\lambda)=\lambda\bar r_{\rm W}(1).}
\]
For \(\lambda=2\), the candidate radius doubles exactly. If simultaneously \(m_2=m_1/2\), then \(m\bar r_{\rm W}\) is invariant. Rizzo's relation becomes the normalization condition
\[
\boxed{\frac{I_4}{I_2}=
\left(\frac{\alpha\hbar}{2mc}\right)^2.}
\]
This is a falsifiable condition on the actual curvature profile; it is not guaranteed by dimensional analysis alone.

## 3. Alternative candidates

### A. Ricci-scalar moments for a material core

If the configurations have nonzero Ricci scalar in the region of interest, define
\[
I_n^{(R)}=\int_\Sigma l^n R^2dV_\Sigma,\qquad
\bar r_R=\sqrt{\frac{I_4^{(R)}}{I_2^{(R)}}}.
\]
This has the same length dimension and scaling law under \(R_\lambda=\lambda^{-2}R_1(l/\lambda)\). It is appropriate for a matter-supported core, but not for a vacuum Kerr exterior where \(R=0\).

### B. Curvature-amplitude moments

Alternatively define
\[
J_p=\int_\Sigma \mathcal W^p\,dV_\Sigma.
\]
Since \([J_p]=L^{3-4p}\), the ratio \(J_1/J_2\) has dimension \(L^4\). Thus
\[
\bar r_J=\left(\frac{J_1}{J_2}\right)^{1/4}
\]
is another scale that transforms as \(\lambda\) for the same self-similar family. It is less directly a spatial fourth moment than the primary candidate.

## 4. Regularity and convergence requirements

The integrals must converge at both ends and remain finite at the throat. A regularized PSU–Anti-Twin core can satisfy this; the unmodified Kerr ring singularity cannot be included as an ordinary integration point. The spatial slice and its induced volume form must be specified. In a stationary axisymmetric metric one must use the actual induced three-metric determinant, not assume \(4\pi r^2dl\) unless spherical symmetry is present.

The Weyl pair \((\mathcal E,\mathcal P)\) is useful for Kerr because frame dragging generates a magnetic Weyl component. However, the proposed positive combination does not by itself encode the sign of rotation. The signed odd moments and the oriented tetrad/connection must retain that information.

## 5. Decision and status

Use \(\bar r_{\rm W}=\sqrt{I_4/I_2}\) as the **primary working hypothesis** for the rotating vacuum/exterior sector; use \(\bar r_R\) for a material region if Rizzo's scalar is specifically the Ricci scalar. Keep \(\bar r_J\) as a robustness comparison.

To decide which one Rizzo actually intended, compare the exact formulas and source definitions in his original calculation. No candidate is to be labelled as his formula until that comparison is made.

- Dimensional consistency: **PROVED** for the definitions above.
- Self-similar scaling law: **PROVED** under the stated scaling assumptions.
- Agreement with Rizzo's reported radius: **OPEN**.
- Finiteness for a regular PSU–Anti-Twin geometry: **CONDITIONAL** on the metric and curvature profile.
- Kerr rotation-sign information: requires oriented/odd data in addition to the positive scalar moment.
