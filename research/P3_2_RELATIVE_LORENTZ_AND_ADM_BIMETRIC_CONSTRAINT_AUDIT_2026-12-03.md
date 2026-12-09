# P3.2 — Relative Lorentz equation and ADM constraint audit

**Date:** 3 December 2026  
**Parent:** [P3 two-sheet Einstein–Cartan action](P3_TWO_SHEET_EINSTEIN_CARTAN_PSU_ANTITWIN_2026-12-03.md)  
**Companion:** [P3.1 canonical 3+1 structure](P3_1_CANONICAL_3PLUS1_TORSIONLESS_BIMETRIC_BRANCH_2026-12-03.md)  
**Status:** branch-level derivation and explicit verification targets. This note does not claim a completed Dirac–Bergmann proof for the independent-connection theory.

## 1. Scope and logical separation

There are two distinct reductions:

1. **Relative Lorentz/frame reduction:** the antisymmetric vierbein equations (equivalently, variation of a relative Lorentz Stückelberg variable) constrain the relative orientation of the two coframes. On the regular bimetric branch this gives the symmetric-vierbein condition.
2. **Scalar ghost constraint:** the ADM Hamiltonian analysis must retain a lapse as a Lagrange multiplier, produce a primary scalar constraint and its secondary partner, and show that the pair removes the Boulware–Deser scalar.

The first does not prove the second. Neither proves ghost freedom for a theory with additional propagating connection/torsion operators.

## 2. Relative Lorentz equation

Write the coframes in matrix notation as (E_+{}^a{}_mu) and (E_-{}^a{}_mu), with internal metric (eta). The interaction is invariant under a common local Lorentz transformation, but not under independent Lorentz transformations of the two frames. Introduce a relative Lorentz matrix (L(x)in SO(1,3)), or equivalently vary the relative orientation while holding the common Lorentz frame fixed.

For an infinitesimal relative transformation,
[
delta E_-{}^a{}_mu=lambda^a{}_b E_-{}^b{}_mu,
qquad lambda_{ab}=-lambda_{ba},
]
the interaction variation is
[
delta_lambda S_{m pot}
=int d^4x;{cal J}^{ab}_{m rel}lambda_{ab},
]
where ({cal J}^{ab}_{m rel}) is the antisymmetric frame current obtained by differentiating the wedge potential. Thus
[
{cal J}^{[ab]}_{m rel}=0.
]
This is the relative-Lorentz equation; it is algebraic because the Einstein–Hilbert/Einstein–Cartan kinetic terms do not supply independent kinetic terms for the relative Lorentz orientation.

On the regular two-vierbein branch of the standard Hassan–Rosen wedge potential, the equation is equivalent to the symmetric-vierbein condition
[
E_+^{T}eta E_-=E_-^{T}eta E_+,
	ag{P3.2.1}
]
or, in spacetime indices,
[
e_{+mu}{}^{a}eta_{ab}e_{-
u}{}^{b}
=
e_{+
u}{}^{a}eta_{ab}e_{-mu}{}^{b}.
]
Equivalently, the mixed map (X^mu{}_
u=g_+^{muho}e_{+ho}{}^aeta_{ab}e_-{}^b{}_
u) is self-adjoint with respect to (g_+). Where the required square-root branch exists, this is the condition that permits the vierbein potential to be represented by the metric square-root potential.

**Branch qualifications.** This equivalence is asserted for the standard two-vierbein bimetric interaction, on a non-degenerate branch where the relevant coframes and relative map are invertible and the Lorentz equation has the regular solution. Degenerate configurations, exceptional parameter loci, or additional interactions can change the rank or solution set of the Lorentz equations. The condition must therefore be checked from the actual β-parameter choice and background, not imposed as an identity on every field configuration.

A useful invariant diagnostic is the antisymmetric residual
[
{cal A}_{mu
u}
:=e_{+mu}{}^aeta_{ab}e_{-
u}{}^b
-e_{+
u}{}^aeta_{ab}e_{-mu}{}^b.
]
A symbolic implementation should verify that the six independent components of ({cal A}_{mu
u}) vanish when the relative-Lorentz equations are solved, and should report singular Jacobians rather than silently selecting a branch.

## 3. 3+1 decomposition: what is fixed and what is not

For each metric branch define
[
ds_s^2=-N_s^2dt^2+
h^{(s)}_{ij}(dx^i+N_s^i dt)(dx^j+N_s^jdt),
qquad s=+,-.
	ag{P3.2.2}
]
Here (N_s), (N_s^i), and (h^{(s)}_{ij}) are the lapse, shift, and spatial metric. In a vierbein treatment, each coframe also carries Lorentz boost/rotation variables. A common Lorentz gauge can remove the diagonal Lorentz redundancy; the relative Lorentz variables are then fixed by their own algebraic equations, not by an extra independent gauge choice.

A simultaneous spacelike foliation is an assumption with content: the two metric cones must admit a common timelike direction and common spacelike hypersurfaces on the branch under study. If no such foliation exists, the usual common-time ADM argument cannot simply be applied.

## 4. Relative shift and lapse linearity

Define the relative shift before any nonlinear redefinition by
[
v^i:=N_-^i-N_+^i.
]
For a generic interaction potential, the Hamiltonian is nonlinear in both lapses and in the relative shift; varying these variables then solves for them and does not generate the scalar constraint needed to remove the Boulware–Deser mode.

For the standard Hassan–Rosen potential, a specific nonlinear redefinition of the relative shift (equivalently, a parametrization by an auxiliary spatial vector together with a matrix built from the spatial metrics) reorganizes the square-root potential so that the Hamiltonian is linear in the lapses. The precise map depends on the choice of reference metric and ADM conventions. This note deliberately does **not** insert a convention-sensitive formula without deriving it from the present normalization and index placement.

The required derivation for this repository model is therefore:

1. insert (P3.2.2) into the metric-branch action obtained only after the torsionless reduction;
2. choose (g_+) as reference metric and define an auxiliary relative-shift variable (n^i);
3. solve the algebraic relation (v^i=v^i(N_+,N_-,h_+,h_-,n)) and verify its Jacobian is nonsingular on the chosen branch;
4. substitute into the Hamiltonian and verify explicitly that it is affine in (N_+) and (N_-) (or in one lapse after the relative-lapse equation);
5. vary with respect to the auxiliary relative shift and verify that the resulting equation is independent of the lapse multiplier.

The decisive check is not merely “the lapse appears linearly” in a chosen parametrization. The lapse must multiply a nontrivial constraint on the spatial canonical variables.

## 5. Primary and secondary scalar constraints

After the shift redefinition, denote the scalar constraint generated by the surviving lapse multiplier by
[
{cal C}(x)approx0.
]
Its preservation in time must yield
[
dot{cal C}(x)={{cal C}(x),H}approx0
quadLongrightarrowquad
{cal C}_{(2)}(x)approx0,
]
where ({cal C}_{(2)}) is independent of the lapse and is functionally independent of ({cal C}). The pair must be second class in the scalar sector (with the remaining diagonal diffeomorphism constraints first class). Preservation of the secondary constraint then fixes the appropriate lapse combination rather than generating an additional unconstrained scalar mode.

A valid calculation must display:
- the Poisson-bracket kernel ({{cal C}(x),{cal C}_{(2)}(y)}) and its non-degeneracy on the background/branch;
- the brackets with the diagonal Hamiltonian and momentum constraints;
- the lapse dependence, or independence, of ({cal C}_{(2)});
- the rank of the full constraint matrix after Lorentz and connection constraints are included.

Only after this calculation can the standard metric-branch count be assigned: seven local configuration-space degrees of freedom, namely two for a massless and five for a massive spin-2 field. This count is a benchmark, not a result already obtained for the present first-order model.

## 6. What changes in the independent-connection formulation

The P3.1 vacuum reduction is conditional: if both coframes are invertible, the action contains only the Einstein–Cartan connection terms and the wedge potential has no connection dependence, then the two connection equations impose (T_+=T_-=0) separately. The connections are auxiliary and can be eliminated, subject to boundary terms and the selected branch. The metric bimetric constraint result can then be invoked **after** verifying the symmetric-vierbein condition and matching the reduced potential to the standard Hassan–Rosen form.

This inference fails or must be redone if the action is extended by, for example:
- curvature-squared or torsion-kinetic terms;
- nonminimal matter/connection couplings;
- matter spin currents that source algebraic torsion (the resulting contact interactions must be retained);
- cross-connection terms or a potential depending on relative connections;
- degenerate coframes or a branch without a common spacelike foliation.

In those cases the connection momenta and their constraints must be included in the same Dirac–Bergmann matrix. It is not enough to append “torsion” to the metric bimetric degree count.

## 7. Repository-level falsification checklist

| Test | Required output | Status |
|---|---|---|
| Relative Lorentz variation | Explicit six-component antisymmetric equation from the chosen β potential | FORMAL TARGET; coefficient-level derivation OPEN |
| Symmetric-vierbein branch | Verify (P3.2.1), invertibility and branch continuity | OPEN |
| Common ADM foliation | Common timelike vector/spacelike slices for the background and perturbations | OPEN |
| Shift redefinition | Explicit convention-fixed map and nonsingular Jacobian | OPEN |
| Lapse linearity | Hamiltonian affine in lapse multipliers after substitution | OPEN |
| Primary scalar constraint | Explicit ({cal C}) | OPEN |
| Secondary scalar constraint | Explicit ({cal C}_{(2)}), independent of lapse | OPEN |
| Constraint algebra | Poisson brackets and rank including Lorentz/connection sector | OPEN |
| DOF count | Seven in the reduced metric branch; extra modes separately counted otherwise | OPEN |

## 8. References and scope

- S. F. Hassan and R. A. Rosen, “Bimetric Gravity from Ghost-free Massive Gravity,” JHEP 02 (2012) 126, arXiv:1109.3515.
- S. F. Hassan and R. A. Rosen, “Confirmation of the Secondary Constraint and Absence of Ghost in Massive Gravity and Bimetric Gravity,” JHEP 04 (2012) 123, arXiv:1111.2070.
- S. F. Hassan and A. Lundkvist, “Analysis of constraints and their algebra in bimetric theory,” arXiv:1802.07267.
- M. Kocic, “Causal propagation of constraints in bimetric relativity in standard 3+1 form,” JHEP 10 (2019) 219.

These results concern the standard metric bimetric theory and its established vierbein formulation. They are cited as the conditional benchmark for the torsionless reduced branch, not as a proof for arbitrary independent-connection extensions.

## Conclusion

The relative Lorentz equation identifies the symmetric-vierbein branch; the ADM lapse/shift analysis and the primary-secondary scalar constraint pair remove the unwanted scalar in standard bimetric gravity. For the PSU–Anti-Twin proposal, both steps are now stated as separate, testable obligations. The explicit β-dependent Lorentz current, convention-fixed shift map, Poisson brackets, and full first-order constraint matrix remain to be calculated. No ghost-free, wormhole, or physical Anti-Twin claim is made here.
