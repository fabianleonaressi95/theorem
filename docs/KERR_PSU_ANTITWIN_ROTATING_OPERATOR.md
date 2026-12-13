# Kerr operator for the PSU–Anti-Twin fourth-moment programme

**Status: EXACT_FORMULA / NUMERIC_IDENTITY_CHECKS / PHYSICAL_IDENTIFICATION_OPEN.**

## 1. Why Kerr changes the problem

Kerr is stationary and axisymmetric, not spherical. Rotation introduces the (t\)-\(\phi) cross term and couples the radial problem to the azimuthal number (m). A static, axisymmetric scalar mode with (m=0) does not probe the explicit (am\omega) coupling; to see frame dragging in the separated scalar equation one must retain nonzero (m\) and/or nonzero frequency.

In Boyer–Lindquist coordinates, (G=c=1):
\[
\Sigma=r^2+a^2\cos^2\theta,\qquad
\Delta=r^2-2Mr+a^2.
\]
The scalar wave equation separates with
\(\Phi=e^{-i\omega t}e^{im\phi}S_{\ell m}(\theta)R_{\ell m}(r)\). The radial equation is
\[
\frac{d}{dr}\!\left(\Delta\frac{dR}{dr}\right)
+V_K(r)R=0,
\]
\[
V_K=\frac{[(r^2+a^2)\omega-am]^2}{\Delta}
-a^2\omega^2+2am\omega-\mu_s^2r^2-\lambda_{\ell m}.
\]
Here \(\lambda_{\ell m}\) is the angular separation eigenvalue in the chosen convention. The full Green operator requires the spheroidal angular equation, radial boundary conditions, and a frequency prescription; the radial potential is not itself that Green operator.

## 2. What can be concluded about the Anti-Twin throat

The Kerr horizons are \(r_\pm=M\pm\sqrt{M^2-a^2}\). The extremal case \(|a|=M\) has a double root of \(\Delta\). The standard maximal analytic extension has a ring singularity at \(\Sigma=0\), and its negative-(r\) region is not a smooth, traversable throat. Therefore we must **not** identify the Kerr ring or the negative-(r\) sheet with the regular Anti-Twin throat by assertion.

For the PSU–Anti-Twin model, the appropriate next step is a *Kerr-inspired rotating throat geometry* with a regular signed proper-distance coordinate \(l\), a specified coframe, and matching data at \(l=0\). Its metric functions must be derived or explicitly declared as an ansatz. Only then can the Kerr rotational coupling be projected into \(P_{AT},P_{PSU},P_{49}\).

## 3. Fourth-moment block target

Retain the established sector convention:
\[
P_{AT}=P_7\otimes P_0,\quad
P_{PSU}=P_0\otimes P_7,\quad
P_{49}=P_7\otimes P_7.
\]
For a rotating Green operator \(\mathcal G_{K}(\omega,m;a)\), the decisive blocks are
\[
P_{AT}\mathcal G_KP_{PSU},\qquad
P_{AT}\mathcal G_KP_{49},\qquad
P_{PSU}\mathcal G_KP_{49}.
\]
The rotation-odd part is isolated by
\[
\mathcal G_{odd}(a)=\tfrac12[\mathcal G_K(a)-\mathcal G_K(-a)].
\]
This is the clean test for whether the rotational term opens an AT–PSU channel that was absent in the static fourth-moment lift. The scalar radial potential above predicts a spin-reversal relation \((a,m)\mapsto(-a,-m)\); it does not by itself predict a nonzero throat-transfer block.

## 4. Audit

The companion script checks the Schwarzschild limit, the \((a,m)\mapsto(-a,-m)\) symmetry, and the static \(m=0\) potential identity. These are algebraic/numerical consistency checks, not a simulation of a traversable Kerr wormhole.

## 5. Required inputs before a physical Q6 projection

1. Regular rotating throat metric and coframe \(e^a(l,\theta)\), including the signed continuation across \(l=0\).
2. Choice of field (scalar, vector, tetrad/torsion perturbation) and its spin-weighted/separated equations.
3. Boundary/matching conditions at the throat and at both asymptotic ends.
4. A declared map from angular/radial modes to the 64 Q6 states, preserving the \(1+7+7+49\) splitting.

Until these are supplied, the Kerr-to-Q6 block coupling is **OPEN**, not a numerical result to be invented.
