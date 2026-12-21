# Q6 permutation module: exact GL(3,2)^2 representation audit

**Status:** exact finite-group enumeration plus a representation-theoretic no-go result.  
**Scope:** natural permutation action of \(G=GL(3,2)_L\times GL(3,2)_R\) on \(Q_6=\mathbb F_2^3\times\mathbb F_2^3\). This tests the natural bit-coordinate action, not every possible action on a 64-dimensional space.

## 1. Do not confuse the state partition with the module decomposition

The 64 states split by whether each three-bit component is zero:
\[
64=1+7_L+7_R+49_{LR}.
\]
This is an orbit/state partition: \((0,0)\), \((x\ne0,0)\), \((0,y\ne0)\), and \((x\ne0,y\ne0)\). It is **not** the irreducible decomposition of the real permutation representation.

For one factor, \(GL(3,2)\) fixes zero and acts 2-transitively on the seven nonzero vectors. Therefore its 8-point permutation module decomposes over \(\mathbb R\) as
\[
\mathbb R[\mathbb F_2^3]\cong 2\,\mathbf1\oplus W_6,
\]
where \(W_6\) is the 6-dimensional augmentation representation of the 7-point action, absolutely irreducible and of real type.

For the product action:
\[
\boxed{\mathbb R[Q_6]\cong
4\,\mathbf1\oplus
2\,W_{6,L}\oplus
2\,W_{6,R}\oplus
(W_{6,L}\otimes W_{6,R})}.
\]
The dimensions are \(4+12+12+36=64\). The 36-dimensional mixed representation is absolutely irreducible of real type and occurs once.

## 2. Exact finite enumeration

The script enumerates all invertible 3-by-3 matrices over \(\mathbb F_2\), confirming:
- \(|GL(3,2)|=168\);
- the seven nonzero vectors form one orbit;
- ordered pairs of distinct nonzero vectors form one orbit of size 42;
- ordered-pair orbit sizes on the 8-point set are \([1,7,7,7,42]\);
- the product action has \(5^2=25\) orbitals.

The predicted commutant dimension is:
\[
\dim\operatorname{End}_G(\mathbb R[Q_6])
=4^2+2^2+2^2+1^2=25.
\]
The script uses finite enumeration and integer arithmetic only.

## 3. No-go: no G-equivariant complex or quaternionic structure

Suppose a real-linear operator \(J\) on \(\mathbb R[Q_6]\) commutes with the full natural product action and satisfies \(J^2=-I\). The 36-dimensional real-type irreducible summand occurs exactly once. By Schur's lemma, every commuting endomorphism restricts to a real scalar on that summand. No real scalar squares to \(-1\). Contradiction.

Thus:
\[
\boxed{\text{No }G\text{-equivariant complex structure, hence no }G\text{-equivariant quaternionic structure, exists on this module.}}
\]

This obstructs an invertible intertwiner identifying the natural Q6 permutation module with a quaternionic module while preserving the full \(G\)-action and a commuting quaternionic structure.

It does **not** rule out:
- an intertwiner for a proper subgroup;
- a non-invertible intertwiner or selected submodule;
- an enlarged module with an additional internal fibre;
- a different action of \(G\) on \(\mathbb H^{16}\) that does not commute with the quaternionic structure;
- a continuous Spin(4) action introduced independently and then restricted to a suitable subgroup.

## 4. Consequence for the Spin(4) programme

The natural Q6 action cannot simply be declared to be the left/right \(SU(2)\) action. In particular, \(GL(3,2)\) is non-abelian simple of order 168. It cannot embed in \(SU(2)\): finite subgroups of \(SU(2)\) are cyclic, binary-dihedral (solvable), or binary polyhedral of orders 24, 48, and 120. None is isomorphic to \(GL(3,2)\).

The correct bridge must therefore be representation-level and may require restriction to a subgroup, a quotient, or an enlarged fibre. The previously established \(\mathbb H^{16}\) internal-fibre extension in PR #676 remains valid as an enlarged construction; this audit says it is not an equivariant quaternionic realization of the *natural* Q6 permutation module under the full product group.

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

Run `python audits/q6_spin4_permutation_module_audit.py` and `python -m unittest discover -s tests -p "test_q6_spin4_permutation_module_audit.py" -v`.
