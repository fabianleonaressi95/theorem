# PSU–Anti-Twin: two-sheet geometry and gauge-covariant interface

**Date:** 2026-12-07  
**Status:** mathematical construction specification / falsifiable research programme. The algebraic two-sheet identities below are exact by definition. Their interpretation as spacetime geometry, a wormhole, a physical PSU sector, or a mechanism for Yang–Mills confinement is **OPEN**.

## 1. Scope and terminology

This document formalizes the programme's **PSU–Anti-Twin construction** as a two-sheet extension of the Q6 antipodal/gauge carrier. Here “PSU” is the programme's name for the positive-sheet sector; it is **not** an assertion that the gauge group is the mathematical group (PSU(N)=SU(N)/Z_N).

The construction keeps four structures distinct:

1. the Q6 finite cochain complex and its antipodal intertwiner;
2. the two-sheet label (mathbb C^2_{\rm sheet});
3. spacetime coframe/connection variables (if a 4D carrier is supplied);
4. internal gauge variables (U_e\in G).

Q6 is a finite combinatorial/internal carrier. It is not, by itself, a four-dimensional Lorentzian spacetime mesh.

## 2. Two-sheet state space and exact involution

Let (\mathcal H_0) be a base state space and set
\[
\mathcal H_{\rm AT}=\mathcal H_0\otimes\mathbb C^2_{\rm sheet}.
\]
In the ordered sheet basis ((+, -)), define
\[
J_{\rm AT}=I_{\mathcal H_0}\otimes\tau_1,
\qquad
Q=q_0 I_{\mathcal H_0}\otimes\tau_3,
\]
where (q_0\in\mathbb R\). Then the following identities are exact:
\[
J_{\rm AT}^2=I,\qquad J_{\rm AT}^*=J_{\rm AT},
\qquad J_{\rm AT}QJ_{\rm AT}^{-1}=-Q.
\]
Thus (J_{\rm AT}) exchanges the two sheets and reverses the sheet-odd charge (Q). The even projector is (P_c=(I+J_{\rm AT})/2), and the odd projector is (P_r=(I-J_{\rm AT})/2).

For any pair of fields (g^+,g^-) define
\[
g^c=\tfrac12(g^++g^-),\qquad
g^r=\tfrac12(g^+-g^-),\qquad
g^\pm=g^c\pm g^r.
\]
Under sheet exchange:
\[
J_{\rm AT}:\quad g^c\mapsto g^c,\qquad g^r\mapsto-g^r.
\]
These are algebraic parity statements; no metric signature or field equation follows from them alone.

## 3. Signed transition coordinate and sector assignment

Let (X\) be a proposed base manifold or a sequence of discrete approximants, equipped with a signed function
\[
\ell:X\to\mathbb R,\qquad \Sigma=\{x\in X:\ell(x)=0\}.
\]
The programme's sector convention is:
- (\ell<0): PSU sheet/sector;
- (\ell>0): Anti-Twin sheet/sector;
- (\ell=0): transition interface (the proposed throat).

The sign convention is part of the model definition. It does not prove that (\Sigma) is a smooth hypersurface, that it is traversable, or that it has wormhole geometry. Those require a specified topology, metric/coframe, regularity, and junction conditions.

If (g^\pm) are to be interpreted as Lorentzian metrics, each must be shown to be symmetric, non-degenerate and of the intended signature on its domain. The linear combinations (g^c\pm g^r) do not automatically preserve Lorentzian signature.

## 4. Geometry: independent coframe and connection

On a genuine four-dimensional oriented carrier (K_h^{(4)}), attach to each sheet:
- a coframe (E^\pm);
- an independent Lorentz connection (L^\pm_{vw}\in SO^+(1,3)), or a consistently defined Spin lift;
- optional internal gauge links (U^\pm_{vw}\in G).

For a vertex Lorentz gauge transformation (h_v^\pm\in SO^+(1,3)), use
\[
E^\pm_{vw}\mapsto h_v^\pm E^\pm_{vw},\qquad
L^\pm_{vw}\mapsto h_v^\pm L^\pm_{vw}(h_w^\pm)^{-1}.
\]
The coframe and connection are independent variables. No Levi-Civita relation is imposed unless a separate torsion-free constraint is explicitly added.

For each oriented face (f), the connection holonomy (H_f^\pm) transforms by conjugation at its base vertex. A discrete torsion candidate (\mathcal T_f^\pm) must be defined by covariantly transporting the coframe edge-vectors to a common base frame. Curvature and torsion remain distinct observables.

## 5. Anti-Twin action on geometric and internal fields

The minimal sheet-exchange action is
\[
J_{\rm AT}:(E^+,L^+,U^+,\Psi^+;E^-,L^-,U^-,\Psi^-)
\longmapsto
(E^-,L^-,U^-,\Psi^-;E^+,L^+,U^+,\Psi^+).
\]
A model may instead impose a twisted exchange, for example complex conjugation on a chosen internal representation, but the twist must be stated representation-by-representation and shown to square to the identity (or to a declared central element).

A candidate conjugate-link condition is (U^-_e=(U^+_e)^*\) for a specified complex representation. It is not universal for arbitrary compact groups or representations. It must not be conflated with Lorentz-frame exchange or with the Q6 antipodal map.

## 6. Interface at the throat

The interface (\Sigma\) needs explicit matching data. At minimum, choose and declare:

1. whether the induced coframes/metrics agree, are related by a fixed involution, or have a controlled jump;
2. whether the pullbacks of (L^\pm) are identified or related by an interface gauge transformation;
3. whether internal links/holonomies are continuous, conjugate, or separated by an interface defect;
4. which fields are even/odd under (J_{\rm AT});
5. whether the interface carries independent degrees of freedom or boundary action.

A possible *continuity ansatz* is equality of the induced even field and vanishing of the odd field at the interface, (\iota^*g^r|_\Sigma=0). This is only one candidate boundary condition, not a derived necessity. Other junction conditions may be appropriate when surface stress, torsion, or gauge flux is present.

No wormhole, traversability, or regularity claim is made until the matching problem and field equations are solved.

## 7. Relation to the certified Q6 antipode

The Q6 result in T173–T174 is:
\[
d_0P_v=A_1d_0,\qquad A_1=-P,
\]
with (P_v) the vertex antipode and (A_1) the signed edge antipode. The bipartite sign (s(x)=(-1)^{|x|}) gives (s(x)s(y)=-1) on every Q6 edge and realizes the central (SU(2)) link transformation (U_{xy}\mapsto-U_{xy}). Plaquette holonomies are unchanged because each square boundary contains four links.

This is an exact **gauge redundancy** on the one-sheet (SU(2)) lattice: it acts trivially on gauge-invariant observables. It does not by itself create a physical superselection sector or a second sheet.

The Anti-Twin extension adds an independent sheet degree of freedom (J_{\rm AT}). A physical distinction between sheets can arise only if the action, boundary conditions, matter representations, or observables distinguish the sheets in a gauge-invariant way. Merely adjoining a copy and swapping it does not establish such a distinction.

Keep separate:
\[
P_v\quad\text{(Q6 antipode)},\qquad
\Gamma_v\quad\text{(Hamming-parity spectral mirror)},\qquad
\Theta_6=\Gamma_vP_vK\quad\text{(antiunitary mirror)},
\qquad
J_{\rm AT}\quad\text{(sheet exchange)}.
\]
No identification among these operators is assumed.

## 8. Candidate action and variational variables

The most general starting point is a sum of separately specified sectors:
\[
S_h=S_{\rm Cartan}[E^\pm,L^\pm]
+S_{\rm gauge}[U^\pm]
+S_{\rm matter}[E^\pm,L^\pm,U^\pm,\Psi^\pm]
+S_{\rm interface}[\Sigma]
+S_{\rm AT}[g^c,g^r,\ldots].
\]
Every term must be local or have a declared interaction range, dimensionally consistent, invariant under its stated gauge group, and supplied with a continuum target if a continuum interpretation is claimed. Vary (E^\pm), (L^\pm), (U^\pm), matter fields, and interface variables independently. Do not tune coefficients solely to reproduce a desired spectrum or constant.

The field equations, stability, energy conditions, and existence of a regular throat are all open until derived from a concrete action.

## 9. Required audit gates

| Gate | Exact or numerical check | Status before implementation |
|---|---|---|
| AT-1 | (J_{\rm AT}^2=I), (JQJ^{-1}=-Q) | Exact algebraic identity |
| AT-2 | Even/odd decomposition (g^c,g^r) and exchange parities | Exact algebraic identity |
| AT-3 | Two independent copies of coframe/connection; local Lorentz covariance | To implement and test |
| AT-4 | Face holonomy covariance and orientation reversal on each sheet | To implement and test |
| AT-5 | Covariant torsion definition and separation from curvature | To implement and test |
| AT-6 | Explicit interface matching conditions at (\ell=0) | Open model choice |
| AT-7 | Gauge-invariant observables that distinguish sheets, if any | Open; must avoid pure gauge redundancy |
| AT-8 | A nontrivial action and independent Euler–Lagrange equations | Open |
| AT-9 | 4D carrier, Lorentzian signature, refinement maps and continuum consistency | Open |
| AT-10 | Any Yang–Mills mass-gap or Wilson area-law result | Open; not implied by T173–T175 |

## 10. Immediate falsification tests

The construction must be revised or narrowed if any of the following occurs:
- (J_{\rm AT}^2\ne I) under the chosen twist, unless a different square is explicitly intended;
- the proposed sheet-exchange law fails to preserve the declared action and boundary conditions;
- the throat matching is incompatible with non-degeneracy or the field equations;
- curvature and torsion diagnostics collapse into the same unconstrained residual;
- every proposed sheet-sensitive observable is actually gauge-equivalent to a one-sheet observable;
- the claimed continuum limit depends on the arbitrary Q6 carrier without a consistent refinement family.

## 11. Relation to the existing proposal

This document specializes the two-sheet sector sketched in [the discrete Cartan/Q6/PSU–Anti-Twin proposal](DISCRETE_CARTAN_Q6_PSU_ANTITWIN_CONSTRUCTION_PROPOSAL_2026-11-27.md). It does not replace the 4D Cartan carrier, spin-lift, Bianchi, or FEEC convergence obligations in that proposal.

**Bottom line:** the two-sheet involution and even/odd field decomposition are exact algebra. A PSU/Anti-Twin spacetime, a physical throat, nontrivial sheet superselection, and a Yang–Mills confinement mechanism remain research targets requiring an explicit action, interface conditions, gauge-invariant observables, and continuum analysis.
