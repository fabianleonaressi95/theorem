# PSU–Anti-Twin: variational tetrad junction and the interface-current gate

**Date:** 10 December 2026  
**Classification:** general variational junction identity for covariant TEGR; conditional application to the PSU throat.  
**Status:** the canonical coframe-flux jump condition is **PROVED** under the displayed action and regularity hypotheses. The PSU surface stress, matter spin current, and charge-transfer current remain **OPEN** because no microscopic interface Lagrangian has been specified.

## 1. Three distinct currents

The throat's Pin transition fixes how frame indices are compared. It does not specify interface matter or charge. Keep separate:

1. the coframe canonical momentum (teleparallel translational/gravitational boundary flux);
2. the Lorentz spin current, obtained by varying matter with respect to the independent spin connection;
3. an internal gauge current, obtained by varying a specified gauge field.

Only the first follows from pure TEGR. The other two require matter/interface actions.

## 2. Action and canonical momentum

On two smooth Lorentzian regions \(M_-\) and \(M_+\), separated by a timelike hypersurface \(\Sigma\), take
\[
R^a{}_b(\omega)=0,\qquad
T^a{}_{\mu\nu}=2\partial_{[\mu}e^a{}_{\nu]}
+2\omega^a{}_{b[\mu}e^b{}_{\nu]}.
\]
For definiteness, lower spacetime indices with the metric induced by the tetrad, set
\[
T_\mu:=T^\nu{}_{\nu\mu},
\]
and use the quadratic TEGR scalar convention
\[
\mathbb T=
\frac14T^{\rho\mu\nu}T_{\rho\mu\nu}
+\frac12T^{\rho\mu\nu}T_{\nu\mu\rho}
-T_\mu T^\mu.
\]
Use
\[
S_{\rm TEGR}=\frac1{2\kappa}\sum_{s=\pm}
\int_{M_s}d^4x\,e\,\mathbb T
\]
and add an independent interface functional \(S_\Sigma[e,\Psi,A,\ldots]\).

Define the coframe momentum density, fixing its sign convention by differentiation:
\[
\boxed{\Pi_a{}^{\mu\nu}:=
\frac{\partial(e\mathbb T/2\kappa)}
{\partial(\partial_\mu e^a{}_\nu)}.}
\]
Equivalently \(\Pi_a{}^{\mu\nu}=e\mathbb S_a{}^{\mu\nu}/\kappa\) if the superpotential \(\mathbb S\) is defined by this same derivative identity. This avoids importing a sign convention from a different torsion scalar.

The first variation on each side has the form
\[
\delta S_{\rm TEGR}=\sum_s\int_{M_s}\mathcal E_a{}^\nu
\delta e^a{}_\nu
+\sum_s\int_{\partial M_s}n_\mu^{(s)}
\Pi_{a,s}{}^{\mu\nu}\delta e^a{}_\nu.
\]

## 3. Distributional junction equation

Choose a common normal \(n\) directed from \(M_-\) to \(M_+\), and define \([X]=X_+-X_-\). The outward normal of \(M_-\) at \(\Sigma\) is \(+n\), while that of \(M_+\) is \(-n\). Therefore the sum of the two gravitational boundary variations is
\[
-\int_\Sigma d^3y\,[n_\mu\Pi_a{}^{\mu i}]\,\delta e^a{}_i.
\]
Adding the interface variation \(+\int_\Sigma(\delta S_\Sigma/\delta e^a{}_i)\delta e^a{}_i\), stationarity gives
\[
\boxed{[n_\mu\Pi_a{}^{\mu i}]
-\frac{\delta S_\Sigma}{\delta e^a{}_i}=0.}\tag{J}
\]
This is the distributional Euler–Lagrange identity for the chosen common normal and jump convention.

Define the surface stress by
\[
\tau_a{}^i:=+\frac1{\sqrt{|h|}}
\frac{\delta S_\Sigma}{\delta e^a{}_i}.
\]
Then
\[
\boxed{[n_\mu\Pi_a{}^{\mu i}]
=\sqrt{|h|}\,\tau_a{}^i.}\tag{J'}
\]
If \(S_\Sigma=0\), the canonical coframe flux is continuous. A nonzero jump must be supported by the surface variation. Reversing the jump convention reverses both sides.

The internal indices in (J) are compared after pulling both tetrad variations into the same interface frame using the already constructed Pin-valued seam transition. Thus the common-variation hypothesis means \(\delta e_-^a=\Lambda^a{}_b\delta e_+^b\) in the two local charts (with the corresponding tangent pullback). This is the distributional Euler–Lagrange condition for the displayed first-order action, assuming this matched induced tetrad variation and no additional boundary term changes the canonical momentum.

## 4. A separate gauge-current equation

Only if a gauge potential \(A_i\) is included in the interface action, define
\[
j_\Sigma^i=\frac1{\sqrt{|h|}}\frac{\delta S_\Sigma}{\delta A_i}.
\]
For a Maxwell bulk convention whose interface variation is
\[
-\int_\Sigma\sqrt{|h|}\,[n_\mu F^{\mu i}]\,\delta A_i,
\]
stationarity gives
\[
\boxed{[n_\mu F^{\mu i}]=j_\Sigma^i.}\tag{G}
\]
Gauge invariance, with no anomaly or boundary of \(\Sigma\), implies \(D_i j_\Sigma^i=0\). This is not the coframe momentum, torsion tensor, or Lorentz spin current. No PSU interface action \(S_\Sigma[A,\Psi]\) has yet been supplied, so (G) is a conditional template, not a derived charge-transfer law.

## 5. Lorentz spin current is a third variation

For matter coupled to the independent inertial spin connection,
\[
s_{ab}{}^\mu:=\frac1e\frac{\delta S_{\rm matter}}
{\delta\omega^{ab}{}_\mu}.
\]
Flatness constrains allowed infinitesimal variations to
\[
\delta\omega^{ab}{}_\mu=D_\mu\lambda^{ab}.
\]
The resulting equation and boundary term must be derived with this constrained variation. The Pin seam map does not determine \(s_{ab}{}^\mu\), and nonzero torsion alone is not a spin-current law.

## 6. Consequences for PSU and Q6

The Pin seam map in the throat transition note supplies the frame transition used to compare the \(a\)-indices in (J). It does not set \(\tau_a{}^i\), select an internal gauge group, or define six Q6 transformations.

The missing physical input is an explicit interface action \(S_\Sigma[e,\Psi,A,\ldots]\), including field content, transformations on both sides, Pin action on spinors, gauge representations, couplings, boundary terms, and a well-posed variational principle. Only then can \(\tau_a{}^i\), \(s_{ab}{}^i\), and \(j_\Sigma^i\) be evaluated.

Only after a separate physical state map to the 64 Q6 aggregates can operators be induced on Q6. The decomposition \(64=1+7+7+49\) must remain intact; the 49-dimensional mixed sector is not removed by this junction identity.

## 7. Executable certificate and status

Run:
\`\`\`bash
python -m pytest -q tests/test_psu_tetrad_variational_junction.py
python scripts/audit_psu_tetrad_variational_junction.py
\`\`\`
The finite regression checks the sign/orientation bookkeeping of (J), its equivalent stress form (J'), and the algebraic distinction between coframe-flux and separately postulated gauge-current jumps. It does not solve the Kerr-like throat field equations or derive a PSU matter action.

| Claim | Status |
|---|---|
| Distributional coframe junction from the displayed first variation | **PROVED**, conditional on the displayed action and common induced tetrad variation |
| Equivalent surface-stress form | **PROVED**, definition of \(\tau\) |
| Gauge-field jump law (G) | **CONDITIONAL**, Maxwell bulk term and interface coupling required |
| Gauge Ward identity | **CONDITIONAL**, gauge invariance and no anomaly/boundary |
| PSU surface stress, Lorentz spin current, internal charge current | **OPEN** |
| Six physical Q6 involutions induced by the interface | **OPEN** |

**Conclusion.** The universal variational junction law is now explicit. It identifies the flux that must jump and the functional derivative that supports it, without inventing the missing interface matter or six Q6 operators.
