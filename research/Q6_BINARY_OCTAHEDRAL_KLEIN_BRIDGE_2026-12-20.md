# Q6, binary polyhedral groups, and the Klein-quartic stabilizer

**Date:** 2026-12-20  
**Status:** exact finite group and module certificate  
**Context:** merged Q6 quaternionic connection (#676) and GAP permutation-module audit (#1504)

## 1. Main result

The quaternionic groups already present in the Q6 work fit into a precise subgroup/quotient diagram:
\[
\boxed{
2T\triangleleft 2O
\xrightarrow{\;2:1\;} S_4
\hookrightarrow GL(3,2)\cong PSL(2,7).
}
\]
Here (2T) is the binary tetrahedral group of order 24, (2O) is the binary octahedral group of order 48, and the map (2O\to S_4) has kernel ({+1,-1}). The image of (2T) is (A_4\triangleleft S_4).

The (S_4) subgroup is realized concretely as the stabilizer of a nonzero vector in the natural three-dimensional (\mathbb F_2)-space for (GL(3,2)). Since (GL(3,2)\cong PSL(2,7)), this is an (S_4) subgroup of the order-168 Klein-quartic automorphism group.

**Important distinction:** (2O) is not a subgroup of (GL(3,2)). It maps onto the (S_4) stabilizer with central kernel ({\pm1}). The 2-fold spin lift and the 3-dimensional characteristic-two action are related by this quotient, not by identifying the groups.

## 2. Exact quaternionic realization

The audit constructs the binary tetrahedral group from:
- the eight units (\pm1,\pm i,\pm j,\pm k);
- the sixteen Hurwitz units ((\pm1\pm i\pm j\pm k)/2).

It constructs the remaining 24 elements of (2O) as the quaternions with exactly two nonzero coordinates, each equal to (\pm1/\sqrt2).

All coefficients are represented exactly in (\mathbb Q(\sqrt2)), using rational pairs (a+b\sqrt2). The audit checks closure, inverses, unit norm, and group orders:
\[
|2T|=24,\qquad |2O|=48.
\]

Conjugation on imaginary quaternions gives a rotation action on the three coordinate axes. The induced action on the four unoriented body diagonals has image (S_4) and kernel exactly ({\pm1}). The preimage of the even permutations (A_4) is exactly (2T).

Thus the binary tetrahedral and octahedral groups are not merely matching numbers: the subgroup and quotient maps are checked element by element.

## 3. The (S_4) subgroup inside (GL(3,2))

Let (S_4) permute the four coordinates of (\mathbb F_2^4). Its even-weight subspace
\[
E=\{(x_1,x_2,x_3,x_4):x_1+x_2+x_3+x_4=0\}
\]
has dimension three and is invariant. The induced representation
\[
S_4\longrightarrow GL(E)\cong GL(3,2)
\]
is faithful. It fixes the vector ((1,1,1,1)in E).

The exact audit enumerates all 168 invertible (3\times3) matrices over (\mathbb F_2), computes the stabilizer of the corresponding nonzero vector ((1,1,1)), and verifies that it is exactly the image of the 24 permutations:
\[
\operatorname{Stab}_{GL(3,2)}(1,1,1)\cong S_4.
\]
The image of (2T) is the (A_4) subgroup of order 12.

## 4. Why the GAP dimensions (6+6+6+6+36) appear

Write (X=\mathbb F_2^3), and let (M=\mathbb F_2[X]) be its eight-dimensional permutation module for (GL(3,2)).

The zero vector is a fixed point, giving one trivial summand. On the seven nonzero vectors, the constant vector
\[
c=\sum_{x\ne0} e_x
\]
is invariant. The augmentation functional has value (7=1) in (\mathbb F_2) on (c), so the constant line complements the six-dimensional augmentation kernel (A):
\[
\mathbb F_2[X\setminus\{0\}]
=\langle c\rangle\oplus A,
\qquad \dim A=6.
\]
Therefore
\[
M\cong \mathbf1^{\oplus2}\oplus A.
\]

For the product action of (G=GL(3,2)_L\times GL(3,2)_R) on (X_L\times X_R), the 64-dimensional permutation module is the tensor product of the two eight-dimensional modules:
\[
\begin{aligned}
M_L\otimes M_R
&\cong(\mathbf1^{\oplus2}\oplus A_L)
       \otimes(\mathbf1^{\oplus2}\oplus A_R)\\
&\cong\mathbf1^{\oplus4}
 \oplus A_L^{\oplus2}
 \oplus A_R^{\oplus2}
 \oplus(A_L\otimes A_R).
\end{aligned}
\]
The dimensions are exactly
\[
\boxed{64=4+6+6+6+6+36.}
\]
After quotienting by the four-dimensional fixed submodule:
\[
\boxed{60=6+6+6+6+36.}
\]

This is the structural explanation of the dimensions recorded in the GAP audit. It does not rely on treating the five returned components as simple modules. The 36-dimensional component is the tensor product (A_L\otimes A_R), consistent with the archived full-rank GAP intertwiner in PR #1504.

## 5. Restriction to (S_4): the six-point module

Under the (S_4) point stabilizer in (GL(3,2)), the seven nonzero vectors split into:
- one fixed nonzero vector;
- one orbit of six remaining nonzero vectors.

The six vectors correspond to the six two-element subsets of four letters. The six-dimensional augmentation module (A) is (S_4)-equivariantly isomorphic to the permutation module on those six points.

An explicit isomorphism is:
\[
\phi:\mathbb F_2^6\longrightarrow A,
\qquad
(x_1,\ldots,x_6)\longmapsto
\left(\sum_{j=1}^6x_j,x_1,\ldots,x_6\right).
\]
The first coordinate is the coefficient at the fixed point. It is uniquely determined by the augmentation-zero condition. The audit checks equivariance for all 24 permutations and all 64 vectors.

Consequently, under (S_{4,L}\times S_{4,R}),
\[
A_L\otimes A_R
\]
is the 36-dimensional permutation module on the product of two six-point sets. This gives a concrete finite-set interpretation of the GAP (W_{36}\cong U_L\boxtimes U_R) tensor component.

## 6. The central-character distinction

There are two different kinds of representation in the construction:

- The 6D and 36D Q6 modules are pulled back from (S_4\subset GL(3,2)). Thus the central element (-1\in2O) acts trivially on them.
- The defining quaternionic representation on (\mathbb H) is faithful as a binary-group representation. The same central element acts as (-I_4).

Therefore the quaternionic fibre is a spinorial lift, whereas the Q6 augmentation modules are representations of the rotational quotient. They cannot be identified by a nonzero (2O)-equivariant map over characteristic zero while their central actions differ. A coupling must keep these two representation types distinct.

This distinction is useful when combining the already-existing Q6 (Sp(1)) connection with the GAP decomposition: the tensor factor (36) is not itself a quaternionic spinor.

## 7. Relation to the Klein quartic—and what remains open

The Klein quartic has genus three and automorphism group
\[
\operatorname{Aut}(\mathcal K_3)\cong PSL(2,7)\cong GL(3,2).
\]
The present result identifies an (S_4) stabilizer inside that group and its binary lift:
\[
2T\to A_4\triangleleft S_4\hookrightarrow
\operatorname{Aut}(\mathcal K_3).
\]

This is an exact group-theoretic bridge. It does **not** yet construct the Klein quartic as a quotient or compactification of Q6, nor does it identify three nested tori with its genus-three surface. The next topological task is to construct an explicit (S_4)-equivariant action on a Q6-derived cell complex and compute its quotient, branch data, and Euler characteristic. Only then can a genus-three surface claim be made.

## 8. Reproducibility

- Audit: `audits/q6_binary_octahedral_klein_bridge.py`
- Test: `tests/test_q6_binary_octahedral_klein_bridge.py`
- Workflow: `.github/workflows/q6-binary-octahedral-klein-bridge.yml`
- GAP reference: PR #1504 and archived matrix `research/q6_representation_audit/scripts/Q6_REP_001_intertwiner_P.g`

Run:
```bash
python audits/q6_binary_octahedral_klein_bridge.py
python -m pytest -q tests/test_q6_binary_octahedral_klein_bridge.py
```
