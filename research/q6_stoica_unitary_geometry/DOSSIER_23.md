# Dossier 23 — Unitary ambiguity, Fano incidence, and geometric selection on Q6

**Status: exact finite symmetry audit; geometric/physical selection remains OPEN.**

This dossier turns the comparison with Ovidiu C. Stoica, *And spacetime emerges as already being* (arXiv:2612.41271v1), into a finite, reproducible Q6 problem. It deliberately separates algebraic equivalence, Fano incidence, Hamming-cube adjacency, and physical interpretation.

## 1. Finite base object

Write
\[
Q_6=\mathbb F_2^3\times\mathbb F_2^3.
\]
Its 64 states split into four strata:
\[
\{(0,0)\}\sqcup ((\mathbb F_2^3\setminus\{0\})\times\{0\})
\sqcup (\{0\}\times(\mathbb F_2^3\setminus\{0\}))
\sqcup ((\mathbb F_2^3\setminus\{0\})^2),
\]
with cardinalities \(1+7+7+49=64\).

Each nonzero block carries the Fano plane whose seven lines are
\[
\{x,y,x+y\},\qquad x,y\in\mathbb F_2^3\setminus\{0\},\ x\ne y.
\]

## 2. Exact symmetry layers

The audit distinguishes three groups that must not be conflated.

1. **Fano-incidence automorphisms.** On one block these are \(GL(3,2)\), of order 168. Independently on the two blocks the product has order \(168^2=28224\). If exchanging the two blocks is admitted, the semidirect extension has order 56448.
2. **Hamming-cube automorphisms.** On one block \(Aut(Q_3)=\mathbb F_2^3\rtimes S_3\), of order 48. This group does not preserve the distinguished zero point in general.
3. **Simultaneous Fano and cube automorphisms.** Their intersection on one block is the coordinate-permutation subgroup \(S_3\), of order 6. On two blocks the simultaneous group has order 36, or 72 when block exchange is admitted.

Thus the often-quoted groups \(GL(3,2)\) and \(B_3\) are not interchangeable. In particular, \(GL(3,2)\) does not preserve the standard Hamming metric in general. The exact intersection is the relevant simultaneous symmetry group when both structures are fixed.

The product Fano action preserves the four strata, with block exchange interchanging the two 7-element strata.

## 3. Exact audit

Run:

\`\`\`sh
python scripts/audits/q6_stoica_unitary_geometry_audit.py
\`\`\`

Expected output includes:
- 64 states and strata 1, 7, 7, 49;
- 7 Fano lines;
- \(|GL(3,2)|=168\);
- \(|Aut(Q_3)|=48\);
- intersection order 6;
- product Fano order 28224 (56448 with block swap);
- simultaneous Fano/cube order 36 (72 with block swap).

The script enumerates finite maps and checks the claims directly using exact integer/bit arithmetic. It uses only the Python standard library.

## 4. Audit of the entropy-to-orthogonality step in Stoica's Postulate 4

The implication
\[
S(t_1)\ne S(t_2)\ \Longrightarrow\ 
U(t_1,t_0)\mathcal H_0\perp U(t_2,t_0)\mathcal H_0
\]
is not valid in general.

A simple exact counterexample uses density matrices
\[
\rho=\operatorname{diag}(3/4,1/4),\qquad
\sigma=\operatorname{diag}(2/3,1/3).
\]
They are distinct and have different von Neumann entropies, but both have support equal to all of \(\mathbb C^2\). Their supports are therefore not orthogonal.

There is a second distinction: global unitary evolution preserves the spectrum of a density operator and hence its von Neumann entropy. Any entropy increase invoked in a unitary-only framework must be specified as coarse-grained, reduced/subsystem, or otherwise non-fine-grained entropy. That definition and its assumptions must be stated before it can support an orthogonality claim.

## 5. What is required for the macrostate decomposition

For a fixed orthogonal macro-projector family \((P_a)_a\), an evolved subspace \(K_t=U(t,t_0)\mathcal H_0\) decomposes as a direct sum of its macrosector intersections only if it is reducing for the projectors. In finite dimension, a sufficient condition is that the orthogonal projector \(Q_t\) onto \(K_t\) commutes with every \(P_a\):
\[
[Q_t,P_a]=0\quad\text{for all }a.
\]
Without such a compatibility condition, the asserted decomposition (17) does not follow merely from the existence of the global macro-decomposition.

Even when this condition holds, it does not select position operators, a metric, locality, or a Lorentzian spacetime. Those require additional structure and reconstruction theorems.

## 6. BBGN boundary

The local BGN exterior-fibre operator
\[
K_{\rm BGN}=\varepsilon(e^{012}-e^{345})+
\varepsilon(e^{012}-e^{345})^*
\]
acts on a 64-dimensional exterior algebra. Its 64-dimensional carrier space is not, merely by dimension count, the 64-vertex permutation space of \(Q_6\). A representation/intertwining map is required before its symmetry group can be identified with a Q6 geometric automorphism group.

This dossier therefore does **not** claim that the Fano/cube symmetry audit classifies the stabilizer of \(K_{\rm BGN}\), nor that torsion selects a unique physical geometry. That is a separate, explicitly OPEN bridge.

## 7. Epistemic status

- **EXACT_CERTIFICATE:** finite state count, Fano lines, group orders, and the Fano/cube intersection, as checked by the accompanying executable enumeration.
- **PROVED:** global unitary invariance of von Neumann entropy; unequal density-matrix entropies do not imply orthogonal supports (the displayed exact example).
- **CONDITIONAL:** macrosector decomposition under the stated reducing-subspace/projector-commutation condition.
- **OPEN:** canonical physical selection of a Q6 geometry; reconstruction of metric/locality/Lorentzian structure; intertwining of the Q6 permutation representation with the BGN exterior-fibre operator; any global BBGN equivalence.

## Reference

O. C. Stoica, *And spacetime emerges as already being*, arXiv:2612.41271v1 (2026), especially Acts II–III and VII, equations (14)–(20). The present dossier audits mathematical implications; it does not adopt the paper's claims about sentience as mathematical premises.
