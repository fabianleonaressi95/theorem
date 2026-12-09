# P3 — Two-sheet Einstein–Cartan action for PSU–Anti-Twin: variational and consistency audit

**Date:** 3 December 2026  
**Parent:** [Integrated PSU–Anti-Twin / FDT–LQG dossier](../research/PSU_ANTITWIN_FDT_LQG_SAKHAROV_PARASTATISTICS_2026-12-03.md)  
**Status:** explicit candidate action and formal first variations; Hamiltonian constraint closure, ghost freedom and physical interpretation remain OPEN. This document does not assert that PSU or Anti-Twin objects are black holes.

## 1. Scope and conventions

Work on an oriented four-dimensional manifold \(M\). The two sectors are labelled \(s=+,-\), with independent coframes and Lorentz connections
\[
(e_+^a,\omega_+^{ab}),\qquad (e_-^a,\omega_-^{ab}).
\]
Internal indices are raised and lowered with \(\eta_{ab}=\mathrm{diag}(-,+,+,+)\); \(\epsilon_{0123}=+1\). Each coframe is assumed invertible on the branch where a metric interpretation is used:
\[
g^{(s)}_{\mu\nu}=\eta_{ab}e^{(s)a}_{\mu}e^{(s)b}_{\nu}.
\]
Define
\[
R_s^{ab}=d\omega_s^{ab}+\omega_s^a{}_c\wedge\omega_s^{cb},\qquad
T_s^a=de_s^a+\omega_s^a{}_b\wedge e_s^b.
\]
No identification of the two connections is made. The construction is first-order (Palatini–Einstein–Cartan), not a Levi-Civita ansatz. A torsion-free branch may arise from the equations under additional assumptions; it is not imposed at the start.

## 2. Candidate action

Take
\[
S=S_{\rm EC,+}+S_{\rm EC,-}+S_{\rm pot}+S_{\rm matter},
\]
with
\[
S_{\rm EC,s}=\frac{M_s^2}{4}\int_M
\epsilon_{abcd}\,e_s^a\wedge e_s^b\wedge R_s^{cd}
-\frac{M_s^2\Lambda_s}{24}\int_M
\epsilon_{abcd}\,e_s^a\wedge e_s^b\wedge e_s^c\wedge e_s^d.
\]
Here \(M_s^2=(8\pi G_s)^{-1}\) is a positive kinetic scale when the corresponding sector is intended to have the usual sign; \(\Lambda_s\) is its bare cosmological parameter.

For a minimal vierbein interaction, define
\[
\mathcal V_n(e_+,e_-)=
\frac{1}{n!(4-n)!}\epsilon_{a_1a_2a_3a_4}
\underbrace{e_+^{a_1}\wedge\cdots\wedge e_+^{a_{4-n}}}_{4-n}
\wedge
\underbrace{e_-^{a_{5-n}}\wedge\cdots\wedge e_-^{a_4}}_{n},
\]
where the displayed index placement is schematic: all four internal indices are contracted with the same \(\epsilon\), and the \(n\) minus-coframes occupy the final \(n\) slots. Then
\[
S_{\rm pot}=-m^4\int_M\sum_{n=0}^{4}\beta_n\,\mathcal V_n.
\]
The \(\beta_n\) are dimensionless and \(m\) is an interaction scale. The \(n=0,4\) terms renormalize the two sector cosmological terms; the cross-couplings are \(n=1,2,3\). This is the familiar wedge/vierbein form of a candidate ghost-free bimetric potential in its appropriate metric branch. That familiar result does **not** by itself prove ghost freedom for the present independent-connection, torsionful extension.

Matter must be specified rather than silently coupled to both metrics. A conservative starting choice is \(S_{\rm matter}=S_m[e_+,\omega_+,\psi_+]\), with matter coupled to one sector only. A composite matter coupling or matter charged under both sectors is a separate model and requires its own constraint analysis.

## 3. Symmetries and what the interaction breaks

The two uncoupled Einstein–Cartan sectors separately possess diffeomorphism and local Lorentz gauge symmetries. The interaction potential identifies the internal Lorentz frames diagonally; generically it preserves only the **diagonal** local Lorentz symmetry and the diagonal diffeomorphism symmetry. Independent relative Lorentz rotations and independent relative diffeomorphisms are not gauge symmetries of the interacting theory.

The discrete sheet exchange
\[
\mathsf S_{\rm sh}:(e_+,\omega_+)\leftrightarrow(e_-,\omega_-)
\]
is a symmetry only if the parameters and matter sector are exchanged consistently (in particular \(M_+=M_-\), \(\Lambda_+=\Lambda_-\), and \(\beta_n=\beta_{4-n}\), up to the convention for ordering the wedge factors). The projectors
\[
P_\pm=\tfrac12(I\pm\mathsf S_{\rm sh})
\]
are exact algebraic projectors when \(\mathsf S_{\rm sh}^2=I\); they are not by themselves dynamical field equations or evidence for two physical universes.

## 4. First variations

Write \(\delta S=\int_M(\delta e_+^a\wedge\mathcal E_{+a}
+\delta\omega_+^{ab}\wedge\mathcal C_{+ab}
+\delta e_-^a\wedge\mathcal E_{-a}
+\delta\omega_-^{ab}\wedge\mathcal C_{-ab})+\delta S_m\), discarding boundary terms or fixing boundary data appropriately.

For each sector, the connection variation of the Einstein–Cartan kinetic term is proportional to
\[
\mathcal C_{s,ab}^{\rm EC}\ \propto\
D_s(e_s^a\wedge e_s^b)
=T_s^a\wedge e_s^b-e_s^a\wedge T_s^b.
\]
The potential contains no connection, so it contributes nothing directly to \(\delta\omega_s\). In the absence of spinorial matter, the connection equation is
\[
D_s(e_s^a\wedge e_s^b)=0.
\]
For an invertible coframe in four dimensions this implies \(T_s^a=0\) in the ordinary Einstein–Cartan vacuum branch. With matter spin current \(\tau_{s,ab}\), the equation becomes
\[
\frac{M_s^2}{2}\epsilon_{abcd}D_s(e_s^c\wedge e_s^d)
+\tau_{s,ab}=0
\]
up to the normalization chosen for \(\tau\). Thus torsion is algebraically sourced in the standard minimally coupled Einstein–Cartan case. More general nonminimal couplings or kinetic terms for torsion change this conclusion.

The coframe equations can be written without hiding convention-dependent combinatorial signs by defining
\[
\mathcal P_{s,a}:=\frac{\delta S_{\rm pot}}{\delta e_s^a},\qquad
\mathcal T_{s,a}:=\frac{\delta S_m}{\delta e_s^a}.
\]
Then, with the normalization of the action above, they take the form
\[
\frac{M_s^2}{2}\epsilon_{abcd}\,e_s^b\wedge R_s^{cd}
-\frac{M_s^2\Lambda_s}{6}\epsilon_{abcd}\,
e_s^b\wedge e_s^c\wedge e_s^d
+\mathcal P_{s,a}+\mathcal T_{s,a}=0.
\]
The two potential derivatives are linked: \(\mathcal P_{+,a}\) and \(\mathcal P_{-,a}\) are not independent cosmological sources but variations of the same interaction functional. Their explicit expansion is obtained by replacing, in turn, each plus- or minus-coframe in every \(\mathcal V_n\) by the variation. This is the correct starting point for the relative-sector equations.

## 5. Diagonal and relative variables

On a branch where the two coframes are sufficiently close and the relevant matrix is invertible, introduce
\[
e^a=\tfrac12(e_+^a+e_-^a),\qquad
f^a=\tfrac12(e_+^a-e_-^a),
\]
and similarly
\[
\omega^{ab}=\tfrac12(\omega_+^{ab}+\omega_-^{ab}),\qquad
\chi^{ab}=\tfrac12(\omega_+^{ab}-\omega_-^{ab}).
\]
The common variables describe the diagonal sector; \(f,\chi\) describe relative excitations. These definitions are linear changes of variables, not a proof that \(f\) is a physical Anti-Twin field or that \(\chi\) is an independent propagating gauge boson.

A useful exact symmetry test is the exchange-even/odd split:
\[
e\mapsto e,\quad f\mapsto-f,\qquad
\omega\mapsto\omega,\quad\chi\mapsto-\chi.
\]
If the action is exchange symmetric, terms odd in the relative fields must cancel. This provides a symbolic and numerical audit target for any implementation.

## 6. Linearized spectrum: required conditions, not claimed result

Choose a proportional background
\[
\bar e_-^a=c\,\bar e_+^a,\qquad
\bar\omega_-^{ab}=\bar\omega_+^{ab},
\]
with constant \(c\neq0\), and require that the background solve both coframe equations. Linearize the full first-order equations, including connection perturbations and any matter spin current.

In the torsion-free metric branch, the desired spectrum for a viable bimetric model is one massless spin-2 mode and one massive spin-2 mode with a Fierz–Pauli quadratic mass term. Necessary checks include:
1. the background (tadpole) equations vanish;
2. the quadratic relative-mode mass has the Fierz–Pauli trace tuning;
3. the kinetic signs of both modes are positive;
4. the massive mode satisfies the appropriate de Sitter/anti-de Sitter stability bounds for the chosen background;
5. no extra scalar or vector mode is activated by the independent connection sector.

Do **not** infer these conditions merely from using the \(\beta_n\) wedge potential. The known metric/vierbein bimetric constraint argument relies on assumptions about the lapse/shift structure and the symmetric-vierbein branch. An independent torsionful connection can modify the primary/secondary constraint structure. A complete Dirac–Bergmann analysis is mandatory before writing “ghost-free”.

## 7. Constraint and consistency programme

The next calculation must establish, rather than assume:

- **Relative Lorentz constraint:** variation with respect to the relative Lorentz frame (or the antisymmetric part of the vierbein relation) must yield the symmetric-vierbein condition on the intended branch, or else expose additional modes.
- **Lapse/shift constraints:** perform a 3+1 decomposition of both coframes and connections; identify primary constraints and verify the secondary constraint that removes the unwanted Boulware–Deser scalar in the metric branch.
- **Connection constraints:** classify the momenta conjugate to spatial connection components; determine whether torsion is algebraic, constrained, or propagating for the chosen matter/nonminimal terms.
- **Constraint algebra:** verify closure under Poisson brackets and count local degrees of freedom after all first- and second-class constraints.
- **Branch regularity:** ensure both coframes remain invertible and the relative vierbein map does not cross a singular branch.
- **Energy:** construct the quadratic Hamiltonian around the chosen background and check boundedness in the physical sector.

Expected metric-branch count, only if the standard bimetric constraint structure survives: \(2+5=7\) local configuration-space degrees of freedom (two polarizations of a massless spin-2 plus five of a massive spin-2). Any additional torsional degrees of freedom must be counted separately; seven is a target diagnostic, not a result of this document.

## 8. Decoupling and limiting cases

The model must pass these checks:

1. **No interaction:** \(m\to0\) (or all cross \(\beta_{1,2,3}\to0\)) must yield two independent Einstein–Cartan sectors, not one.
2. **Identical-sheet limit:** \(e_+=e_-\), \(\omega_+=\omega_-\), with exchange-symmetric parameters, must reduce to a diagonal sector with the correctly renormalized Planck and cosmological parameters. This reduction must be derived from the action, not asserted.
3. **Single-sector decoupling:** sending one kinetic scale to a controlled limit while holding the other finite must be checked for singularities and strong coupling.
4. **Linearized flat limit:** a Minkowski background is allowed only if the combined effective cosmological terms and interaction tadpoles satisfy the flat-background equations.
5. **GR/Schwarzschild limit:** a Schwarzschild solution is a candidate only after solving the equations with the second sector consistently decoupled or locked and verifying the matter and boundary conditions. A Kruskal extension is a property of that resulting metric solution, not of the two-sheet label.

## 9. What this does and does not say about a wormhole

Two coframes and a cross-potential do not imply a wormhole. To claim a traversable throat one must first find a Lorentzian solution with a well-defined physical metric to which matter couples, then establish:
- a regular minimal-area throat and the appropriate flare-out condition;
- absence of curvature/torsion singularities in the physical and relative sectors;
- causal traversability for the chosen matter coupling;
- the stress tensor and whether the relevant null energy condition is satisfied or violated;
- linear and nonlinear stability against perturbations;
- compatibility with observational bounds and a controlled GR limit.

If matter couples only to \(g_+\), the operational meaning of a path through the minus sector is not automatic. A bridge between sectors requires a specified matter or signal coupling and a causal prescription. An Einstein–Rosen bridge is not thereby made traversable.

## 10. Falsifiable milestones and status

| ID | Test | Pass criterion | Status |
|---|---|---|---|
| P3.a | Derive both connection equations | Correct independent equations including spin currents | Formal vacuum structure stated; full model-specific derivation OPEN |
| P3.b | Derive both coframe equations | Explicit \(\mathcal P_{\pm,a}\), correct signs and normalizations | Functional form stated; component expansion OPEN |
| P3.c | Symmetric-vierbein branch | Relative Lorentz equation enforces required condition | OPEN |
| P3.d | Hamiltonian constraint analysis | Primary/secondary constraints remove BD scalar | OPEN |
| P3.e | Degree-of-freedom count | Exactly 7 in metric branch, plus any explicitly justified torsion modes | OPEN |
| P3.f | Linear spectrum | Positive kinetic terms and healthy FP massive mode | OPEN |
| P3.g | Proportional background | Explicit solution of both background equations | OPEN |
| P3.h | Wormhole solution | Regular, traversable, stable solution with specified matter coupling | OPEN |
| P3.i | GR limit | Controlled recovery of a one-metric GR solution | OPEN |

### Current epistemic classification

- **DEFINITION / EXACT:** independent coframes, connections, curvature and torsion; linear common/relative variables; sheet-exchange projectors when the exchange operator squares to identity.
- **CANDIDATE ACTION:** the two Einstein–Cartan kinetic terms plus the wedge interaction potential above.
- **FORMAL CONSEQUENCE:** the potential does not directly enter the connection equations because it contains no \(\omega_\pm\); vacuum Einstein–Cartan connection equations impose torsion-free conditions on invertible coframes.
- **NOT ESTABLISHED:** ghost freedom of the independent-connection extension, seven-mode count, stable Anti-Twin excitation, induced gravity, wormhole traversability, black-hole interpretation, or empirical evidence for PSU.

## 11. Implementation plan

1. Implement the wedge potential and its two coframe derivatives in a symbolic exterior-algebra module; test exchange symmetry and the \(e_+=e_-\) limit.
2. Derive the proportional-background algebraic equations for \(c\), \(\Lambda_\pm\), and \(\beta_n\).
3. Expand to quadratic order around that background and diagonalize common/relative spin-2 modes.
4. Perform the full 3+1 Dirac–Bergmann analysis with independent connections before assigning a ghost-free label.
5. Only after these steps, investigate Lorentzian numerical solutions and throat conditions.

**Conclusion:** P3 now has an explicit, auditable first-order action and a clear variational/constraint roadmap. The decisive result—whether the torsionful two-sheet theory has the required constraint structure and a healthy spectrum—remains an open calculation.


## 12. Canonical follow-up and conditional torsionless reduction

The companion note [P3.1 — Canonical 3+1 structure and torsionless bimetric branch](P3_1_CANONICAL_3PLUS1_TORSIONLESS_BIMETRIC_BRANCH_2026-12-03.md) now records the first-order canonical split, the primary momentum relations, the role of temporal coframe/connection components as multipliers, and the conditional elimination of auxiliary connections.

**Important refinement:** the general torsionful independent-connection extension is still not proved ghost-free. However, in vacuum, with invertible coframes and no additional torsion/connection operators, the Einstein–Cartan connection equations impose \(T_+=T_-=0\) separately. On the symmetric-vierbein branch, the reduced action is the standard metric bimetric theory with its established ghost-free constraint structure. That result applies only after the reduction and branch conditions are verified; it does not establish a propagating torsional Anti-Twin sector.

The exact lapse/shift Poisson-bracket analysis and explicit relative-Lorentz reduction remain open.

## 13. Relative-Lorentz and ADM constraint audit

The next-stage analysis is recorded in [P3.2 — Relative Lorentz equation and ADM constraint audit](P3_2_RELATIVE_LORENTZ_AND_ADM_BIMETRIC_CONSTRAINT_AUDIT_2026-12-03.md). In particular, the relative Lorentz equation and the Boulware–Deser scalar constraint are distinct calculations; neither is marked complete for the general first-order torsionful theory.
