# Haramein–Cartan bridge: variational benchmark and Q6 discretization

**Status:** proposed reference construction; not a reconstruction of Haramein–Rauscher equations.  
**Purpose:** give the audit a dimensionally typed, independently variable continuum model against which the 2005 proposal can be compared. No claim is made that Haramein's equations already follow from this action.

## 1. Conventions and fields

Work first in four-dimensional Lorentzian spacetime, signature ((-+++)), with an oriented coframe (e^a), an independent metric-compatible Lorentz connection (omega^{ab}=-omega^{ba}), a (U(1)) potential (A), and matter fields (psi).

[
T^a := de^a+omega^a{}_b\wedge e^b,qquad
R^{ab}:=domega^{ab}+omega^a{}_c\wedgeomega^{cb},qquad
F:=dA.
]

The affine connection decomposes as
[
Gamma^ho{}_{mu
u}={^ho{}_{mu
u}}(g)+K^ho{}_{mu
u},
]
where (K) is contorsion when metric compatibility is imposed. If non-metricity is allowed, this decomposition is incomplete and the independent non-metricity field must also be included. The present benchmark does **not** silently include non-metricity.

## 2. Minimal Palatini–Cartan + Maxwell + matter action

Take
[
S_0[e,omega,A,psi]=
rac{1}{4kappa}int epsilon_{abcd},
e^a\wedge e^b\wedge R^{cd}
-rac{Lambda}{24kappa}intepsilon_{abcd},
e^a\wedge e^b\wedge e^c\wedge e^d
-rac12int F\wedge *F
+S_m[e,omega,A,psi].
]

Here (kappa=8pi G/c^4) in SI conventions. The overall signs depend on the chosen curvature and metric signature conventions; these must be fixed once and used consistently in the code and paper.

Define the matter currents by the variational identity
[
delta S_m =
int delta e^a\wedgeSigma_a
+rac12intdeltaomega^{ab}\wedge s_{ab}
+intdelta A\wedge j
+	ext{matter equations and boundary terms}.
]
Thus (Sigma_a) is the energy-momentum 3-form, (s_{ab}=-s_{ba}) is the Lorentz spin-current 3-form, and (j) is the electromagnetic current 3-form. These definitions are operational: they are functional derivatives of the same matter action, not identifications by analogy.

The independent Euler–Lagrange equations are
[
rac{delta S_0}{delta e^a}=0,qquad
rac{delta S_0}{deltaomega^{ab}}=0,qquad
rac{delta S_0}{delta A}=0,qquad
rac{delta S_0}{deltapsi}=0.
]
The connection equation is the Cartan equation. In minimal Einstein–Cartan–Sciama–Kibble theory it is algebraic in torsion and sourced by (s_{ab}); torsion is not an independently propagating wave field in this minimal model. The exact coefficient/sign is to be derived from the fixed action convention rather than copied between incompatible conventions.

**Key audit criterion:** a Haramein torque object τ_{μν} can be identified with, or used to construct, (s_{ab}) only after giving a map with matching form degree, index type, units, local-Lorentz transformation law, and angular-momentum balance identity.

## 3. Torque is not spin current

A mechanical torque is ordinarily a spatial axial vector,
[
\boldsymbol{\tau}=\mathbf r\times\mathbf F=\frac{d\mathbf L}{dt},
]
with dimensions of energy. A local spin current (s_{ab}), by contrast, is a spacetime 3-form with internal Lorentz indices. A stress-energy tensor is a rank-two spacetime tensor (or, in the coframe formulation, an energy-momentum 3-form). These objects cannot be added or equated without a specified conversion.

A possible *definition to test*, not an established identity, is to obtain a local angular-momentum current from the matter action and split it into orbital and intrinsic parts. In a field theory with canonical currents, the orbital part is built from position contracted with energy-momentum, while the intrinsic part is the spin current. The local Lorentz Noether identity relates the antisymmetric energy-momentum to the covariant divergence of spin. A net external torque on a finite body is a boundary/volume balance of these currents; it is not automatically the intrinsic spin density.

Therefore the audit table for every candidate map must contain:
- domain and codomain, including whether the source is a vector, bivector, tensor, or differential form;
- SI and cgs dimensions;
- index symmetries and observer/frame dependence;
- local Lorentz and diffeomorphism transformation rules;
- the Noether identity or balance law it satisfies;
- a zero-source and weak-field limit.

If the original τ_{μν} is intended as a stress-energy contribution, the decisive test is that the complete rescaled expression has the dimensions of energy density (equivalently pressure) in an orthonormal frame, not merely the dimensions of torque. If it is instead a spin source, its conversion to a 3-form current must be explicit.

## 4. Coriolis term: inertial frame effect or new field?

The familiar rotating-frame term (2\boldsymbol\Omega\times\mathbf v) is an inertial contribution associated with a chosen rotating observer congruence. It is not, by itself, an independent covariant source in Einstein's equation.

To promote rotation to a physical field, introduce a timelike unit vector field (u^a) (or an equivalent material/observer field) and write a local-Lorentz- and diffeomorphism-invariant matter or effective action depending on (u^a), its covariant derivative, and explicitly defined couplings. Its vorticity is then a derived tensor of the congruence. The field equation for (u^a), its stress-energy, and its conservation law must be included. A preferred-frame coupling must also pass existing bounds and recover ordinary GR/Maxwell when switched off.

The audit must distinguish:
1. a coordinate/observer effect from a rotating tetrad;
2. vorticity of a physical matter congruence;
3. a genuinely new propagating degree of freedom.

These are not interchangeable.

## 5. What would make torsion propagate?

If the intended Haramein model requires propagating torsion rather than the algebraic ECSK response, add a declared dynamical sector, for example
[
S_{\rm new}=\int\left[
\frac{c_T}{2\kappa}\,T^a\wedge *T_a
+\frac{c_R}{2\kappa}\,R^{ab}\wedge *R_{ab}
+\mathcal L_{\rm int}(e,\omega,A,\psi)
\right].
]
This is a schematic family, not a uniquely preferred theory. The coefficients carry dimensions fixed by the adopted units and normalization. One must decompose torsion into its irreducible Lorentz components, identify constraints and propagating modes, linearize around the chosen vacuum, and test kinetic signs, masses, hyperbolicity, and stability. Curvature-squared terms can introduce additional modes; they cannot be added without a degree-of-freedom and ghost analysis.

A viable action must also satisfy the local Lorentz and diffeomorphism Noether identities. The generalized Bianchi identities are consistency conditions, not optional numerical diagnostics.

## 6. A typed discrete Cartan model on a cubical complex

For a cubical complex (K), a first discretization candidate is:

- coframe: an oriented edge 1-cochain (E^a\in C^1(K;\mathbb R^{1,3}));
- Lorentz transport: group element (U_{ij}\in\mathrm{Spin}(1,3)) on each oriented edge, with (U_{ji}=U_{ij}^{-1});
- curvature: plaquette holonomy (U_f=\prod_{(ij)\in\partial f}U_{ij}), with a logarithm only in a specified local branch;
- torsion: a covariant coboundary (D_U E\in C^2(K;\mathbb R^{1,3})), using parallel transport to a common face frame;
- Maxwell potential: (A\in C^1(K;\mathbb R)), field strength (F=dA\in C^2(K;\mathbb R));
- electric current: a compatible dual cochain, with the discrete continuity equation imposed by the coboundary identity.

This is a **candidate definition**. The precise parallel-transport convention, face ordering, orientation signs, logarithm branch, and primal/dual pairing must be fixed in implementation. A discrete action should be built from these cochains and a declared discrete Hodge star; its variations must reproduce discrete coframe, connection, and Maxwell equations.

For the 6-cube, the full cubical cell counts are
[
(N_0,N_1,N_2,N_3,N_4,N_5,N_6)=(64,192,240,160,60,12,1).
]
The 240 square faces are the natural first support for plaquette curvature/holonomy, but **they do not alone define a four-dimensional spacetime**. A 4D physical complex must be selected by an explicit subcomplex, quotient, projection with a proved chain map, or other construction. The full 6D cube, a 4D slice, and a 4D cut-and-project image must remain separate data domains.

The Lorentz group is non-compact. For numerical work, replacing Σpin(1,3) with compact Σpin(4) or a finite subgroup changes the model; such a replacement is acceptable only as a clearly labelled Euclidean or regulated test, not as a silent Lorentzian implementation.

## 7. Required consistency tests

### Algebraic and geometric tests
1. (d^2=0) on the chosen cubical cochain complex.
2. (D_U^2 E) agrees with the curvature action on (E), with the adopted sign and orientation conventions.
3. Discrete Bianchi identity for plaquette holonomies, to the order and under the assumptions of the chosen discretization.
4. Gauge covariance under vertex-based local frame transformations.
5. Exact recovery of the zero-connection and zero-torsion limits.

### Variational tests
1. Differentiate the discrete action independently with respect to (E), (U), and (A).
2. Compare the connection variation with the discrete spin-current source.
3. Verify discrete Noether identities and charge continuity.
4. Check the Hessian/linearized spectrum for unwanted modes and sign errors.

### Continuum and physical tests
1. Manufactured smooth fields with known (T^a), (R^{ab}), and (F).
2. Mesh refinement with rates and norms reported; a few passing resolutions do not prove convergence.
3. GR + Maxwell/ECSK limit as new couplings are taken to zero.
4. Kerr–Newman residuals only after the actual continuum field equations and source conventions are fixed.
5. Independent negative controls: a pure rotating-coordinate test must not generate a spurious physical torsion source.

## 8. Haramein-specific comparison matrix

| Haramein–Rauscher claim | Reference object in this construction | Status / missing proof |
|---|---|---|
| Classical torque | Angular-momentum flux/balance for a specified body or matter field | Standard mechanics; identify system and boundary |
| Rank-two τ_{μν} in generalized (T_{μν}) | Σ_a or a separately derived source | Open until equations (14), (38)–(44), units and variation are reconstructed |
| Torsion from asymmetric connection | (T^a=de^a+\omega^a{}_b\wedge e^b) | Definition standard; dynamics/source not thereby established |
| Torque as intrinsic spin | (s_{ab}=2\,\delta S_m/\delta\omega^{ab}) (with convention fixed) | Not established; requires matter model and Noether identity |
| Coriolis contribution | Observer congruence (u^a), vorticity, or a new field | Must separate frame effect from physical degree of freedom |
| Modified Kerr–Newman | Solution of all coframe, connection and Maxwell equations | Open until residuals are computed from the exact action |
| (U(1)^4), (S^3\simeq SU(2)), cubic symmetry | Explicit group actions/maps on the selected complex | Topological distinctions already constrain possible identifications |
| Schwarzschild Proton / holographic mass | A separately specified matter/gravity solution and mass observable | Hypothesis requiring dimensional, thermodynamic and observational tests |

## 9. Connection to SUSY, supertraces and Sakharov induction

These ingredients belong downstream of a well-defined field content and action.

- A supertrace (mathrm{Str},M^2=\sum_i(-1)^{F_i}(2J_i+1)m_i^2) is meaningful only after the bosonic/fermionic spectrum, multiplicities, statistics, and regulator are fixed. It is not a free coefficient that can be chosen to obtain a desired cosmological or gravitational scale.
- A supersymmetric extension requires explicit supermultiplets, transformation rules, an invariant action, and a controlled breaking sector. A graph with two sheets or a quaternionic representation is not by itself supersymmetry.
- In Sakharov-style induced gravity, the effective gravitational action is obtained by integrating out specified quantum fields. The induced coefficients depend on the field spectrum, regulator/cutoff, and renormalization conditions. The computation must separately track the cosmological term, Einstein–Hilbert term, curvature-squared terms, and possible torsion invariants.

Consequently, the Q6/PSU–Anti-Twin proposal can motivate candidate representations or a doubled field content, but it does not establish SUSY or induced gravity until the spectrum and functional determinant are constructed.

## 10. Decision gates before claiming a Haramein–Q6 derivation

1. Reproduce the original PDF equations exactly, with page/equation references and an image check of ambiguous symbols.
2. Close the units and tensor-type audit of equations (14), (38), (42)–(44).
3. Derive or reject a map from the paper's torque term to a variational spin current.
4. Fix the complete continuum action and all independent field equations.
5. Verify the proposed Kerr–Newman-type solution against every equation.
6. Define the 4D complex and the chain maps into/out of the Q6 cubical complex.
7. Implement discrete Cartan/Maxwell action and gauge/Noether tests.
8. Only then add PSU–Anti-Twin, supertrace/SUSY, and Sakharov sectors as explicit extensions with their own falsifiers.

**No equation from the 2005 paper is altered here. This document supplies a comparison model and a list of proof obligations; it is not a validation of Haramein–Rauscher.**
