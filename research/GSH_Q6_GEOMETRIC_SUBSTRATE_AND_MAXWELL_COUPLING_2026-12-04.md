# GSH-01/02 — Geometry-derived Q6 scalar substrate and finite Maxwell coupling

**Status:** finite mathematical construction with regression tests; constitutive coupling is a proposed ansatz. No continuum, Lorentzian, quantum, or experimental claim.

## 1. Purpose and relationship to existing work

This work package adds a scalar nodal field to the existing cubical-Q6 cochain complex. It deliberately reuses:

- `src.rgs_q6_equivariant_cochains.build_q6_cochain_complex`;
- `src.q6_maxwell_kernel.build_q6_maxwell_kernel` and its finite plaquette action;
- the finite background-field Ward acceptance protocol in `research/MAXWELL_BACKGROUND_FIELD_WARD_PROTOCOL_2026-12-04.md`;
- the singular-stratum and transmission audit in `research/Q6_SINGULAR_STRATA_TRANSMISSION_2026-12-04.md`.

It does not replace the existing Maxwell kernel, nor does it claim to solve the self-adjoint domain or continuum issues identified in the transmission audit.

## 2. GSH-01: scalar mass and stiffness from the Q6 geometry

The vertices are the binary points (vin{0,1}^6), with the standard Euclidean embedding. Every Q6 edge changes one coordinate, hence has length one.

With the existing oriented edge-vertex incidence (D_0inmathbb Z^{192	imes64}), choose the unit-edge Dirichlet form:

[
M_0=I_{64},qquad
W_1=operatorname{diag}(ell_e^{-1})=I_{192},
qquad
K_0=D_0^T W_1D_0=D_0^TD_0.
]

Thus the finite scalar energy is:

[
U_0(Phi)=	frac12Phi^TK_0Phi
=	frac12sum_{e=(u,v)}(Phi_v-Phi_u)^2.
]

The matrix is symmetric positive semidefinite. Since Q6 is connected, its kernel consists exactly of constant nodal fields and has dimension one. This follows from the graph Dirichlet form, not from a fitted spectrum.

**Metric limitation:** (M_0=I) is the unit counting/lumped vertex measure. It is a declared normalisation for the finite graph, not a derived six-dimensional continuum volume form or physical vacuum density. Alternative dual-cell masses and non-unit edge lengths require a separately specified geometric embedding and must be audited independently.

## 3. Face sampling of the scalar field

For every oriented square face (f), let its four vertices be (v_1,ldots,v_4). Define the face averaging map (P_2inmathbb R^{240	imes64}):

[
(P_2Phi)_f=rac14sum_{vin f}Phi_v.
]

Every row of (P_2) sums to one. This is a declared local interpolation rule, not a claim that the arithmetic mean is uniquely selected by physics.

## 4. GSH-02: gauge-invariant constitutive coupling

Let (Ain C^1(Q_6;mathbb R)) be the existing edge/link cochain and (D_1inmathbb Z^{240	imes192}) the face-edge incidence. Its plaquette flux is:

[
F=D_1A.
]

Choose the positive constitutive face coefficient:

[
Z_f(Phi)=exp!left(g(P_2Phi)_fight)>0.
]

The exponential is a convenient positive ansatz. The coupling (g) is a free model parameter; neither its value nor the exponential form is derived from the spiral geometry or from experiment.

The coupled potential energy is:

[
oxed{
U(Phi,A)=
	frac12Phi^TK_0Phi+
	frac12(D_1A)^T
operatorname{diag}(Z(Phi))(D_1A).
}
]

The corresponding finite Maxwell operator at fixed (Phi) is:

[
K_A(Phi)=D_1^Toperatorname{diag}(Z(Phi))D_1.
]

For every real (Phi), this operator is symmetric positive semidefinite.

## 5. Exact finite gauge invariance

The existing incidence convention satisfies the exact integer chain identity:

[
D_1D_0=0.
]

Under the linearised lattice gauge transformation:

[
Amapsto A'=A+D_0lambda,
]

we have:

[
F'=D_1A'
=D_1A+D_1D_0lambda
=F.
]

Consequently:

[
U(Phi,A')=U(Phi,A),
qquad
K_A(Phi)D_0=0.
]

These identities hold for every fixed scalar configuration and every real (g). Gauge invariance is inherited from the existing cochain identity; it is not evidence for a new physical substrate.

The present implementation tests the linearised real-cochain gauge orbit. A compact (U(1)) link-angle implementation with large-gauge identifications is a distinct extension and is not claimed here.

## 6. Reciprocal substrate response

The derivative of the coupled energy with respect to the nodal scalar field is:

[
oxed{

abla_Phi U
=K_0Phi+
rac{g}{2}P_2^T
left[Z(Phi)odot F^{odot2}ight].
}
]

This gives a finite reciprocal backreaction term. The scalar equation for a unit-mass conservative model would be:

[
ddotPhi+
abla_Phi U=0.
]

The stationary Maxwell equation in the absence of an external edge current is:

[
D_1^Toperatorname{diag}(Z(Phi))D_1A=0.
]

These are finite-dimensional variational equations. They do not yet define a propagating photon or a Lorentzian wave equation. In particular, a source-free static Maxwell quadratic form alone has no time-derivative term for (A); a dynamical electromagnetic action requires the electric/temporal sector and its gauge constraints.

## 7. Verification

The focused tests in `tests/test_q6_geometric_substrate.py` cover:

1. scalar mass shape and positive definiteness;
2. symmetry, positivity and the single constant zero mode of (K_0);
3. face-average normalisation;
4. strict positivity of (Z_f);
5. symmetry, positivity and gauge nullity of (K_A(Phi));
6. invariance of (F) and (U) under (Amapsto A+D_0lambda);
7. agreement of the analytic scalar force with a central finite-difference directional derivative;
8. decoupling at (g=0).

The deterministic audit is exposed as `audit_q6_geometric_substrate()`.

No test result is asserted by this note until the repository CI run is observed. Numerical PSD checks are diagnostics; the algebraic PSD statement follows from the factorisation (K_A=(operatorname{diag}(sqrt Z)D_1)^T(operatorname{diag}(sqrt Z)D_1)).

## 8. Explicit non-claims and next obligations

This finite package does **not** establish:

- a unique physical metric or Hodge star on Q6;
- a four-dimensional Lorentzian spacetime;
- a continuum Maxwell limit;
- Lorentz invariance or absence of preferred-frame effects;
- quantisation, photon statistics, or nodal photon regeneration;
- a physical value of (g), vacuum susceptibility, or electromagnetic coupling;
- an experimentally detected luminiferous aether.

The next mathematical obligations are:

1. derive and compare alternative scalar dual-cell mass and edge weights from a declared geometric realisation;
2. add a compatible electric/temporal sector and check the full discrete gauge constraint;
3. formulate a genuine background-dependent charged auxiliary operator (K[a]), if an induced determinant term is sought, and calculate its Ward Hessian rather than identifying it with the classical (Z(Phi)F^2) ansatz;
4. define a nested refinement family with compatible cochain maps and mass scaling;
5. prove or numerically audit the relevant continuum limit and dispersion relation;
6. only then investigate a four-dimensional Lorentzian and quantum interpretation.

**Epistemic classification:** GSH-01 is an exact finite graph Dirichlet construction under the stated unit-edge/counting convention. GSH-02 is an exactly gauge-invariant finite constitutive coupling under the stated ansatz. The physical substrate interpretation remains a hypothesis.
