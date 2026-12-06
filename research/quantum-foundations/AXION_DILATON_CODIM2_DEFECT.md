# Codimension-two axion–dilaton defect: local solution and SL(2,Z) test of the Krystal step

**Branch:** research/chemistry-geometry-optical-spectra  
**Status:** DERIVED local solution in the F=0 sector; DERIVED obstruction for the standard parabolic axion monodromy to generate the dilaton scale step; global completion OPEN.

## 1. Start from the actual scalar normalization

Set the Maxwell field to zero, \(F=0\), and the potential to zero. This is a consistent truncation of the Einstein–Maxwell–axion–dilaton action: the Maxwell equation is satisfied, and the term \(aF\widetilde F\) vanishes. The remaining action is

\[
S=\frac{M_P^2}{2}\int d^4x\sqrt{-g}\left[
R-(\partial\sigma)^2-e^{2\sigma}(\partial a)^2
\right].
\]

Define the upper-half-plane coordinate

\[
\tau=a+i e^{-\sigma}=a+i\tau_2,\qquad \tau_2=e^{-\sigma}>0.
\]

Then

\[
\frac{\partial_\mu\tau\partial^\mu\bar\tau}{\tau_2^2}
=(\partial\sigma)^2+e^{2\sigma}(\partial a)^2,
\]

so the action becomes

\[
S=\frac{M_P^2}{2}\int\sqrt{-g}\left[
R-\frac{\partial\tau\cdot\partial\bar\tau}{(\operatorname{Im}\tau)^2}
\right].
\]

**Normalization warning.** The real-scalar kinetic term here is twice the coefficient often used in the standard Type-IIB Einstein-frame convention \(R-|\partial\tau|^2/(2\tau_2^2)\). The transverse conformal factor below is therefore \(\tau_2^2\), not \(\tau_2\), for this action. This factor must not be silently borrowed from a differently normalized supergravity action.

## 2. Field equations in the truncated sector

The scalar equation is

\[
\nabla^2\tau+
\frac{i}{\tau_2}\,\nabla_\mu\tau\nabla^\mu\tau=0
\]

(up to the equivalent complex-conjugate equation). Einstein's equation in trace-reversed form is

\[
R_{\mu\nu}=
\frac{1}{2\tau_2^2}
\left(
\partial_\mu\tau\partial_\nu\bar\tau+
\partial_\nu\tau\partial_\mu\bar\tau
\right).
\]

A holomorphic transverse profile \(\partial_{\bar z}\tau=0\) solves the scalar equation away from its punctures.

## 3. Local codimension-two solution

Use coordinates \((t,x,z,\bar z)\), with \(z=\rho e^{i\theta}\), and take

\[
\boxed{
ds^2=-dt^2+dx^2+\tau_2(z,\bar z)^2\,dz\,d\bar z,
\qquad \tau=\tau(z),\quad \partial_{\bar z}\tau=0.
}
\]

The Einstein equation for the transverse metric is satisfied locally because, for holomorphic \(\tau\),

\[
\partial_z\partial_{\bar z}\ln\tau_2
=-\frac{\partial_z\tau\,\partial_{\bar z}\bar\tau}{4\tau_2^2},
\]

and the Ricci tensor of the conformal transverse metric with conformal factor \(\tau_2^2\) supplies exactly the scalar stress tensor in the normalization of §1. The worldsheet components are flat and have zero scalar source.

For a unit axion winding choose

\[
\boxed{
\tau(z)=\tau_0+\frac{1}{2\pi i}\log\frac{z}{\ell}
}
\]

on a punctured simply connected patch, with \(\ell>0\) a reference length. Writing \(\tau_0=a_0+i\tau_{2,0}\),

\[
a(\rho,\theta)=a_0+\frac{\theta}{2\pi},\qquad
\tau_2(\rho)=\tau_{2,0}-\frac{1}{2\pi}\ln\frac{\rho}{\ell},
\]

and therefore

\[
\boxed{
\sigma(\rho)=-\ln\left[
\tau_{2,0}-\frac{1}{2\pi}\ln\frac{\rho}{\ell}
\right].
}
\]

After \(\theta\mapsto\theta+2\pi\),

\[
\tau\mapsto\tau+1,\qquad a\mapsto a+1,\qquad
\tau_2\mapsto\tau_2,\qquad \sigma\mapsto\sigma.
\]

Thus the physical axion is periodic modulo its unit shift, while the dilaton and the transverse metric are single-valued. This is the parabolic \(T\)-monodromy sector.

The local metric is

\[
ds^2=-dt^2+dx^2+
\left[\tau_{2,0}-\frac{1}{2\pi}\ln\frac{\rho}{\ell}\right]^2
(d\rho^2+\rho^2d\theta^2).
\]

It is valid only on a patch where \(\tau_2>0\), excluding the core \(\rho=0\). The puncture requires a string source/core completion. This local exterior solution does not by itself provide a globally complete, finite-energy cosmic string spacetime.

## 4. Direct test of the Krystal scale step

The proposed law is

\[
\sigma(\theta+\pi/4)-\sigma(\theta)=\ln\sqrt2.
\]

The unit axion-string monodromy just constructed gives instead

\[
\Delta_{\pi/4}a=\frac18,\qquad
\Delta_{2\pi}a=1,\qquad
\Delta\sigma=0.
\]

Therefore the standard \(T\)-monodromy realizes axion winding, **not** the proposed dilaton scale multiplication.

For a general modular transformation

\[
M=\begin{pmatrix}A&B\\C&D\end{pmatrix}\in SL(2,\mathbb Z),
\qquad \tau\mapsto\frac{A\tau+B}{C\tau+D},
\]

the imaginary part transforms as

\[
\tau_2\mapsto\frac{\tau_2}{|C\tau+D|^2},
\qquad
\sigma\mapsto\sigma+\ln|C\tau+D|^2.
\]

To obtain one Krystal step at a point requires

\[
|C\tau+D|^2=\sqrt2.
\]

But this factor depends on \(\tau\) in general. It is not a constant additive shift of the real dilaton along a whole angular orbit. For the standard parabolic \(T\) matrix, \(C=0,D=1\), so the shift is exactly zero. A nontrivial modular monodromy can act nontrivially on the axion–dilaton, but it does not automatically produce a uniform \(\ln\sqrt2\) dilaton increment.

There is also a discrete-versus-continuous distinction: a modular monodromy is attached to a complete loop around the defect. It does not by itself define eight physically distinct 45-degree stages. A 45-degree increment would require a specified eighth-root transition/covering structure, compatible with the charge lattice and all fields; no such structure has been derived here.

## 5. Maxwell sector: why the scalar solution is a truncation

The solution above has \(F=0\), so it solves the Maxwell equations trivially. This is intentional: it isolates and solves the gravitational axion–dilaton defect sector without pretending that the Maxwell field is already patched consistently.

For nonzero Maxwell flux, the duality transformation must act on the electromagnetic field-strength/dual-displacement doublet, not on \(\tau\) alone. The normalization of the topological term, electric/magnetic charge lattice, and defect couplings must be fixed before asserting an \(SL(2,\mathbb Z)\)-invariant quantum theory. That coupled charged-defect problem remains OPEN.

## 6. Electromagnetic duality: the charged-sector extension

Restore the Maxwell terms with the conventions of the parent EFT,

\[
\mathcal L_{\rm EM}
=-\frac14\tau_2 F_{\mu\nu}F^{\mu\nu}
-\frac14a F_{\mu\nu}\widetilde F^{\mu\nu},
\qquad \tau_2=e^{-\sigma}.
\]

In differential-form notation this is

\[
S_{\rm EM}=-\frac12\int\left(\tau_2 F\wedge *F+aF\wedge F\right).
\]

Define the dual field strength (often called the electromagnetic displacement)

\[
\boxed{\mathcal G:=\tau_2 *F+aF.}
\]

With this convention the source-free Maxwell equations are

\[
dF=0,\qquad d\mathcal G=0.
\]

With electric and magnetic sources, write instead

\[
dF=J_m,\qquad d\mathcal G=J_e,
\]

where \(J_m,J_e\) are the corresponding distributional three-form currents. The precise normalization of their integrals is fixed by the electric/magnetic charge lattice and has not been chosen here.

The pair \((\mathcal G,F)^T\) is the natural electromagnetic duality doublet for this convention. Under the axion shift \(T:\tau\mapsto\tau+1\),

\[
a\mapsto a+1,\qquad \tau_2\mapsto\tau_2,
\]

and therefore

\[
\boxed{
\begin{pmatrix}\mathcal G\\F\end{pmatrix}
\mapsto
\begin{pmatrix}1&1\\0&1\end{pmatrix}
\begin{pmatrix}\mathcal G\\F\end{pmatrix}.
}
\]

This is the electromagnetic counterpart of the parabolic monodromy found in §3. It is not correct to transform \(\tau\) while leaving the electromagnetic duality doublet untouched. In a quantum theory, the corresponding integral transformation acts on the quantized electric/magnetic charge lattice. In particular, transporting a magnetically charged state around a unit axion string shifts its electric charge by one magnetic-charge unit (the Witten-effect monodromy), with the sign depending on the charge and orientation conventions. This is a transformation of particle charge labels; it is not a flux integral over the string's linking circle.

For a general matrix \(M=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)\in SL(2,\mathbb Z)\), the compatible convention is

\[
\tau\mapsto\frac{A\tau+B}{C\tau+D},\qquad
\begin{pmatrix}\mathcal G\\F\end{pmatrix}
\mapsto M\begin{pmatrix}\mathcal G\\F\end{pmatrix}.
\]

This is a covariance statement for the source-free equations and the charge lattice, provided the full spectrum and source couplings transform consistently. It is not by itself proof that the particular EFT, with arbitrary matter content and arbitrary defect couplings, has an exact quantum \(SL(2,\mathbb Z)\) symmetry. Charge quantization and the normalization/period of \(a\) must be specified.

### What this does and does not solve

- **DERIVED:** the Maxwell equations can be written as \(dF=0\), \(d\mathcal G=0\) with \(\mathcal G=\tau_2*F+aF\), for the action normalization above.
- **DERIVED:** the unit axion shift acts as the \(T\) matrix on \((\mathcal G,F)\); it produces the familiar electric/magnetic charge-lattice shear.
- **NOT YET SOLVED:** a nonzero-\(F\) configuration satisfying the coupled Maxwell, axion, dilaton and Einstein equations in the codimension-two geometry. The stress tensor of \(F\) gravitates, and \(F^2,F\widetilde F\) generally source the scalar equations. One cannot simply superpose an arbitrary Maxwell field on the \(F=0\) metric.
- **OPEN:** a globally regular charged string core, its quantized source action, and a complete solution with nonzero electromagnetic flux.

A null Maxwell field obeying \(F^2=F\widetilde F=0\) removes the two algebraic scalar source invariants, but its stress tensor is generally nonzero. It therefore does not automatically preserve the product metric of §3; a back-reacted geometry or a controlled probe/linearized approximation would still have to be constructed.

### Consequence for the proposed \(\sqrt2\) step

The \(T\) monodromy acts nontrivially on the electromagnetic charge lattice while leaving \(\tau_2\), and hence \(\sigma\), unchanged. It therefore cannot generate

\[
\Delta\sigma=\ln\sqrt2
\]

by itself. A different modular element can change \(\tau_2\) by the state-dependent factor \(|C\tau+D|^{-2}\), but a constant 45-degree scale increment would require additional structure and a demonstrated solution of the coupled field equations. The electromagnetic charge shear is not that missing derivation.

## 7. Back-reacted cylindrical Maxwell branch and a dyonic no-go within the minimal ansatz

We now restore the complete Einstein–Maxwell–axion–dilaton action with the same conventions as the parent EFT and set \(V=0\):

\[
S=\int d^4x\sqrt{-g}\left[
\frac{M_P^2}{2}\left(R-(\partial\sigma)^2-e^{2\sigma}(\partial a)^2\right)
-\frac14e^{-\sigma}F_{\mu\nu}F^{\mu\nu}
-\frac14aF_{\mu\nu}\widetilde F^{\mu\nu}
\right].
\]

The coupled field equations are

\[
\boxed{
\nabla_\mu\!\left(e^{-\sigma}F^{\mu\nu}
+a\widetilde F^{\mu\nu}\right)=0,\qquad dF=0,
}
\]

\[
\boxed{
M_P^2\left[\Box\sigma-e^{2\sigma}(\partial a)^2\right]
+\frac14e^{-\sigma}F_{\mu\nu}F^{\mu\nu}=0,
}
\]

\[
\boxed{
M_P^2\nabla_\mu(e^{2\sigma}\nabla^\mu a)
-\frac14F_{\mu\nu}\widetilde F^{\mu\nu}=0,
}
\]

and

\[
M_P^2G_{\mu\nu}=T^{(\sigma,a)}_{\mu\nu}+T^{(F)}_{\mu\nu},
\]

where

\[
T^{(\sigma,a)}_{\mu\nu}
=M_P^2\left[
\partial_\mu\sigma\partial_\nu\sigma
+e^{2\sigma}\partial_\mu a\partial_\nu a
-\frac12g_{\mu\nu}\big((\partial\sigma)^2+e^{2\sigma}(\partial a)^2\big)
\right],
\]

\[
T^{(F)}_{\mu\nu}
=e^{-\sigma}\left[
F_{\mu\rho}F_\nu{}^\rho-\frac14g_{\mu\nu}F^2
\right].
\]

The topological term \(aF\widetilde F\) contributes to the axion and Maxwell equations but not directly to the metric stress tensor.

### 7.1 Cylindrical symmetry ansatz

Let \(x\) be the coordinate along the string and take

\[
ds^2=e^{2A(r)}(-dt^2+dx^2)+e^{2B(r)}dr^2+C(r)^2d\theta^2,
\]

\[
\sigma=\sigma(r),\qquad a=a_0+\frac{n}{2\pi}\theta,
\qquad n\in\mathbb Z,
\]

and the most economical worldsheet-Lorentz-invariant Maxwell ansatz

\[
F=E(r)\,dt\wedge dx+P(r)\,dr\wedge d\theta.
\]

Here \(E\) is the electric field parallel to the string and \(P\) describes a magnetic field parallel to the string. This is a symmetry-restricted ansatz, not the most general Maxwell field.

The Bianchi identity gives

\[
E'(r)=0,
\]

while \(P(r)\) is not constrained by \(dF=0\) for this two-form ansatz. The source-free Maxwell equation \(d\mathcal G=0\), with \(\mathcal G=e^{-\sigma}*F+aF\), separates into

\[
\frac{d}{dr}\left(e^{-\sigma}P(r)\frac{e^{2A-B}}{C}\right)=0,
\qquad
\frac{n}{2\pi}E=0.
\]

Consequently, for a genuine axion winding \(n\ne0\),

\[
\boxed{E=0.}
\]

This is a useful obstruction: **a dyonic configuration with both \(E\ne0\) and \(P\ne0\) is incompatible with this minimal cylindrically symmetric, worldsheet-Lorentz-invariant ansatz.** It is not a no-go theorem for the full theory. A dyonic solution would have to relax at least one of these assumptions—for example by including additional mixed components of \(F\), nontrivial angular dependence with duality patching, or worldsheet fields that break the assumed Lorentz symmetry.

The surviving magnetic branch has the first integral

\[
\boxed{
e^{-\sigma}P(r)\frac{e^{2A-B}}{C}=Q_B,
\qquad
P(r)=Q_B\,C\,e^{B-2A+\sigma},
}
\]

where \(Q_B\) is an integration constant. It is a longitudinal magnetic-flux parameter, not a point-particle magnetic monopole charge.

For this branch,

\[
F_{\mu\nu}F^{\mu\nu}
=2P(r)^2e^{-2B}C^{-2}
=2Q_B^2e^{-4A+2\sigma},
\qquad
F_{\mu\nu}\widetilde F^{\mu\nu}=0.
\]

The axion equation is then satisfied away from the core by the angular winding profile, while the dilaton equation reduces to

\[
\boxed{
M_P^2e^{-2B}
\left[
\sigma''+
\left(2A'-B'+\frac{C'}{C}\right)\sigma'
\right]
-\frac{M_P^2n^2e^{2\sigma}}{4\pi^2C^2}
+\frac{Q_B^2e^{-4A+\sigma}}{2}=0.
}
\]

This is the explicit radial scalar equation including the magnetic back-reaction. The remaining independent Einstein equations are obtained by substituting the same ansatz into the tensor equation above; they must be solved together with this equation and the Maxwell first integral. No fixed-background superposition is being assumed.

### 7.2 Interpretation and boundary-value problem

This branch is the natural first nonzero-Maxwell sector to investigate: a magnetic field parallel to the string can source the dilaton through \(F^2\), while \(F\widetilde F=0\) leaves the axion winding equation unsourced by the electromagnetic pseudoscalar invariant.

It is not yet a globally regular string solution. To establish one, the radial Einstein system must be integrated with:
- regular-core or explicitly sourced boundary conditions at \(r=0\);
- \(C(r)\sim r\) and finite curvature at a regular axis, if a smooth core is intended;
- a specified asymptotic geometry and finite-energy/finite-flux conditions;
- a quantized normalization for \(n\), \(Q_B\), and the electromagnetic charge lattice.

A useful comparison exists in the literature: Morris constructs flux-trapping dilaton–Maxwell string solutions and uses \(SL(2,\mathbb R)\) solution-generating transformations to obtain axion–dilaton–Maxwell configurations. Those solutions are not the same as the gravitating action and winding ansatz here, so they are a benchmark and not a substitute for solving this boundary-value problem (J. R. Morris, *Phys. Lett. B* 641 (2006) 1–5, arXiv:hep-th/0608101, DOI 10.1016/j.physletb.2006.08.028).

### 7.3 Why this does not yet yield the \(\sqrt2\) law

The magnetic branch sources \(\sigma(r)\) through \(F^2\), but its ansatz is radial and does not imply

\[
\sigma(\theta+\pi/4)-\sigma(\theta)=\ln\sqrt2.
\]

The angular dependence remains the axion winding \(a=n\theta/(2\pi)\). A radial dilaton profile sourced by magnetic flux is not an angular scale cascade. To derive the proposed law one would need a different, explicitly duality-twisted angular ansatz and a solution of its coupled Einstein and Maxwell constraints. That construction remains OPEN.

## 8. Epistemic status and next equations

- **DERIVED:** the scalar sector of the existing action is the upper-half-plane sigma model for \(\tau=a+i e^{-\sigma}\).
- **DERIVED:** the local holomorphic codimension-two solution above solves the source-free field equations away from its puncture, with the conformal factor appropriate to the action's actual kinetic normalization.
- **DERIVED:** its unit parabolic monodromy is \(\tau\mapsto\tau+1\), which winds the axion and leaves \(\sigma\) unchanged.
- **DERIVED:** this standard defect does not realize the Krystal \(\sqrt2\) dilaton step.
- **DERIVED:** within the minimal cylindrical, worldsheet-Lorentz-invariant ansatz of §7, nonzero axion winding forces the longitudinal electric component to vanish; a purely magnetic longitudinal-flux branch remains.
- **OPEN:** solving the full radial Einstein boundary-value problem for that magnetic branch, constructing a dyonic solution outside the minimal ansatz, a globally complete core, and any alternative duality/covering construction that could realize the proposed scale law.
- **NOT CLAIMED:** a complete cosmic-string solution with core, a solution of the original charged Einstein–Maxwell system, or a derivation of the Kathara rule from \(SL(2,\mathbb Z)\).

## References

1. *Warped AdS6 × S2 in Type IIB supergravity III: Global solutions with seven-branes*, for axion–dilaton monodromy and the distinction between classical \(SL(2,\mathbb R)\) and quantum \(SL(2,\mathbb Z)\): https://escholarship.org/uc/item/80c1s16n
2. *7-branes and their monodromies*, for holomorphic axio-dilaton profiles and \(SL(2,\mathbb Z)\) patching: https://arxiv.org/abs/1107.3732
3. *Axion strings and their dual two-form description*, JHEP 09 (2022) 149, for axion winding, dualization and string source actions: https://link.springer.com/article/10.1007/JHEP09(2022)149
4. Stephen C. Davis, Pierre Binétruy and Anne-Christine Davis, “Local axion cosmic strings from superstrings,” *Physics Letters B* 611 (2005) 39–52, DOI: https://doi.org/10.1016/j.physletb.2005.02.038. This studies a different model with a gauge field and spatially varying dilaton that can render local defects finite-energy; it is not the solution derived above.
5. John R. Morris, “Generalized dilaton-Maxwell cosmic string and wall solutions,” *Physics Letters B* 641 (2006) 1–5, arXiv:hep-th/0608101, DOI: https://doi.org/10.1016/j.physletb.2006.08.028. Its flat-background flux-trapping solutions and (SL(2,\mathbb R)) solution-generating method are related precedents, but use different assumptions and are not identified with the gravitating solution proposed here.
6. Caroline dos Santos da Silva, *Cosmic strings and scalar tensor gravity*, PhD thesis, Durham University (1999), especially Chapter 3 on axionic-dilatonic strings and dyonic universes: https://etheses.dur.ac.uk/id/eprint/4577/. This is a separate model and is cited as background, not as a derivation for the present action.


## 9. Kerr magnetosphere and photon-polarization transport

This section replaces the overly restrictive cylindrical ansatz of §7 for the astrophysical question. The background is a rotating Kerr black hole, surrounded by a magnetized plasma. The black hole is not assumed to be a material conductor: the electromagnetic field and currents are supported by the exterior plasma and its boundary conditions. A rotating horizon can exchange rotational energy and angular momentum with that magnetosphere.

### 9.1 Kerr background and controlled approximation

Use Boyer–Lindquist coordinates \((t,r,\vartheta,\varphi)\), with mass \(M\), angular momentum \(J\), and Kerr parameter \(a_K=J/M\) (this symbol is distinct from the axion field \(a(x)\)). Define

\[
\Sigma=r^2+a_K^2\cos^2\vartheta,\qquad
\Delta=r^2-2Mr+a_K^2.
\]

The metric is

\[
\begin{aligned}
ds^2={}&-\left(1-\frac{2Mr}{\Sigma}\right)dt^2
-\frac{4M a_K r\sin^2\vartheta}{\Sigma}\,dt\,d\varphi
+\frac{\Sigma}{\Delta}dr^2+\Sigma d\vartheta^2\\
&+\left(r^2+a_K^2+
\frac{2M a_K^2r\sin^2\vartheta}{\Sigma}\right)
\sin^2\vartheta\,d\varphi^2.
\end{aligned}
\]

The outer horizon is at \(r_+=M+\sqrt{M^2-a_K^2}\). We first solve the matter equations on this fixed geometry (test-field / prescribed-plasma approximation). This requires the electromagnetic and scalar stress tensors to be small compared with the curvature scale of the Kerr background in the region being modeled. If that condition fails, the Einstein equation must be solved with the full matter stress tensor; Kerr is then only the zeroth-order seed, not the exact metric.

### 9.2 Maxwell equations with a plasma current

With the action normalization of §§5–7, introduce the excitation two-form

\[
\mathcal G=e^{-\sigma}*F+aF.
\]

In the presence of an electric four-current \(j^\mu\), the Maxwell system is

\[
dF=0,\qquad d\mathcal G=*j^\flat
\]

(up to the orientation/sign convention used to define the Hodge dual and current three-form). In tensor notation we choose

\[
\boxed{
\nabla_\mu\left(e^{-\sigma}F^{\mu\nu}
+a\widetilde F^{\mu\nu}\right)=j^\nu.
}
\]

The plasma current is not an optional decorative addition: it must be determined by a plasma model or by a controlled force-free limit. In the magnetically dominated, highly conducting force-free approximation one imposes

\[
F_{\mu\nu}j^\nu=0,\qquad
F_{\mu\nu}\widetilde F^{\mu\nu}=0,\qquad
F_{\mu\nu}F^{\mu\nu}>0,
\]

with the last two inequalities/equalities understood in the usual convention where \(F^2>0\) denotes magnetic dominance. These conditions are an approximation to a plasma with abundant charges and negligible inertia; they are not consequences of the vacuum Einstein–Maxwell equations. A resistive or kinetic plasma model is needed where force-free conditions fail, notably in current sheets and gaps.

The axion and dilaton equations retain electromagnetic sources:

\[
\boxed{
M_P^2\left[\Box\sigma-e^{2\sigma}(\nabla a)^2\right]
+\frac14e^{-\sigma}F_{\mu\nu}F^{\mu\nu}=0,
}
\]

\[
\boxed{
M_P^2\nabla_\mu(e^{2\sigma}\nabla^\mu a)
-\frac14F_{\mu\nu}\widetilde F^{\mu\nu}=0.
}
\]

Thus a magnetically dominated field can source the dilaton through \(F^2\), while a nonzero electromagnetic pseudoscalar invariant \(F\widetilde F\) sources the axion. In an ideal force-free region \(F\widetilde F=0\), but this need not hold in current sheets, reconnection layers, or non-ideal gaps. These are precisely regions where a simple force-free closure must be treated cautiously.

### 9.3 Current generation and the rotating black hole

A rotating Kerr horizon plus an externally supported magnetic flux can drive a stationary electromagnetic configuration. In a force-free magnetosphere, the current is part of the global solution: it is constrained by Maxwell's equations, force-free balance, regularity at the horizon, and an outer boundary condition. The Blandford–Znajek mechanism is the standard example of electromagnetic extraction of rotational energy from a spinning black hole through such a magnetosphere.

This does **not** mean that the horizon itself is a wire carrying an ordinary material current, nor that every polarized photon proves the existence of a black hole. The radiating charges are in the plasma. Synchrotron emission by accelerated charges is commonly polarized; the subsequent polarization is transported to the observer and modified by gravity, plasma propagation, and possibly the axion background. A polarized photon can also propagate through vacuum without a local current along its trajectory.

### 9.4 Geometric-optics polarization equation

Write a high-frequency electromagnetic wave locally as

\[
A_\mu=\Re\left\{(\mathcal A_\mu+O(\epsilon))
e^{i\Psi/\epsilon}\right\},\qquad
k_\mu=\nabla_\mu\Psi,
\]

where the wavelength is short compared with the background variation scales. At leading order, in the vacuum geometric-optics regime,

\[
k_\mu k^\mu=0,\qquad
k^\nu\nabla_\nu k^\mu=0,\qquad
k_\mu f^\mu=0.
\]

The polarization screen vector \(f^\mu\) is parallel transported in ordinary Maxwell theory:

\[
k^\nu\nabla_\nu f^\mu=0
\]

modulo the gauge freedom \(f^\mu\mapsto f^\mu+c k^\mu\). In Kerr, frame dragging therefore rotates the observed electric-vector position angle (EVPA) relative to a chosen screen basis. This is a genuine gravitational effect, often called gravitational Faraday rotation; it is achromatic in the geometric-optics limit.

For the axion coupling in the present action, the leading geometric-optics result in the convention \(\mathcal L\supset-\tfrac14 aF\widetilde F\) is an additional endpoint rotation

\[
\boxed{
\Delta\chi_{a}=\frac12\,[a(x_{\rm obs})-a(x_{\rm em})].
}
\]

More generally, if the topological coupling is written \(-\tfrac14 g_{a\gamma}aF\widetilde F\), then \(\Delta\chi_a=\tfrac12g_{a\gamma}\Delta a\). The numerical coefficient must be translated if a different normalization of \(F\widetilde F\), the dual tensor, or the axion field is adopted. This is a geometric-optics endpoint result; it is not a prediction of a particular value until the axion profile and coupling are fixed.

The observed EVPA can therefore be organized as

\[
\boxed{
\chi_{\rm obs}(\nu)=
\chi_{\rm em}
+\Delta\chi_{\rm Kerr}
+\Delta\chi_{\rm plasma}(\nu)
+\frac12g_{a\gamma}\,[a_{\rm obs}-a_{\rm em}]
\quad (\bmod\ \pi),
}
\]

where \(\Delta\chi_{\rm Kerr}\) is obtained by parallel transport along the Kerr null geodesic, and \(\Delta\chi_{\rm plasma}\) is computed from polarized radiative transfer. In a simple external Faraday screen,

\[
\Delta\chi_{\rm plasma}(\nu)=\mathrm{RM}\,\lambda^2,
\]

but near a black hole the plasma contribution can be internal, relativistic, inhomogeneous, and depolarizing; a single rotation measure may then be inadequate. The displayed sum is a useful separation of mechanisms, not a claim that realistic radiative transfer always factorizes into four independent scalar terms.

### 9.5 Observable discriminants

The model suggests a falsifiable decomposition rather than identifying every EVPA rotation with the axion:

1. **Kerr propagation:** achromatic at leading geometric-optics order and dependent on spin, viewing inclination, emission location, and photon trajectory. It can be computed by ray tracing and parallel transport (or the Walker–Penrose constant in the separable Kerr problem).
2. **External Faraday rotation:** approximately proportional to \(\lambda^2\); it changes with frequency and probes the magnetized electron column.
3. **Axion birefringence:** in the slowly varying, geometric-optics limit it is proportional to the endpoint difference \(g_{a\gamma}\Delta a\), and is achromatic at leading order. A time-dependent axion field can produce correlated temporal modulation.
4. **Emission physics:** the intrinsic EVPA and degree of polarization depend on the local magnetic field, electron distribution, optical depth, and radiative-transfer coefficients. These must be modeled rather than absorbed into a propagation angle.

A candidate axion signal must therefore survive a joint fit to multi-frequency Stokes \((I,Q,U,V)\) data, a Kerr ray-tracing model, and a plasma/radiative-transfer model. A chromatic \(\lambda^2\) trend alone is not evidence for an axion; an achromatic residual alone is not enough either, because Kerr parallel transport is also achromatic.

### 9.6 Relation to the codimension-two defect and the proposed \(\sqrt2\) scale

The local defect in §§3–4 has \(a(\theta)=a_0+n\theta/(2\pi)\). If a photon path samples an axion endpoint difference \(\Delta a\), the axion contribution in the above convention is

\[
\Delta\chi_a=\frac{g_{a\gamma}}{2}\Delta a.
\]

For a path whose endpoints differ by an angular increment \(\Delta\theta\) in that local profile,

\[
\Delta a=\frac{n}{2\pi}\Delta\theta,
\qquad
\Delta\chi_a=\frac{g_{a\gamma}n}{4\pi}\Delta\theta.
\]

This is a conditional local prediction, valid only if the photon actually traverses the region described by the defect profile and if the EFT/geometric-optics approximations apply. It predicts a polarization rotation proportional to angular axion winding; it does not predict a dilaton increment \(\Delta\sigma=\ln\sqrt2\). The standard unit monodromy still leaves \(\sigma\) invariant.

The \(\sqrt2\) proposal can enter only after a separate derivation supplies a dilaton/duality-twisted profile and demonstrates its compatibility with the field equations, charge lattice, and boundary conditions. No \(\sqrt2\) polarimetric signature is claimed at this stage.

### 9.7 Status

- **STANDARD:** Kerr frame dragging produces gravitational rotation of photon polarization by parallel transport.
- **STANDARD:** magnetized plasma currents support black-hole magnetospheres; in appropriate regimes the force-free approximation is useful.
- **DERIVED from the stated EFT in geometric optics:** the axion term contributes an endpoint polarization rotation proportional to \(g_{a\gamma}\Delta a/2\), subject to the explicitly stated normalization.
- **MODEL-DEPENDENT:** the actual current distribution, magnetic flux, emission region, plasma transfer coefficients, and scalar profiles around a particular black hole.
- **OPEN:** a self-consistent solution of the coupled Kerr–plasma–axion–dilaton equations with specified boundary data; its back-reacted metric; a fit to a real polarimetric data set; and any derivation of the proposed \(\sqrt2\) law from this system.

### References for the Kerr/polarization extension

7. H. Ishihara, M. Takahashi and A. Tomimatsu, “Gravitational Faraday rotation induced by a Kerr black hole,” *Phys. Rev. D* 38, 472 (1988), https://doi.org/10.1103/PhysRevD.38.472. Establishes polarization rotation from propagation in a Kerr spacetime.
8. “Geometric optics in the presence of axionlike particles in curved spacetime,” *Phys. Rev. D* 103, L081306 (2021), https://doi.org/10.1103/PhysRevD.103.L081306. Derives the axion-induced polarization rotation in geometric optics.
9. “Probing Axions with Event Horizon Telescope Polarimetric Measurements,” *Phys. Rev. Lett.* 124, 061102 (2020), https://doi.org/10.1103/PhysRevLett.124.061102. Discusses axion-induced EVPA modulation and polarimetric constraints for black-hole imaging.
10. “Polarized image of equatorial emission in the Kerr geometry,” *Phys. Rev. D* 104, 044060 (2021), https://doi.org/10.1103/PhysRevD.104.044060. Models polarized emission and Kerr parallel transport.
11. A. Dexter, “A public code for general relativistic, polarised radiative transfer around spinning black holes,” *MNRAS* (2016), https://doi.org/10.1093/mnras/stw1526. Provides a computational framework for polarized radiative transfer in black-hole spacetimes.
12. R. D. Blandford and R. L. Znajek, “Electromagnetic extraction of energy from Kerr black holes,” *MNRAS* 179 (1977) 433–456, https://doi.org/10.1093/mnras/179.3.433. Foundational black-hole magnetosphere energy-extraction mechanism.


## 10. Numerical Kerr–axion Stokes benchmark

A first numerical benchmark is implemented in
`research/quantum-foundations/kerr_axion_stokes_benchmark.py`. It integrates
null geodesics and two orthonormal polarization screen vectors in a Kerr
background, from an observer at infinity (finite numerical radius) to an
equatorial emitting annulus. The screen vectors obey parallel transport,
\[
\frac{dx^\mu}{d\lambda}=k^\mu,\quad
\frac{dk^\mu}{d\lambda}=-\Gamma^\mu_{\nu\rho}k^\nu k^\rho,\quad
\frac{df_A^\mu}{d\lambda}=-\Gamma^\mu_{\nu\rho}k^\nu f_A^\rho.
\]
The initial photon constants are constructed from the observer-screen impact
coordinates and the separated Kerr radial/polar potentials. Christoffel
symbols are evaluated by centered finite differences of the Boyer–Lindquist
metric; this is a transparent prototype, not an optimized production ray tracer.

At the emission crossing, the benchmark assumes a toroidal magnetic field in
the local ZAMO frame and takes the optically thin synchrotron EVPA perpendicular
to its projection on the photon screen. It then constructs three maps:
(i) Kerr-transported emission only; (ii) the same plus endpoint axion rotation
for \(a=q\varphi/(2\pi)\); and (iii) the same plus a prescribed external
Faraday screen \(\mathrm{RM}(b)=\mathrm{RM}_0e^{-(b/8M)^2}\).
The Stokes convention is
\[
Q=I\cos(2\chi),\qquad U=I\sin(2\chi),\qquad V=0.
\]
The intensity is a smooth annular envelope, not a physical accretion-flow
emissivity model.

### Reproducible pilot

Run:
```bash
python research/quantum-foundations/kerr_axion_stokes_benchmark.py --nalpha 9 --nbeta 8 --output kerr_axion_stokes.csv
```

For the pilot grid (spin \(a_K=0.7M\), inclination \(60^\circ\), observer
radius \(80M\), emission annulus \(6M\le r\le20M\), 9 by 8 screen samples),
59 rays intersect the emitting annulus. With the illustrative parameters
\(q=1\), \(g_{a\gamma}=0.1\), \(\mathrm{RM}_0=0.015\), and
\(\lambda^2=1\) in code units, the sampled angle ranges are:

- transported EVPA: \([-1.25087,1.14909]\) rad;
- axion increment: \([-1.18365\times10^{-2},1.15479\times10^{-2}]\) rad;
- external Faraday increment: \([5.88281\times10^{-4},1.19905\times10^{-2}]\) rad.

The axion and Faraday contributions are therefore of comparable size for
these deliberately illustrative parameters. This pilot does not separate
them observationally; it demonstrates why multi-frequency information and
independent constraints on the plasma are essential.

For a representative pixel \((\alpha,\beta)=(-4M,5M)\), the transported
EVPA is \(-0.19533016\) rad for Schwarzschild (spin zero) and
\(-0.20074511\) rad for \(a_K=0.7M\), with the same emission prescription.
This difference is a spin-dependent change in the complete source-to-observer
mapping, not a universal Kerr rotation angle.

### Numerical consistency checks

Across the 59 accepted rays, the maximum absolute null residual
\(|k_\mu k^\mu|\) is \(1.38\times10^{-8}\); the maximum
\(|k\cdot f_A|\) is \(1.73\times10^{-8}\); and the maximum deviation of
the transported screen basis from unit orthonormality is
\(2.72\times10^{-8}\). For the representative pixel above, tightening the
ODE relative tolerance from \(2\times10^{-7}\) to \(10^{-8}\) changes the
transported EVPA by less than \(9\times10^{-10}\) rad. These checks validate
the numerical integration of this prototype at the stated tolerances; they
do not validate the astrophysical emission or plasma model.

### Scope and epistemic status

- **NUMERICALLY_VERIFIED (prototype):** Kerr null-geodesic integration,
  parallel transport of two screen vectors, preservation of nullness and
  polarization constraints at the reported numerical tolerances, and
  construction of the three Stokes maps.
- **MODEL-DEPENDENT:** toroidal magnetic field, thin equatorial emission
  surface, annular emissivity, axion winding profile, chosen coupling, and
  external RM screen.
- **NOT INCLUDED:** plasma four-current closure, force-free or GRMHD solution,
  synchrotron emission/absorption coefficients, internal Faraday rotation and
  conversion, disk thickness, time dependence, and metric backreaction.
- **OPEN:** replace the prescribed plasma screen with a current-carrying
  force-free/GRMHD magnetosphere and integrate the full polarized transfer
  equation; then fit multi-frequency Stokes data. No \(\sqrt2\) prediction
  is obtained by this benchmark.



## 11. Maxwell-derived current: controlled far-zone Kerr monopole benchmark

The next step must not label a prescribed toroidal magnetic field as a self-consistent magnetosphere. A useful intermediate check is the far-zone Michel monopole: Maxwell's equations determine its charge and current from the field itself. We tie its field-line angular velocity to the leading-order, impedance-matched Kerr value
\[
r_+=M(1+\sqrt{1-a_*^2}),\qquad
\Omega_H=\frac{a_*}{2r_+},\qquad
\Omega_F=\frac{\Omega_H}{2},
\]
where \(a_*=a_K/M\). The choice \(\Omega_F\simeq\Omega_H/2\) is the standard leading-order split-monopole benchmark; it is not imposed as an exact result at arbitrary spin.

In the asymptotically flat orthonormal spherical frame, on one hemisphere, take
\[
B_{\hat r}=\frac{B_0}{r^2},\qquad
E_{\hat\theta}=-\frac{\Omega_F B_0\sin\theta}{r},\qquad
B_{\hat\phi}=-\frac{\Omega_F B_0\sin\theta}{r},
\]
with other components zero. In Gaussian units, for a stationary field,
\[
4\pi\rho=\nabla\cdot\mathbf E,\qquad
4\pi\mathbf J=\nabla\times\mathbf B.
\]
Direct differentiation gives
\[
\rho=J_{\hat r}
=-\frac{\Omega_F B_0\cos\theta}{2\pi r^2},
\qquad J_{\hat\theta}=J_{\hat\phi}=0.
\]
Thus the charge and radial current are Maxwell-derived, not freely specified. Moreover,
\[
\mathbf E\cdot\mathbf B=0,\qquad
B^2-E^2=\frac{B_0^2}{r^4}>0,
\]
and the force-free Lorentz force vanishes:
\[
\rho\mathbf E+\mathbf J\times\mathbf B=0.
\]
This is an exact algebraic check for this asymptotic monopole field in flat spherical geometry.

### Reproducible calculation

New script: research/quantum-foundations/kerr_bz_far_zone_current.py

Run: python research/quantum-foundations/kerr_bz_far_zone_current.py --spin 0.7 --nr 12 --ntheta 9 --output bz_far_zone_current.csv

The program samples the far zone, writes the fields and Maxwell-derived sources to CSV, and checks the force-free residual, \(E\cdot B\), and magnetic dominance. It is intentionally transparent and uses no fitted current profile.

### What this calculation establishes—and what it does not

- **DERIVED / NUMERICALLY_CHECKED:** for the stated asymptotic monopole ansatz, Maxwell's equations give the displayed \(\rho\) and \(\mathbf J\), and the force-free algebraic residual vanishes to floating-point precision.
- **MODEL-DEPENDENT:** the monopolar flux geometry and the leading-order \(\Omega_F=\Omega_H/2\) prescription.
- **NOT A KERR SOLUTION:** the fields above are the asymptotically flat Michel monopole, with Kerr spin entering only through \(\Omega_F\). They do not solve the curved-space Kerr Grad–Shafranov equation, do not enforce horizon regularity, and do not cross both Kerr light surfaces.
- **CURRENT SHEET:** a physical split monopole reverses polarity across the equator and requires an equatorial current sheet. The script works on one hemisphere and excludes the distributional sheet current. A true global solution must resolve or model that sheet.
- **OPEN:** solve the stationary axisymmetric Kerr force-free Grad–Shafranov problem for the flux function \(\Psi(r,\theta)\), field-line angular velocity \(\Omega_F(\Psi)\), and poloidal current \(I(\Psi)\), with regularity at the horizon and both light surfaces and specified outer boundary data. Only after this step should the current be inserted into polarized radiative transfer and the axion–dilaton equations.

The distinction is essential. The earlier Stokes benchmark remains a NUMERICALLY_VERIFIED ray-transport prototype with prescribed emission and Faraday screen. This section adds a Maxwell-consistent asymptotic current benchmark, not yet a self-consistent Kerr magnetosphere. No \(\sqrt2\) dilaton law or new polarimetric prediction follows from this approximation.

### References for the force-free benchmark

13. R. D. Blandford and R. L. Znajek, “Electromagnetic extraction of energy from Kerr black holes,” *MNRAS* 179 (1977) 433–456, https://doi.org/10.1093/mnras/179.3.433.
14. I. Contopoulos, D. Kazanas and D. B. Papadopoulos, “The force-free magnetosphere of a rotating black hole,” *ApJ* 765 (2013) 113, https://doi.org/10.1088/0004-637X/765/2/113. The stationary force-free solution determines the field-line angular velocity and poloidal current through global regularity conditions at the two light surfaces.
15. Z. Pan and C. Yu, “Analytic properties of force-free jets in the Kerr spacetime—I,” *ApJ* 812 (2015) 57, https://doi.org/10.1088/0004-637X/812/1/57. Perturbative split-monopole solutions and current constraints in Kerr.


## 12. Magnetic monopoles: topology, dyons, and the Kerr split-monopole distinction

The word “monopole” refers to several mathematically different objects. They must not be identified merely because their far-field magnetic flux is radial.

### 12.1 Dirac monopole: a nontrivial \(U(1)\) bundle

On a sphere surrounding a magnetic source, a monopole of magnetic charge \(g_m\) has
\[
F=g_m\sin\theta\,d\theta\wedge d\phi,\qquad
\frac{1}{4\pi}\int_{S^2}F=g_m.
\]
There is no globally regular single gauge potential \(A\) with \(F=dA\) on the whole sphere when the flux is nonzero. Use north and south patches:
\[
A_N=g_m(1-\cos\theta)d\phi,\qquad
A_S=-g_m(1+\cos\theta)d\phi,
\]
\[
A_N-A_S=2g_m\,d\phi.
\]
The transition function on the overlap must be single-valued for a charged wavefunction. With the convention \(D=d-iq_e A\), this gives
\[
2q_e g_m\in\mathbb Z
\]
(in units \(\hbar=c=1\)). Equivalently, the first Chern number of the bundle is an integer after fixing the charge normalization. The invariant datum is the flux class, not a physical string singularity.

### 12.2 't Hooft–Polyakov monopole: a smooth non-Abelian soliton

For an \(SU(2)\) gauge theory with an adjoint Higgs field whose vacuum expectation value breaks \(SU(2)\to U(1)\), finite-energy boundary conditions define a map
\[
S^2_\infty\longrightarrow SU(2)/U(1)\simeq S^2.
\]
Its homotopy class belongs to
\[
\pi_2(S^2)=\mathbb Z.
\]
The integer labels the topological magnetic charge. Unlike the Dirac description, the non-Abelian core is smooth; the Abelian monopole field emerges asymptotically. This construction is not the same as a radial field prescribed outside a Kerr horizon.

### 12.3 Dyonic Maxwell–axion–dilaton system

For the normalization used in this note, define the electromagnetic displacement two-form
\[
G=e^{-\sigma}*F+aF.
\]
In the presence of electric and magnetic currents, a consistent differential-form convention is
\[
dF=4\pi\,{}^\star j_m,\qquad dG=4\pi\,{}^\star j_e,
\]
where \(j_e,j_m\) are the electric and magnetic four-current one-forms and \({}^\star\) denotes the spacetime Hodge dual. The charges measured on a closed two-surface \(S\) are
\[
Q_m(S)=\frac{1}{4\pi}\int_S F,\qquad
Q_e(S)=\frac{1}{4\pi}\int_S G.
\]
In a source-free annulus these fluxes are surface-independent. The axion term shifts the electric displacement by \(aF\); consequently the electric flux depends on the axion zero mode in a magnetically charged sector. A quantitative Witten-effect statement requires a compact \(U(1)\), a fixed normalization of the topological term and a specified electric charge lattice. Those choices must be made before comparing integer charge labels.

For dyons, the charge lattice must also satisfy the Dirac–Schwinger–Zwanziger pairing condition. Its exact integer normalization depends on the chosen normalization of \(F\) and of the minimal electric charge; it is not inserted here as a numerical prediction.

### 12.4 Three different monopole-like configurations

| Object | What carries the flux? | Status |
|---|---|---|
| Dirac monopole | Nontrivial \(U(1)\) bundle / Chern class | Topological gauge configuration |
| 't Hooft–Polyakov monopole | Non-Abelian Higgs winding | Smooth finite-energy soliton |
| BZ split monopole | Opposite radial flux in two hemispheres, joined by an equatorial current sheet | Force-free magnetospheric approximation; zero net magnetic charge |

The split monopole has zero total flux through a sphere enclosing both hemispheres. It is not evidence for a fundamental magnetic charge. Its equatorial sheet is dynamically important and may reconnect; it cannot be discarded when discussing global current closure.

A fourth object is a magnetically charged Kerr–Newman (or dyonic) black hole: here magnetic charge is a global charge parameter of the black-hole solution, not the BZ split-monopole flux geometry. A rotating charged black hole and a force-free plasma magnetosphere are different sectors and can in principle coexist, but require distinct boundary data and stress-energy accounting.

### 12.5 Correct mathematical bridge for the present programme

The useful bridge is through flux classes and constitutive duality, not by identifying all monopoles:

1. **Topology:** compute the first Chern number \(c_1=(1/2\pi)\int F_{\rm normalized}\) on closed two-surfaces, with the normalization fixed by the minimal electric charge.
2. **Constitutive law:** use \(G=e^{-\sigma}*F+aF\) to distinguish magnetic flux from electric displacement flux.
3. **Dyonic sector:** specify the electric/magnetic charge lattice and its Dirac–Schwinger–Zwanziger pairing.
4. **Kerr sector:** choose separately between a magnetically charged Kerr–Newman background and a neutral Kerr background threaded by a BZ force-free magnetosphere.
5. **Polarization:** propagate Stokes data through the resulting field and plasma. The BZ current is a plasma current; it is not a magnetic monopole current.

For a discrete-complex implementation, the direct analogue of step 1 is an integral cohomology / flux-quantization problem, not merely the real-valued identity \(D_1D_0=0\). The existing Q6 real cochain complex can certify closedness and exactness over \(\mathbb R\), but it does not by itself establish an integral charge lattice or a nonzero first Chern class. That is a separate OPEN construction requiring integer cochains, transition data, and a specified normalization.

### 12.6 Research boundary

The monopole literature relevant to the Kerr calculation includes the perturbative split-monopole construction of Blandford–Znajek, the spacetime/differential-form treatment of force-free fields, and numerical GR force-free implementations. In particular, the GRFFE code comparison literature explicitly treats black-hole monopole tests and distinguishes the monopole branch from the split configuration and its equatorial sheet. These are the appropriate references for the magnetospheric part; the Dirac and 't Hooft–Polyakov constructions supply the separate topological gauge-theory part.

**Epistemic status:** the bundle flux and homotopy statements above are STANDARD mathematical physics. The charge-lattice and axion-shift discussion is CONDITIONAL on the stated compact-gauge and normalization choices. The identification of any Q6 integral cohomology class with a physical monopole sector is OPEN. No monopole detection, Kerr magnetic charge, or \(\sqrt2\) law is inferred.


### 12.7 Recent geometric realization: monopole connection from spherical superfluid vortices

A directly relevant recent preprint is M. Sorba and A. Richaud, “A magnetic monopole in a superfluid bubble,” arXiv:2607.15093 (16 July 2026), https://arxiv.org/abs/2607.15093. It derives an emergent Dirac-monopole description for massive quantum vortices constrained to a spherical superfluid shell. The monopole charge is tied to the superfluid density and the effective vortex dynamics; the work reports agreement with Gross–Pitaevskii simulations and interprets an equatorial vortex necklace in terms of frustration and gauge patching.

This is a valuable geometric/topological comparison for the present programme because it puts spherical geometry, a quantized monopole connection, and a discrete vortex arrangement in one controlled model. It is **not** a fundamental magnetic monopole detection, not a Kerr solution, and not a derivation of the Q6 charge lattice. The correct comparison is at the level of effective bundles, flux quantization, patch transition functions, and vortex dynamics. Any proposed map to Q6 must reproduce the integer flux and the continuum limit, not just visual resemblance.
