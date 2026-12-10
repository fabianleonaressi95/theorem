# PSU–Anti-Twin: affine Weitzenböck holonomy and throat gluing

**Date:** 10 December 2026  
**Classification:** exact affine-group identities; conditional geometric bridge.  
**Status:** the local exterior torsion construction is inherited from the existing Kerr-like teleparallel audit. This note formalizes the missing affine/gluing layer. It does not claim a global throat tetrad, a matter-derived interface law, or six physical Q6 transitions.

## 1. Starting point and separation of structures

The two exterior patches already carry coframes and flat inertial Lorentz connections
\[
(e_s^a,\omega_s{}^a{}_b),\qquad R_s{}^a{}_b(\omega_s)=0,
\qquad T_s^a=de_s^a+\omega_s{}^a{}_b\wedge e_s^b,
\quad s\in\{+,-\}.
\]
The existing Kerr-like construction gives explicit patchwise torsion and contorsion, finite one-sided throat coefficients, and (after identifying outward frames) an even geometric torsion sector and an odd rotational sector:
\[
T_-^{\rm even}=T_+^{\rm even},\qquad
T_-^{\rm rot}=-T_+^{\rm rot}.
\]
It does **not** supply one nondegenerate global reference tetrad through the throat. The gluing map is therefore additional geometric data, not something to infer from the local torsion formula.

Three objects must remain distinct:

1. Lorentz curvature/holonomy of \(\omega\);
2. translational affine holonomy, represented discretely by coframe closure defect;
3. the independent internal gauge/interface current that would act on Q6 labels.

In particular, nonzero torsion is not itself a six-state transition law.

## 2. Affine edge transport

For an oriented edge \(i\to j\), use the convention that
\[
g_{ij}=(\Lambda_{ij},\xi_{ij}),\qquad
X_i=\Lambda_{ij}X_j+\xi_{ij},
\]
where \(\Lambda_{ij}\) is a Lorentz frame transport and \(\xi_{ij}\) is the coframe translation in the source frame. The affine group law is
\[
(\Lambda,\xi)(M,\zeta)
=(\Lambda M,\xi+\Lambda\zeta),
\]
and
\[
(\Lambda,\xi)^{-1}
=(\Lambda^{-1},-\Lambda^{-1}\xi).
\]
Thus reversing an edge requires both inverse Lorentz transport and the transported negative coframe vector. This is the same convention used by the existing discrete triangle-torsion diagnostic.

For an oriented face with boundary edges \(e_1,e_2,e_3\), the affine holonomy is
\[
G_f=g_{e_1}g_{e_2}g_{e_3}
=(H_f,\tau_f),
\]
where
\[
H_f=\Lambda_{e_1}\Lambda_{e_2}\Lambda_{e_3},\qquad
\tau_f=\xi_{e_1}+\Lambda_{e_1}\xi_{e_2}
+\Lambda_{e_1}\Lambda_{e_2}\xi_{e_3}.
\]
The two diagnostics are independent:
- \(H_f=I\) is discrete Lorentz flatness;
- \(\tau_f=0\) is affine closure.

Hence \(H_f=I\) with \(\tau_f\ne0\) is a flat Lorentz connection with nonzero translational closure defect: the discrete teleparallel torsion situation. It must not be reported as Lorentz curvature.

Under an affine frame change \(h_i\) at the base vertex, the loop holonomy is conjugated, \(G_f\mapsto h_iG_fh_i^{-1}\). For \(H_f=I\), this sends \(\tau_f\mapsto L_i\tau_f\); the components depend on the base frame, while vanishing/nonvanishing and the Minkowski norm are invariant under Lorentz frame changes.

## 3. Throat gluing: transition functions versus physical involutions

For an ordinary atlas gluing between two distinct exterior patches, the transition function
\[
g_{-+}=(\Lambda_{-+},b_{-+})
\]
maps the plus-frame description to the minus-frame description. The reverse transition is its inverse,
\[
g_{+-}=g_{-+}^{-1}.
\]
This inverse-pair condition is the ordinary consistency requirement; it does **not** require the one-way transition function itself to square to the identity. This distinction matters because a coordinate/frame transition is not automatically a physical PSU/Anti-Twin symmetry.

A stronger condition is appropriate only if the model proposes a single affine self-map of an already identified common throat carrier as an actual order-two operation. For
\[
G_\Sigma=(\Lambda_\Sigma,b_\Sigma),
\]
the affine group law gives
\[
G_\Sigma^2=
(\Lambda_\Sigma^2,
b_\Sigma+\Lambda_\Sigma b_\Sigma)
=(\Lambda_\Sigma^2,(I+\Lambda_\Sigma)b_\Sigma).
\]
Such a physical affine involution must satisfy
\[
\boxed{\Lambda_\Sigma^2=I,\qquad
(I+\Lambda_\Sigma)b_\Sigma=0.}
\]
This is an exact algebraic criterion, not a field equation and not a requirement on an ordinary one-way atlas transition.

A useful immediate obstruction follows for this stronger hypothesis: if the Lorentz part is the identity, an order-two affine self-map forces \(b_\Sigma=0\). A nonzero pure translation cannot be an involution. A nonzero translation is compatible with order two only when it lies in the \(-1\)-eigenspace of an involutive Lorentz part. The code tests this candidate self-map criterion; it does not impose it on the unknown atlas transition.

If the gluing reverses spacetime or spatial orientation, its lift to spinors must be specified in the appropriate Pin bundle; an \(SO^+(1,3)\) spin lift cannot silently encode an orientation-reversing transition. The existing local exterior reference tetrads do not yet determine this Pin/Spin seam datum.

## 4. What a Q6 action would additionally require

The geometric seam exchange \(J_{\rm sheet}\) acts on the doubled sheet factor. It is not automatically an operator on the 64 labels of one Q6 sheet. To obtain six Q6 generators from the affine geometry one still needs:

1. a PSU state space \(\mathcal S_{\rm PSU}\) with exactly 64 physically defined aggregate states;
2. a bijection \(\Phi:\mathcal S_{\rm PSU}\to V(Q6)\) derived independently of the six-bit coordinates;
3. six affine/gauge/canonical transformations \(g_i\) induced by the PSU action and interface conditions;
4. proof that each induced map \(s_i=\Phi g_i\Phi^{-1}\) is an involution;
5. all 15 commutators \(s_is_js_i^{-1}s_j^{-1}=1\);
6. a free-transitivity certificate on the 64 physical states;
7. a separate derivation of the cellular filling rule and of the distinguished \(1+7+7+49\) sector pairing.

The affine group tests in this note address only the composition and seam-involution algebra. They do not manufacture the missing state map or the six transformations. The 49 mixed modes remain part of the target carrier; no projection discarding them is permitted.

## 5. Executable audit and status

Run the following commands:

    python -m pytest -q tests/test_psu_affine_weitzenbock_bridge.py
    python scripts/audit_psu_affine_weitzenbock_bridge.py

The finite tests certify:
- affine composition and inverse;
- zero Lorentz curvature with nonzero translational closure defect;
- the exact affine self-map square criterion (not imposed on ordinary patch transition functions);
- impossibility of a nonzero pure-translation involution;
- compatibility of a nonzero seam translation with an involutive Lorentz part precisely when the translation lies in its \(-1\)-eigenspace.

| Claim | Status |
|---|---|
| Local exterior \(R(\omega)=0\), explicit \(T\) and \(K\) | **EXACT_CERTIFICATE**, inherited patchwise construction |
| Affine group composition and inverse | **PROVED**, algebraic identity |
| Flat Lorentz face can have nonzero translational closure defect | **PROVED**, affine composition |
| Order-two affine self-map criterion | **PROVED**, algebraic identity; not an atlas-gluing requirement |
| A globally smooth PSU/Anti-Twin tetrad and seam Pin/Spin lift | **OPEN** |
| Interface action/current derived from a variational principle | **OPEN** |
| Six physical involutions on the 64 Q6 aggregates | **OPEN** |
| Physical kernel-64 plaquette filling | **OPEN** |

**Conclusion.** The next geometric object is not another radial Levi-Civita transporter. It is the affine gluing holonomy of the two teleparallel exterior patches, with its Lorentz and translational parts audited separately. Only after the seam data and interface variational principle are fixed can one ask whether a physical action on Q6 is induced.


## 6. Variational coframe junction (added 10 December 2026)

The missing distributional first-variation layer is formalized in
\`research/PSU_TETRAD_VARIATIONAL_JUNCTION_2026-12-10.md\`. For the covariant
TEGR action with canonical momentum
\[
\Pi_a{}^{\mu\nu}
=\frac{\partial(e\mathbb T/2\kappa)}
{\partial(\partial_\mu e^a{}_\nu)},
\]
a common normal from the minus to the plus region and jump
\([X]=X_+-X_-\) give
\[
[n_\mu\Pi_a{}^{\mu i}]
=\frac{\delta S_\Sigma}{\delta e^a{}_i}
=\sqrt{|h|}\,\tau_a{}^i.
\]
This is the universal tetrad-flux junction condition for the displayed action
and common induced tetrad variation. It does not determine the surface
functional derivative until an interface action is supplied.

An internal gauge-current law
\([n_\mu F^{\mu i}]=j_\Sigma^i\) is a separate, conditional equation requiring
a Maxwell bulk term and an explicit gauge-coupled interface action. Neither
this current nor the Lorentz spin current is identified with the coframe
canonical momentum. The PSU surface stress, matter spin current, and charge
transfer remain OPEN; the six Q6 transformations are not derived by this
variational identity.
