# H1 orbifold V6: reproducibility gate and correction of the preliminary certificate

**Date:** 2026-12-10  
**Parent:** #1230; work package #1231  
**Status:** OPEN — the supplied 9-sector / multiplicity-15 claim is a candidate computation, not yet an accepted exact certificate.

## 1. Scope: three different carriers must remain separate

The repository already contains three distinct objects:

1. **Torus cohomology:** T216 computes the (G_0)-representation on (H^k(T^6;mathbb Q)\cong\Lambda^k\mathbb Q^6) and reports multiplicity zero for the six-dimensional irreducible (V_6) in every degree.
2. **Fixed subtori:** T217 studies (X^g\subset T^6), with centralizer action on (H^*(X^g)). It explicitly labels its all-elements inner-product calculation a screen, not the final orbifold multiplicity; it requires conjugacy-class and degree-resolved induction.
3. **Discrete cube vertices:** the new proposed certificate uses (X=V(Q_6)=\{0,1\}^6), a 64-point permutation carrier, and its fixed subsets (X^g).

These are not interchangeable. In particular, a nonzero (V_6)-multiplicity in a permutation module built from fixed **vertices** does not contradict T216's vanishing in torus cohomology. It also does not establish a nonzero class in Borel equivariant cohomology or in the Artinian face-ring quotient required by Adiprasito 9.2.

## 2. Correct representation-theoretic test

For a finite group (G), (g\in G), centralizer (C=C_G(g)), and a precisely defined (C)-module (W_g) carried by the fixed sector, the induced-sector multiplicity is
\[
\operatorname{mult}_G(V_6,\operatorname{Ind}_{C}^{G}W_g)
=\dim\operatorname{Hom}_{C}(\operatorname{Res}^{G}_{C}V_6,W_g)
=\frac1{|C|}\sum_{c\in C}\chi_{V_6}(c)\,\overline{\chi_{W_g}(c)}.
\]
For the discrete vertex proposal, (W_g=\mathbb Q[X^g]) is the permutation module of the centralizer on the fixed vertices. This must be stated explicitly. The invariant dimension
\[
\dim W_g^{C}=\frac1{|C|}\sum_{c\in C}\chi_{W_g}(c)
\]
is a different quantity. Knowing that it equals one does not determine the displayed (V_6)-multiplicity.

For (g=e), (C=G), and (W_e=\mathbb Q[X]). Its (V_6)-multiplicity is a property of the 64-vertex permutation representation. It is not the multiplicity in (H^*(T^6)). All outputs and prose must preserve this distinction.

## 3. What the supplied table currently establishes — and what it does not

The supplied summary reports:
- (|G_0|=4608), 65 conjugacy classes;
- 9 classes with nonempty fixed vertex sets;
- one-dimensional centralizer-invariant subspace in each of those sectors;
- proposed induced (V_6)-multiplicities (1,3,2,2,1,1,3,2,1), summing to 16, with 15 in the eight nonidentity sectors.

These are **reported inputs**, not independently reproduced repository facts in this branch. The purported files
`scripts/audits/audit_q6_h1_orbifold_v6.py`,
`tests/test_q6_h1_orbifold_v6.py`, and
`audits/Q6_H1_ORBIFOLD_V6.json`
were not present on the inspected default branch at the time of this audit.

The identity-sector value 1 is not intrinsically inconsistent with T216: it refers to (\mathbb Q[V(Q_6)]), not (H^*(T^6)). However, the supplied prose conflates “untwisted torus cohomology” and “identity fixed-vertex permutation sector”. They must be renamed and reported separately.

## 4. Exactness defects to resolve before acceptance

The pasted JSON reports:
- `character_norm: 1.0`;
- `frobenius_schur_indicator: 1`;
- `max_character_integrality_deviation: 1.7763568394002505e-15`.

The first and third are floating-point diagnostics. A deviation near machine precision is not an exact integrality proof. The final audit must use integer/rational character values and exact sums (or provide a separate exact integer certificate whose verification does not depend on floating-point tolerance).

The final reproducibility package must include:

1. A canonical exact encoding of every element of (G_0), its multiplication, and its action on the 64 vertices.
2. A proof/test that the proposed group is exactly the claimed wreath/semidirect product, with order 4608, and a reproducible conjugacy-class partition with centralizer orders.
3. An explicit six-dimensional rational representation (V_6), its matrices or exact character table, and exact proofs of character norm 1, irreducibility, rationality and Frobenius–Schur indicator.
4. For every conjugacy-class representative (g), the exact fixed-vertex set (X^g), centralizer action, and exact permutation character (\chi_{W_g}).
5. Exact computation of both (\dim W_g^{C_G(g)}) and (\operatorname{mult}_G(V_6,\operatorname{Ind}_{C_G(g)}^G W_g)), with no substitution of one for the other.
6. A proof that the result is independent of the chosen representative and a test that recomputes the full class sum.
7. A reconciliation with T216 and T217 that preserves their distinct carriers and coefficient systems.

The sum 16 is the multiplicity in the direct sum of the nine induced fixed-vertex permutation sectors only if all nine sector modules and the induction convention above are the ones actually implemented. The “twisted contribution 15” is then the sum over the eight nonidentity classes. It is not automatically an orbifold cohomology group or a Borel-equivariant cohomology result.

## 5. Relation to Adiprasito 9.2 and H2–H4

Even if the discrete fixed-vertex calculation is certified, it closes only this H1 diagnostic for the specified (G_0\)-set. It does not by itself prove a hypothesis of Adiprasito 9.2.

- H2 still needs an explicitly defined Borel construction and coefficient system, followed by differentials and convergence/extension control.
- H3 still needs an actual fibration (F\to E\to B).
- H4 remains a separate analytic/PSU question until a metric and operator are specified and shown to enter the theorem's hypotheses.

The two geometric targets in the repository remain separate: the 3-manifold double (\#^{129}(S^1\times S^2)) has an (H_0)-only railway gate, while the (S^6) target with cubical 2-skeleton requires (H_0+H_1). This H1 representation screen does not certify either railway.

## 6. Decision

**H1 status: OPEN pending reproducible exact artifacts.** The proposed 15/16 figures are retained as a candidate result to reproduce, not entered as a theorem or exact certificate. No theorem-register status is upgraded in this change.

Acceptance criterion: merge only after the exact script, tests, machine-readable certificate, and a source-linked theorem card reproduce the induced-sector multiplicities and pass the checks above.
