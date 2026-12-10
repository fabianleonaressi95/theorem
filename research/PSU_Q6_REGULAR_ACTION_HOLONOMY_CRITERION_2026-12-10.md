# PSU–Q6 holonomy criterion: rigidity of a regular six-involution action

**Date:** 10 December 2026  
**Classification:** exact finite group theorem and exact audit of the currently known PSU/Q6 maps.  
**Status:** the regular-action criterion is **PROVED**. The known three maps generate only an order-eight group and are not transitive on Q6. A PSU-derived six-generator holonomy representation remains **OPEN**.

## 1. The question after the Abelian-link obstruction

A common-charge scalar \(U(1)\) link is proportional to the identity on the 64 Q6 labels and cannot permute them. A possible replacement is a source-derived internal holonomy representation. Before proposing a particular non-Abelian model, one can prove exactly what such a representation must satisfy.

Let \(V\) be the 64-element set of physical aggregate labels. Let \(s_1,\ldots,s_6\in\operatorname{Sym}(V)\) be candidate transitions.

## 2. Theorem: regular six-involution criterion

**Theorem 2.1.** Suppose
\[
s_i^2=1,\qquad s_is_j=s_js_i\quad(1\le i,j\le6).
\tag{1}
\]
Then the generated group \(G=\langle s_1,\ldots,s_6\rangle\) is an elementary abelian 2-group, and
\[
|G|\le 2^6=64.
\]
For a base state \(v_0\in V\), the following are equivalent:

1. the action of \(G\) on \(V\) is free and transitive;
2. the 64 products \(s_1^{\epsilon_1}\cdots s_6^{\epsilon_6}v_0\), \(\epsilon_i\in\{0,1\}\), are pairwise distinct;
3. the map
\[
\Phi_{v_0}:\mathbb F_2^6\to V,\quad
\epsilon\mapsto s_1^{\epsilon_1}\cdots s_6^{\epsilon_6}v_0
\tag{2}
\]
is a bijection.

In that case \(|G|=64\), the action is regular, and the six generators are independent. Every such action is conjugate, by the bijection \(\Phi_{v_0}\), to the translation action of \(\mathbb F_2^6\) on itself.

**Proof.** By (1), every word can be reordered and each exponent reduced modulo two. Hence every group element is represented by at least one of the 64 products \(s_1^{\epsilon_1}\cdots s_6^{\epsilon_6}\), so \(|G|\le64\); these representations need not be unique unless the generators are independent. The orbit of \(v_0\) is exactly the image of (2). Pairwise distinctness of the 64 images is equivalent to the orbit having size 64. Since \(|V|=64\), this is transitivity; orbit-stabilizer then gives a trivial stabilizer, hence freeness. Conversely a free transitive action has orbit size 64, so all 64 products are distinct. Under this condition (2) is a bijection and intertwines each \(s_i\) with translation by the \(i\)-th standard basis vector. QED.

**Consequence.** A proposed set of six commuting involutions is not a new action merely because each squares to one. The 64 words must be distinct on every base state. If one nonempty product acts trivially, the action cannot be regular.

## 3. Holonomy form of the criterion

Suppose the six transitions arise as permutation parts of six source-derived unitary holonomies \(U_i\) on an associated bundle over the 64 physical sectors. To induce the claimed flat action, their permutation parts \(s_i\) must satisfy
\[
s_i^2=1,\qquad
\mathcal K_{ij}=U_iU_jU_i^{-1}U_j^{-1}
\quad\leadsto\quad
\pi(\mathcal K_{ij})=1
\tag{3}
\]
for all 15 pairs, where \(\pi\) denotes the induced action on physical labels. The full unitary commutator need not be the identity if it is a central phase invisible on projective labels; that phase must nevertheless be recorded and checked against the matter representation. It is not legitimate to discard it before specifying the representation.

Once the induced permutations commute, Theorem 2.1 applies. Thus the finite proof has two independent gates:
- **holonomy gate:** all 15 induced commutators are trivial and each induced map is an involution;
- **regularity gate:** all 64 words in (2) are distinct.

The first gate is a curvature/holonomy statement. The second is a faithfulness and orbit statement. Neither follows from the other.

## 4. Exact audit of the three known PSU/Q6 maps

On \(V=\{0,\ldots,7\}^2\), the already defined label maps are
\[
C(L,U)=(L\oplus7,U\oplus7),\qquad
T(L,U)=(U,L).
\]
The sheet exchange \(J(s,v)=(1-s,v)\) acts on the doubled carrier \(\{0,1\}\times V\), not on \(V\).

The label group \(\langle C,T\rangle\) has order four. It has eight two-element orbits and twelve four-element orbits, hence 20 orbits. Adding the independent sheet exchange gives a group of order eight on 128 states and still 20 orbits. This is not a regular action on either carrier. In particular, counting the sheet involution as a third Q6 generator is a carrier error.

## 5. The \(1+7+7+49\) sectors

The criterion is about the full 64-dimensional carrier. It does not permit replacing it with a smaller quotient. If the decomposition
\[
\mathcal H_{Q6}=\mathcal H_0\oplus\mathcal H_L\oplus
\mathcal H_U\oplus\mathcal H_M,\quad
\dim=(1,7,7,49)
\]
is physically meaningful, every proposed \(U_i\) must be tested against its four projectors. Sector preservation requires \([U_i,P_\alpha]=0\); sector mixing requires a separately derived coupling law. No sector, especially the 49-dimensional mixed sector, is dropped in this criterion.

## 6. What remains to be derived from PSU

The theorem is a classification/acceptance criterion, not a physical derivation of the six maps. A PSU model must still supply:
1. a 64-state space and a source-derived bijection to the aggregate labels;
2. six distinguished holonomy or canonical transformations, without defining them as coordinate flips;
3. their involution relations and all 15 induced commutator relations;
4. the 64 distinct images in (2);
5. the physical origin of the associated elementary 2-cells and any distinguished generator pairing.

Until those data exist, the six PSU transitions remain **OPEN**. The present theorem prevents a circular proof: it says exactly what must be verified after the dynamics supplies candidates.

## 7. Executable exact audit

Run:
\`\`\`bash
python -m pytest -q tests/test_psu_q6_regular_action_criterion.py
python scripts/audit_psu_q6_regular_action_criterion.py
\`\`\`
The script enumerates the known \(C,T,J\) group and orbit partitions, and checks the regular-action criterion on the canonical translation model solely as a reference certificate. It does not assert that the canonical flips are physical PSU transitions.
