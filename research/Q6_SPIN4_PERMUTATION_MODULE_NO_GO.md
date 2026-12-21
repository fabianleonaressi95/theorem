# Q6 permutation module: exact GL(3,2)^2 representation audit

**Status:** exact finite-group enumeration plus a representation-theoretic no-go result.  
**Scope:** natural permutation action of \(G=GL(3,2)_L\times GL(3,2)_R\) on \(Q_6=\mathbb F_2^3\times\mathbb F_2^3\). This is a test of the natural bit-coordinate action, not every possible action one might define on a 64-dimensional space.

## 1. Do not confuse the state partition with the module decomposition

The 64 states split by whether each three-bit component is zero:
\[
64=1+7_L+7_R+49_{LR}.
\]
This is an orbit/state partition: the four pieces are \((0,0)\), \((x\ne0,0)\), \((0,y\ne0)\), and \((x\ne0,y\ne0)\). It is **not** the irreducible decomposition of the real permutation representation.

For one factor, \(GL(3,2)\) fixes zero and acts 2-transitively on the seven nonzero vectors. Therefore its 8-point permutation module decomposes over \(\mathbb R\) as
\[
\mathbb R[\mathbb F_2^3]\cong 2\,\mathbf1\oplus W_6,
\]
where \(W_6\) is the 6-dimensional augmentation representation of the 7-point action, absolutely irreducible and of real type.

For the product action, tensoring the two factors gives
\[
\boxed{\mathbb R[Q_6]\cong
4\,\mathbf1\oplus
2\,W_{6,L}\oplus
2\,W_{6,R}\oplus
(W_{6,L}\otimes W_{6,R})}.
\]
The dimensions are \(4+12+12+36=64\). The 36-dimensional mixed representation is absolutely irreducible of real type and occurs with multiplicity one.

## 2. Exact finite enumeration

The accompanying script enumerates all invertible 3-by-3 matrices over \(\mathbb F_2\), confirming:
- \(|GL(3,2)|=168\);
- the seven nonzero vectors form one orbit;
- ordered pairs of distinct nonzero vectors form one orbit of size 42;
- the ordered-pair orbit sizes on the 8-point set are \([1,7,7,7,42]\);
- the product action has \(5^2=25\) orbitals.

The predicted commutant dimension is independently checked:
\[
\dim\operatorname{End}_G(\mathbb R[Q_6])
=4^2+2^2+2^2+1^2=25.
\]
The script uses finite enumeration and integer arithmetic only.

## 3. No-go: no G-equivariant complex or quaternionic structure

Suppose a real-linear operator \(J\) on \(\mathbb R[Q_6]\) commutes with the full natural product action and satisfies \(J^2=-I\). Since the 36-dimensional real-type irreducible summand occurs exactly once, Schur's lemma forces \(J\) to act on that summand as a real scalar. No real scalar squares to \(-1\). Contradiction.

Hence, for this natural permutation representation:
\[
\boxed{\text{there is no }G\text{-equivariant complex structure, and therefore no }G\text{-equivariant quaternionic structure.}}
\]

This is a genuine obstruction to an invertible intertwiner that would identify the natural Q6 permutation module with a quaternionic module while preserving the full \(GL(3,2)_L\times GL(3,2)_R\) action and a commuting quaternionic structure.

It does **not** rule out:
- an intertwiner for a proper subgroup;
- a non-invertible intertwiner or a selected submodule;
- an enlarged module with an additional internal fibre;
- a different, explicitly specified action of \(G\) on \(\mathbb H^{16}\) that does not commute with the quaternionic structure;
- a continuous Spin(4) action introduced independently and then restricted to a suitable subgroup.

## 4. Consequence for the Spin(4) programme

The natural Q6 action cannot simply be declared to be the left/right \(SU(2)\) action. In fact, \(GL(3,2)\) has order 168 and cannot embed as a finite subgroup of \(SU(2)\): finite subgroups of \(SU(2)\) have cyclic, binary-dihedral, binary-tetrahedral, binary-octahedral, or binary-icosahedral type, and none has order 168. The correct bridge must therefore be representation-level and may require restriction to a subgroup, a quotient, or an enlarged fibre.

The previously established \(\mathbb H^{16}\) internal-fibre extension in PR #676 remains valid as an enlarged construction; this audit says it is not an equivariant quaternionic realization of the *natural* Q6 permutation module under the full product group.

## 5. Epistemic ledger

| Claim | Status |
|---|---|
| \(|GL(3,2)|=168\) and the 7 nonzero vectors form a 2-transitive orbit | **EXACT_CERTIFICATE** |
| Natural Q6 permutation module decomposition \(4\cdot1+2\cdot6_L+2\cdot6_R+36_{LR}\) | **PROVED** (representation-theoretic derivation; finite counts audited) |
| Commutant dimension is 25 | **EXACT_CERTIFICATE** |
| No full-G-equivariant complex/quaternionic structure on the natural permutation module | **PROVED** |
| A restricted-subgroup or enlarged-fibre intertwiner exists | **OPEN** |
| Natural Q6 left/right factors are literally the two Spin(4) factors | **REFUTED for the full natural permutation action** |

## 6. Reproducibility

Run `python audits/q6_spin4_permutation_module_audit.py` and `python -m unittest tests.test_q6_spin4_permutation_module_audit -v`.
