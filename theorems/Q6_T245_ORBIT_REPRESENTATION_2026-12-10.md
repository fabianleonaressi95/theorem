# T245 — Exact representation decomposition of the Q6 anisotropic orbit hulls

**Date:** 2026-12-10  
**Status:** OPEN — implementation and synthetic character checks; archive replay required before reporting the orbit-hull dimensions or multiplicities.

## 1. Why the six-dimensional seed is not yet a representation

Let \(G\cong D_8\times C_2\) be the 16-element subgroup preserving the archived Q6 adjacency. Let
\[
Y_A=B_1Q_{\mathrm{tangent}}J_A,\qquad
Y_B=B_1Q_{\mathrm{tangent}}J_B,\qquad
Y_{AB}=[Y_A\mid Y_B].
\]
The preceding exact archive certificate proves
\[
\operatorname{Stab}_G(\operatorname{im}Y_A)
=\operatorname{Stab}_G(\operatorname{im}Y_B)
=\operatorname{Stab}_G(\operatorname{im}Y_{AB})
=\{1\}.
\]
In particular, none of these nonzero seed spaces is \(G\)-invariant. Therefore no restricted representation \(G\to GL(Y_{AB})\) is induced by the ambient action. The alternatives \(3\oplus3\) and \(5\oplus1\) are **not meaningful decompositions of this six-dimensional seed space under \(G\)**. A nonzero compression or projected action would not repair this: it would generally fail the group multiplication law.

## 2. Correct representation-theoretic object

For each seed frame \(F\in\{Z_A,Z_B,Z_{AB},Y_A,Y_B,Y_{AB}\}\), form its invariant orbit hull
\[
\mathcal H_G(F)=\sum_{g\in G} g(\operatorname{im}F)
=\operatorname{span}\{\rho(g)F:g\in G\}.
\]
This is the smallest \(G\)-invariant subspace containing the seed. The ambient action restricts to a genuine representation on \(\mathcal H_G(F)\). Its dimension is at most \(16\dim F\), hence at most 48 for a triplet and 96 for the joint six-frame.

The task is to compute an exact basis \(H_F\) of each orbit hull, then the unique matrices \(R_F(g)\) satisfying
\[
\rho(g)H_F=H_FR_F(g).
\]
The certificate must verify these identities exactly and check
\[
R_F(g)R_F(h)=R_F(gh),\qquad
\chi_F(g)=\operatorname{tr}R_F(g).
\]

## 3. Irreducible decomposition of \(D_8\times C_2\)

The group has ten real irreducible representations: eight one-dimensional representations, specified by
\[
r\mapsto\epsilon_r,\quad s\mapsto\epsilon_s,\quad
z\mapsto\epsilon_z,\qquad
\epsilon_r,\epsilon_s,\epsilon_z\in\{\pm1\},
\]
and two two-dimensional representations, obtained from the standard two-dimensional irreducible representation of \(D_8\) with the two choices \(z\mapsto\pm I_2\).

For each irreducible character \(\chi_\lambda\), compute
\[
m_\lambda(F)=\frac1{16}\sum_{g\in G}
\overline{\chi_\lambda(g)}\chi_F(g).
\]
All multiplicities must be nonnegative integers and satisfy
\[
\dim\mathcal H_G(F)=\sum_\lambda
m_\lambda(F)\dim V_\lambda.
\]
The ten irreducible characters must themselves pass the exact orthogonality relations.

## 4. Decision rule for the 3–6–9 question

- Do **not** label the six seed modes \(3\oplus3\) or \(5\oplus1\) under \(G\): the seed is not invariant.
- Report the irreducible decomposition of each orbit hull. This is a finite-group decomposition and need not have dimensions 3, 5, 6, or 9.
- A \(5\oplus1\) interpretation would require an independently specified \(SO(3)\)-action or an equivariant identification with the symmetric-square representation; it does not follow from the abstract dimensions.
- A \(3\oplus3\) interpretation would likewise require an invariant splitting and two copies of a specified three-dimensional representation. The archive stabilizer result rules out an invariant A/B splitting under the full 16-element group.
- A nine-dimensional completion is admissible only if it arises as a natural invariant or equivariant construction, not by adjoining three arbitrary directions.

## 5. Reproducibility

The script scripts/audits/q6_t245_orbit_representation.py reads the same two archive bundles as the prior stabilizer certificate, interprets stored binary64 data as exact dyadic rationals, constructs the corrected edge frame, builds all six orbit hulls, and computes exact character multiplicities.

Run:
\`\`\`bash
python scripts/audits/q6_t245_orbit_representation.py \\
  --rgs-bundle 188D_FINAL_BUNDLE.zip \\
  --a13-bundle A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip \\
  --output reports/Q6_T245_ORBIT_REPRESENTATION_2026-12-10.json
\`\`\`

The two bundles are not tracked in the repository tree, so the archive replay remains a required external-input gate. No orbit-hull dimensions, multiplicities, or new representation theorem are asserted by this task card.
