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
