# Haramein–Rauscher (2005): independent first-pass audit

**Status:** preliminary audit; not a verdict on the complete proposal.  
**Source under audit:** N. Haramein and E. A. Rauscher, *The Origin of Spin: A Consideration of Torque and Coriolis Forces in Einstein's Field Equations and Grand Unification Theory* (2005), pp. 153–168.  
**Purpose:** establish a mathematically explicit and falsifiable bridge to the Cartan/DEC/FEEC/Q6 programme without treating geometric analogies as physical derivations.

## 1. What the paper proposes

The paper proposes to include torque and Coriolis effects in a modified stress-energy tensor and field equations, uses an unsymmetric affine connection, introduces a (U_4) metrical/topological structure described as four copies of (U(1)), and presents an extended Kerr–Newman discussion. It also relates the construction to (S^3), (SU(2)), the octahedral group (S_4), and the cuboctahedron.

The source itself distinguishes mechanical torque from a geometric deformation in its introductory discussion. The audit must preserve that distinction until a covariant constitutive map is established.

## 2. First blocking gate: the torque tensor

The paper starts with the classical relation
[
\boldsymbol{\tau}=\mathbf r\times\mathbf F=\frac{d\mathbf L}{dt}.
]
It then introduces a rank-two object denoted (\tau_{\mu\nu}) in equation (14), constructed from a rotation tensor (\Theta_{\mu\nu}), a generalized modulus (W), and geometric lengths (r,R). Equations (38)–(44) use a torque contribution in a generalized stress-energy tensor and introduce the Planck force (F_P=c^4/G) and Planck length.

This is not yet a derivation of a stress-energy source. Before accepting the construction, document:

1. The exact, unambiguous typeset form of equations (14), (38), (42), (43), and (44).
2. The dimensions of every factor in both SI and cgs, including (W), (\Theta_{\mu\nu}), (r), (R), (\lambda), (F_P), and (\tau_{\mu\nu}).
3. The tensor type and transformation law of (\tau_{\mu\nu}): symmetric or antisymmetric, covariant or mixed, spacetime or internal indices, and its observer dependence.
4. The conversion from a mechanical torque (dimension energy) to a local rank-two stress-energy density (dimension energy/volume). A scale such as (F_P) or (\ell_P) can supply dimensions only if the complete expression and its geometric meaning are specified.
5. The conservation identity required by diffeomorphism invariance. If the source is nonsymmetric, specify the corresponding spin current and angular-momentum balance law.

**Current status:** open/blocking. The paper states the units of the torque term as dyne·cm, while (T_{\mu\nu}) is a stress-energy density. The surrounding rescaling may be intended to bridge these units; the full equations must be reconstructed before claiming a dimensional contradiction or consistency.

## 3. Geometric torsion is not mechanical torsion

For a connection in a holonomic coordinate basis,
[
T^\rho{}_{\mu\nu}=2\Gamma^\rho{}_{[\mu\nu]}.
]
In coframe variables,
[
T^a=de^a+\omega^a{}_b\wedge e^b,\qquad
R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b.
]

Mechanical torsion/strain in an elastic or viscous medium is a constitutive response to applied torque. Spacetime torsion is the field strength of the translational part of a Cartan connection. They are not identical objects merely because both use the word “torsion”.

A proposed bridge must specify a covariant constitutive map from the material stress/torque variables to a spacetime current or connection source, with dimensions, symmetries, frame transformations, and conservation laws.

## 4. Variational benchmark: Einstein–Cartan

Use independent coframe and spin connection variables:
[
S[e,\omega,\psi,A]=S_{PC}[e,\omega]+S_{matter}[e,\omega,\psi,A]+S_{new}.
]
The Palatini–Cartan sector has schematic form
[
S_{PC}\propto\int \epsilon_{abcd}\,e^a\wedge e^b\wedge R^{cd}(\omega)
+\Lambda\,\epsilon_{abcd}e^a\wedge e^b\wedge e^c\wedge e^d.
]
Define the energy-momentum and spin currents by variations:
[
\delta S_{matter}=\int \delta e^a\wedge\Sigma_a
+\frac12\delta\omega^{ab}\wedge\tau_{ab}+\cdots.
]
The connection equation is sourced by the spin current (\tau_{ab}\), not by an arbitrary external torque tensor. In minimal ECSK, torsion is algebraically constrained by the spin current; it is not a propagating independent field. Propagating torsion requires explicit additional dynamical terms in (S_{new}), with their degrees of freedom and stability analysed.

Required derivation:
- vary (e^a), (\omega^{ab}), and the electromagnetic potential independently;
- derive the connection equation and identify the spin current;
- derive local Lorentz and diffeomorphism Noether identities;
- check the generalized Bianchi identities and stress/spin balance laws;
- recover GR + Maxwell when spin/torsion/torque couplings are switched off.

Do not equate the classical torque (dL/dt) to the ECSK spin current without deriving the relation.

## 5. (U_4), the four-torus, (S^3), and (SU(2))

The paper describes (U_4) as four copies of (U(1)), and as a dual torus made from two copies of (U(1)\times U(1)). If this means the product group (U(1)^4\cong T^4=(S^1)^4), then:
- it is a compact four-dimensional manifold;
- \(\pi_1(T^4)=\mathbb Z^4\);
- \(\pi_3(T^4)=0\).

By contrast, (SU(2)\cong S^3) is three-dimensional and simply connected, with \(\pi_3(S^3)=\mathbb Z\). Therefore (T^4) and (S^3) are not homeomorphic or diffeomorphic. This does not rule out a map, fibration, quotient, submanifold, or group action relating selected structures; it means that the exact map and its domain/codomain must be specified. A group isomorphism, a homotopy equivalence, an embedding, and a projection are different claims.

Also distinguish:
- (U(4)): the non-abelian group of unitary (4\times4) matrices;
- (U(1)^4): its maximal torus;
- (T^4): the corresponding torus manifold;
- a four-dimensional Lorentzian spacetime: a manifold with a metric of signature, e.g. ((-+++)).

The Lorentzian signature does not follow from the product (U(1)^4). Supply a metric, a tetrad/coframe, and a construction of the time direction.

## 6. Cubic symmetry bookkeeping

Do not conflate:
- (S_4), the symmetric group on four objects, of order 24;
- (O\cong S_4), the proper rotational symmetry group of the cube/octahedron, of order 24;
- (O_h\cong O\times C_2), the full octahedral symmetry group including inversion/reflections, of order 48.

Any claimed map from these groups to Q6 automorphisms must be explicitly defined and checked on vertices/edges/faces. A group-order coincidence is not a representation or an action.

## 7. Extended Kerr–Newman: residual test

The paper reuses Kerr–Newman-like quantities and introduces a modified stress-energy/torsion prescription and a nonzero cosmological term. The metric must be checked against the *modified* field equations, not only recognized as Kerr–Newman-shaped.

Implement an independent residual calculation:
[
\mathcal E_{\mu\nu}
=\mathcal G_{\mu\nu}[g,\Gamma]
+\Lambda g_{\mu\nu}
-\kappa T^{eff}_{\mu\nu},
]
with the correct affine/torsional curvature convention and any independent connection equation included. Verify:
- all metric and connection equations;
- Maxwell equations and electromagnetic Bianchi identity;
- covariant stress/spin balance;
- torque coupling \(\to0\) limit;
- charge \(q\to0\), spin parameter \(a\to0\), and joint Schwarzschild limit;
- regularity and horizon conditions, with coordinate singularities distinguished from curvature singularities.

Do not call a metric a solution until the residuals vanish analytically or to controlled numerical precision over a documented domain.

## 8. Bridge to Q6 / Cartan / DEC–FEEC

The intended research chain is:
[
\text{material torque}
\to \text{covariant source/current}
\to \text{spin current or new connection coupling}
\to T^a
\to \text{discrete holonomy/curvature on Q6 cells}
\to \text{DEC/FEEC continuum limit}
\to \text{Maxwell/MHD observables}.
]

Every arrow requires:
- a typed map (domain, codomain, units, symmetry);
- covariance/equivariance under the relevant gauge or lattice symmetry;
- a conservation/Noether identity;
- a convergence or consistency result;
- a falsifier or negative control.

The Q6/Whitney/FEEC infrastructure can test the discrete differential-geometric part after the continuum field variables and action are defined. It cannot by itself validate a physical identification between a mechanical torque and spacetime torsion.

## 9. Epistemic status and next tasks

| Claim | Current status | What would change the status |
|---|---|---|
| Classical torque (\tau=\mathbf r\times\mathbf F=d\mathbf L/dt) | Standard identity | No change needed |
| Mechanical torsional strain from applied torque | Standard continuum mechanics, model-dependent constitutive law | Specify material and constitutive assumptions |
| Haramein–Rauscher rank-two torque source | Proposed, not independently reconstructed | Unambiguous tensor definition, units, covariance, action |
| Identification with ECSK spin current | Not established | Independent connection variation and matter spin current |
| (U(1)^4\) as Lorentzian spacetime | Not established | Explicit manifold, metric, coframe, signature and transformation law |
| (T^4\leftrightarrow S^3\cong SU(2)) | Not a homeomorphism/diffeomorphism | Specify a weaker explicit map/fibration/quotient and prove the relevant property |
| Extended Kerr–Newman solution | Requires independent field-equation residual audit | Verify all coupled equations and limits |
| Q6/DEC/FEEC realization of torsion | Research programme | Define discrete Cartan variables, maps, action, convergence and tests |

## 10. Primary references

1. Haramein, N. & Rauscher, E. A. (2005), *The Origin of Spin: A Consideration of Torque and Coriolis Forces in Einstein's Field Equations and Grand Unification Theory*, pp. 153–168.
2. Tecchiolli, M. (2019), “On the Mathematics of Coframe Formalism and Einstein–Cartan Theory—A Brief Review”, *Universe* 5(10), 206. DOI: [10.3390/universe5100206](https://doi.org/10.3390/universe5100206).
3. Haramein, N. (2013), “Quantum Gravity and the Holographic Mass”, *Physical Science International Journal* 3(4), 270–292. [Publisher page](https://journalpsij.com/index.php/PSIJ/article/view/158).
4. Haramein, N. (2010), “The Schwarzschild Proton”, *AIP Conference Proceedings* 1303, 95–100. DOI: [10.1063/1.3527190](https://doi.org/10.1063/1.3527190).

**No claim in this report is labelled proved unless a derivation or reproducible test is supplied. No merge is authorized by this report.**


## 11. Source-equation reconstruction from the original PDF (pp. 156–161)

The following is a transcription of the displayed equations, checked against the page images of the source PDF. OCR alone is not used as the authority for the algebra.

### 11.1 Equation (14): proposed torque tensor

The dedicated source-image audit gives the page-156 expression as

\[
\tau_{\mu\nu}=\frac{\pi W r^4\Theta_{\mu\nu}}{2R}.
\tag{14}
\]

The preceding mechanical expression (12) is

\[
\tau=\frac{\pi M r^4\Theta}{2d},
\]

with \(M\) the shear modulus, \(d\) the rod length and \(\Theta\) the twist angle. The paper assigns torque units (force × length) to this mechanical expression. In (14), the text describes \(W\) as a generalized modulus, \(r\) as the twist radius, and \(R\) as a scalar curvature path in \(U_4\).

**Dimensional gate for (14).** If \([W]=\mathrm{force}/L^2\), \([r]=[R]=L\), and \(\Theta_{\mu\nu}\) is dimensionless, then

\[
[W r^4/R]=(F L^{-2})L^4L^{-1}=FL,
\]

which is torque, not force. This is compatible with the mechanical dimensions of (12). It does **not** establish that \(\tau_{\mu\nu}\) is a stress-energy density: a torque has dimensions of energy, whereas a local stress-energy density has dimensions of energy per volume. The tensorial definition, index symmetries, and transformation law of \(\Theta_{\mu\nu}\), and the precise dimensions/geometric meaning of \(W\) and \(R\), remain proof obligations.

**Correction to the earlier draft text:** the previous expression \(\Theta_{\mu\nu}Wr^4/(4\pi R^2)\) and its resulting force-dimension calculation are inconsistent with the dedicated page-image transcription. Use the expression above as the current transcription, subject to independent second-source verification.
 
### 11.2 Equations (38)–(44): Planck rescaling and field equation

The page image of p. 160 gives (38) as

\[
\mathbf T^{\mu\nu}
=\frac{8\pi c^4}{G}T^{\mu\nu}
+\frac{8\pi G}{c^4}\,\ell\,\tau^{\mu\nu},
\tag{38}
\]

and defines

\[
F=\frac{c^4}{G},\qquad
\ell=\left(\frac{G\hbar}{c^3}\right)^{1/2}
=\left(\frac{c\hbar}{F}\right)^{1/2}.
\tag{39--41}
\]

It then rewrites the torque contribution as

\[
\frac{8\pi}{F}\left(\frac{c\hbar}{F}\right)^{1/2}
\tau^{\mu\nu}
=\frac{8\pi(c\hbar)^{1/2}}{F^{3/2}}\tau^{\mu\nu},
\tag{42}
\]

and

\[
\mathbf T^{\mu\nu}
=8\pi F\left[
T^{\mu\nu}
+\frac{(c\hbar)^{1/2}}{F^{5/2}}\tau^{\mu\nu}
\right].
\tag{43}
\]

Equation (44), on p. 161, is printed as

\[
R_{\mu\nu}-\frac12 R\eta_{\mu\nu}
-\Lambda\eta_{\mu\nu}
=\frac{8\pi c^4}{G}T_{\mu\nu}
+\frac{8\pi G}{c^4}\ell\,\tau_{\mu\nu}.
\tag{44}
\]

The transcription preserves the source's placement of constants; it is not silently replaced by the conventional Einstein equation.

**Dimensional audit.** In ordinary cgs dimensions,
\([F]=\mathrm{dyn}\), \([\ell]=L\), and if (14) really has torque units then \([\tau]=\mathrm{dyn}\,L\). Consequently the second term in (44) has dimensions
\[
[G/c^4]\,[\ell]\,[\tau]
=(L/(\mathrm{g}))\,L\,(\mathrm{g}L^2/\mathrm{s}^2)
=L^4/\mathrm{s}^2,
\]
when interpreted literally in cgs; it has dimensions \(L^2\). This matches the paper's own statement that the field-equation side is measured in \(\mathrm{cm}^2\), but it does **not** match the conventional dimension \(L^{-2}\) of a Ricci/Einstein tensor. The paper's statement about the dimensions of the left side is therefore itself reversed relative to standard curvature conventions. More fundamentally, the first source term as printed, \((c^4/G)T_{\mu\nu}=F T_{\mu\nu}\), has no curvature dimensions if \(T_{\mu\nu}\) is the usual physical stress-energy density. The conventional coupling in Einstein's equation is \(G/c^4\), not its reciprocal.

This is now a **strong dimensional/convention inconsistency in the printed equations**, not yet a final claim about authorial intent. It can only be repaired if the symbols \(T_{\mu\nu}\), \(\tau_{\mu\nu}\), coordinates, or the field equation have nonstandard normalized dimensions that are explicitly defined and used consistently throughout. The paper calls \(T_{\mu\nu}\) the usual stress-energy tensor and does not state such a complete alternative convention alongside (38)–(44). A correction/erratum or a fully specified unit convention would be needed to remove the ambiguity.

A further internal check is required: (38), (43), and (44) must be algebraically equivalent under the stated definitions. In particular, (38) and (44) display the same source-side factors, while (43) factors out \(8\pi F\); this factorization is algebraically consistent only if the bracketed torque coefficient is exactly \(\ell/F^2\), which equals \((c\hbar)^{1/2}/F^{5/2}\) only after substituting \(\ell=(c\hbar/F)^{1/2}\). This identity is correct, but it does not resolve the physical-unit mismatch.

### 11.3 Equation (21): the proposed field equation is not yet a complete variational system

The paper writes a vacuum variational statement (20), then an equation (21) involving the Einstein tensor in \(U_4\), a covariant divergence of a torque tensor, and a derivative of that tensor. It subsequently defines source tensors by metric and potential variations in (23a,b), introduces a torque coupling \(K\), and writes a generalized source in (24)–(29).

The key gap is not merely notation: the paper does not present a single unambiguous action with independent coframe and Lorentz connection variables, nor a complete set of Euler–Lagrange equations for both. In particular, the equation defining torsion as the antisymmetric part of an affine connection is kinematic; it does not by itself determine the connection dynamically or derive torsion from a matter spin current.

### 11.4 Coriolis term: distinguish frame kinematics from a new source

Equation (36) explicitly contains the ordinary rotating-frame Coriolis contribution \(2\boldsymbol\omega\times\mathbf v\), together with acceleration and an additional velocity/acceleration term. The paper itself describes Coriolis effects as secondary effects of the rotational frame/torque construction. The occurrence of this term in a non-inertial frame is standard kinematics; it is not, without a covariant action and independent observable, evidence for an additional gravitational field source. A valid extension must show which part is a frame-dependent inertial term and which part remains in curvature, torsion, or gauge-invariant observables.

## 12. Independent variational benchmark: a minimal Cartan model

Fix conventions: Lorentzian signature \((-+++ )\), oriented coframe \(e^a\), metric-compatible Lorentz connection \(\omega^{ab}=-\omega^{ba}\), curvature and torsion

\[
T^a=de^a+\omega^a{}_b\wedge e^b,\qquad
R^{ab}=d\omega^{ab}+\omega^a{}_c\wedge\omega^{cb}.
\]

A baseline action (up to the stated convention for \(\kappa\) and boundary terms) is

\[
S[e,\omega,A,\psi]
=\frac{1}{4\kappa}\int\epsilon_{abcd}
\left(e^a\wedge e^b\wedge R^{cd}
-\frac{\Lambda}{6}e^a\wedge e^b\wedge e^c\wedge e^d\right)
+S_{m}[e,\omega,A,\psi]
-\frac{1}{2}\int F\wedge *F.
\]

Define the matter currents by the variation, rather than postulating their tensor form:

\[
\delta S_m
=\int \delta e^a\wedge\Sigma_a
+\frac12\delta\omega^{ab}\wedge\mathfrak{s}_{ab}
+\delta A\wedge J
+\text{matter equations}.
\]

Here \(\Sigma_a\) is the energy-momentum 3-form and \(\mathfrak{s}_{ab}\) the spin-current 3-form. The independent variations give:

- \(\delta e^a\): the coframe/gravitational equation sourced by \(\Sigma_a\);
- \(\delta\omega^{ab}\): the Cartan connection equation, with the algebraic torsion-spin relation in minimal ECSK;
- \(\delta A\): Maxwell's equation \(d*F=J\), with \(dF=0\);
- \(\delta\psi\): the matter field equations.

The local Lorentz and diffeomorphism Noether identities couple the antisymmetric energy-momentum balance to the covariant divergence of \(\mathfrak{s}_{ab}\). Thus the physical torque balance is not a substitute for the spin current: it must arise from the appropriate angular-momentum/Noether identity or from a separately defined field and coupling.

**Haramein-compatible extension (candidate, not validated).** Keep the above as the GR/ECSK control model. Add a new torque sector only after defining a covariant field/current with a specified representation and dimensions. For a propagating torsion sector, one possible class is a quadratic invariant in torsion/curvature, e.g. terms built from \(T^a\wedge *T_a\) or \(R^{ab}\wedge *R_{ab}\), with independent coefficients. These terms change the connection equation and introduce additional degrees of freedom; stability, constraints, and the GR/ECSK limit must be checked. They must not be added merely to force agreement with (14) or (44).

The first bridge to the discrete programme is then well-typed: discretize \(e^a\) as edge/cochain data and \(\omega^{ab}\) as a discrete connection; compute face holonomies and torsion/curvature defects; verify gauge covariance and discrete Bianchi identities; only after that compare with Whitney/FEEC mass and Hodge operators. A classical three-vector torque cannot be inserted directly as a Q6 2-cochain without a representation map, a unit conversion, and a conservation law.

## 13. Updated epistemic verdict

| Item | Status after source-page reconstruction |
|---|---|
| Equation (14) transcription | Reconstructed from source page image |
| Dimensions of (14) | Conditional mismatch if \(W\) is an ordinary shear modulus and \(R,r\) are lengths; source does not define a different dimension clearly |
| Equations (38)–(44) transcription | Reconstructed from source page images |
| Standard-unit consistency of (38)/(44) | Strong apparent inconsistency if \(T_{\mu\nu}\) is the usual physical stress-energy; nonstandard normalization is not specified sufficiently |
| Torque tensor transformation law | Open; \(\Theta_{\mu\nu}\) and index structure need a covariant definition |
| Coriolis term (36) | Standard rotating-frame term identified; independent gravitational source not established |
| Cartan/ECSK action above | Standard benchmark formulation; not a derivation of Haramein's model |
| Haramein-to-Q6 discrete map | Candidate programme; no physical derivation or convergence theorem yet |

**Decision:** keep PR #860 in draft. Do not merge until the source conventions are either reconstructed consistently or the dimensional gap is acknowledged explicitly in the paper's proposed equations. No claim is made that the Haramein proposal as a whole has been disproved; the current result is that its central torque-to-field-equation bridge is not dimensionally closed under the ordinary meanings of the symbols printed in the source.
