# PSU black-hole / white-hole inversion: regular-throat audit

Date: 2026-12-07  
Status: exact geometric identities plus a reference-metric diagnostic; no black-to-white transition solution claimed.

## 1. PSU sector exchange

Preserve the PSU construction:
- (l<0): PSU sector;
- (l=0): common throat / transition surface;
- (l>0): Anti-Twin sector;
- (g^pm=g^c\pm g^r);
- (
abla_\mu J^\mu=0) is a required conservation law; the PSU-to-Anti-Twin dynamical orientation remains open.

Define the candidate involution
\[
\mathscr I:(t,l)\mapsto(-t,-l),\qquad \mathscr I^2=1.
\]
The desired sector-exchange parity is
\[
\mathscr I^*g^c=g^c,\qquad
\mathscr I^*g^r=-g^r,
\]
hence (\mathscr I^*g^+=g^-). This is a symmetry condition to impose and test, not a derived dynamical transition.

In null coordinates (u=t-l,\ v=t+l), the same involution is
\[
\mathscr I:(u,v)\mapsto(-u,-v).
\]
For spherical symmetry used only as a diagnostic, define
\[
\theta_+=\frac{2\partial_v\rho}{\rho},\qquad
\theta_-=\frac{2\partial_u\rho}{\rho}.
\]
The involution reverses both null expansions. Thus a future-trapped region ((\theta_+<0,\theta_-<0)) is mapped to a past anti-trapped region ((\theta_+>0,\theta_->0)). This is the precise causal meaning of the black-hole / white-hole time-reversal analogy. It does not prove that a physical black hole evolves into a white hole.

## 2. Regular two-ended throat test

Use proper radial distance (l) and the static, spherically symmetric reference metric
\[
ds^2=-N(l)^2dt^2+dl^2+\rho(l)^2d\Omega^2.
\]
For a reflection-symmetric throat require
\[
N(-l)=N(l),\quad \rho(-l)=\rho(l),\quad
\rho(0)=\rho_0>0,\quad \rho'(0)=0,\quad
\rho''(0)>0.
\]
If (N(0)>0), there is no horizon at the throat. A smooth reference profile is
\[
N(l)=1,\qquad \rho(l)=\sqrt{l^2+a^2},\quad a>0.
\]
It has two asymptotically flat ends and a regular minimal sphere at (l=0). It is an Ellis–Bronnikov-type wormhole reference, not the anisotropic PSU solution and not a black-hole metric.

## 3. Einstein-equation gate: NEC

Write (N=e^{\Phi}). In an orthonormal static frame, the radial null-energy combination for this metric is
\[
8\pi G(\varepsilon+p_l)
=\frac{2}{\rho}(\Phi'\rho'-\rho'').
\]
At a regular flaring-out throat with finite \,\(\Phi\),
\[
8\pi G(\varepsilon+p_l)|_{l=0}
=-\frac{2\rho''(0)}{\rho(0)}<0.
\]
Therefore a static, traversable throat of this type violates the radial null energy condition at the throat. For the reference profile (\rho=\sqrt{l^2+a^2},N=1),
\[
8\pi G(\varepsilon+p_l)=-\frac{2a^2}{(l^2+a^2)^2},
\qquad
8\pi G(\varepsilon+p_l)|_0=-\frac2{a^2}.
\]
This is an exact consequence of the Einstein equations for the chosen metric ansatz. It identifies the required stress-energy property; it does not specify a viable matter model.

If instead (N(0)=0), the static lapse vanishes and the throat is a horizon candidate. The regular traversable-throat argument above no longer applies. A black/white horizon pair must then be treated in horizon-regular coordinates and its causal extension checked separately.

## 4. What the audit does and does not establish

**Established by construction**
- the proposed inversion is an involution;
- even (N,\rho) give a reflection-symmetric two-ended reference geometry;
- the reference throat is smooth, has positive areal radius, and flares out;
- the radial NEC combination is negative at the throat;
- time reversal reverses the two null expansions.

**Still open**
- a Lorentzian metric solving the Einstein equations with the PSU toroidal anisotropy;
- a regular horizon-penetrating black/white causal extension, if horizons are intended;
- a matter/action model sourcing the required stress tensor;
- matching conditions and conserved-current flux at (l=0);
- identification of Q6/Hodge–Whitney triplets with (g^c,g^r), expansion, shear, or toroidal anisotropy;
- whether the inversion is a symmetry of the full dynamics or merely of a time-symmetric background.

## 5. Preserve the PSU toroidal triplet

The spherical reference metric is only a throat diagnostic. The PSU anisotropy must remain explicit:
\[
A_1=\frac1r,\quad A_2=\frac1{R+r},\quad
A_3=\frac{R}{r(R+r)},\quad A_1=A_2+A_3.
\]
For (R=r/2), the ratio is (3:2:1). The next geometric model must promote the PSU spatial sector to an anisotropic/toroidal metric or coframe and check regularity of all three independent directions at (l=0); it must not replace the construction with a generic spherical wormhole.

## 6. Reproducible audit

Run:
\
    python -m scripts.audit_psu_black_white_throat

The script checks the reference profile, parity, throat conditions, exact NEC expression at the throat, and null-expansion reversal at the level of the defining formulas. It does not numerically solve Einstein's equations.
