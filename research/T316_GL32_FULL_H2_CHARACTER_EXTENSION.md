# T316 — abstract GL(3,2) extension of the full Q6 second homology

**Status:** EXACT_CHARACTER_RESTRICTION_CERTIFICATE. This is an abstract representation-theoretic extension, not yet a geometric action on the cubical complex.

## 1. Why the earlier obstruction does not rule out an action on all H2

The seven-dimensional S4-sign isotypic subspace cannot itself be preserved by an extending GL(3,2) action with the same scalar-sign restriction. But a larger GL(3,2) action on the full 111-dimensional H2 may move that S4-isotypic subspace into other S4-isotypic constituents. We test this larger possibility by character restriction.

The S4 subgroup is the stabilizer of one nonzero vector in the natural seven-point action of GL(3,2). Its six remaining points are identified with the six Q6 axes labelled by 2-subsets.

## 2. Exact character table data

The conjugacy classes of GL(3,2) have sizes and orders
\[
(1,21,56,42,24,24),\qquad (1,2,3,4,7,7).
\]
The six irreducible complex character degrees are \(1,3,3,6,7,8\). The two degree-three characters are Galois conjugate over \(\mathbb Q(\sqrt{-7})\). Their values on the two order-seven classes are \((-1+\sqrt{-7})/2\) and \((-1-\sqrt{-7})/2\), interchanged between the two rows.

The audit checks exact row orthogonality in \(\mathbb Q(\sqrt{-7})\), the class sizes, and the degree-square sum \(1+9+9+36+49+64=168\).

## 3. Restriction to the Q6 S4 subgroup

The Q6 H2 character on the five S4 classes is
\[
\chi_{H_2}|_{S_4}=(111,-13,3,-13,1)
\]
for classes \(1, (2), (3), (2,2), (4)\).

The following GL(3,2) character is an exact nonnegative integral combination of irreducibles:
\[
\boxed{
\chi_W=4(\chi_3+\overline{\chi_3})+\chi_6+7\chi_7+4\chi_8.
}
\]
On the GL(3,2) classes of orders \(1,2,3,4\), its values are
\[
(111,-13,3,1).
\]
In the point-stabilizer S4, transpositions and double transpositions both map to GL(3,2) involutions, so both receive value \(-13\). Consequently
\[
\chi_W|_{S_4}=(111,-13,3,-13,1)=\chi_{H_2}|_{S_4}.
\]

The restriction characters are equal. By semisimplicity, the complexified Q6 H2 module is isomorphic, as an S4-module, to the restriction of W. The rational character table of PSL(3,2) has Schur index one; the pair \(\chi_3+\overline{\chi_3}\) is realized over Q by restriction of scalars from Q(\(\sqrt{-7}\)). Thus W has a rational form, and an abstract Q-linear GL(3,2) action on H2 can be transported across an S4-module isomorphism.

This extension exists abstractly, but the transport is not canonical: the character calculation does not produce GL(3,2) operators on the original cubical chains.

## 4. Where the seven sign copies sit

The degree-seven irreducible character restricts to the point-stabilizer S4 with sign multiplicity
\[
\frac{1}{24}\left(7+6+8-3+6\right)=1.
\]
The full extension contains seven copies of this degree-seven GL(3,2) irreducible. Hence each copy contributes exactly one S4-sign line, accounting for all seven sign copies in H2.

This is a sharper explanation of the number seven:
- the seven sign lines are one-per-copy inside seven degree-seven GL(3,2) irreducible summands;
- GL(3,2) acts on each full seven-dimensional irreducible, not by permuting the seven sign lines among themselves;
- the seven summands are not canonically labelled by Fano points from this character data;
- the seven-point permutation representation of GL(3,2) is a different module (it decomposes as \(1\oplus6\)).

Thus the Fano group can act abstractly on the full homology representation while the seven sign lines remain a stabilizer-isotypic slice, not a Fano point set.

## 5. Status and next question

**EXACT_CHARACTER_RESTRICTION:** the full Q6 H2 S4 representation admits an abstract GL(3,2) extension.

**NOT YET CONSTRUCTED:** a natural chain-level or cubical-geometric GL(3,2) action.

The next problem is to construct explicit intertwining operators on H2, or prove that no such operators can arise from cubical automorphisms. The latter is a separate question: the full cube automorphism group is \(2^6\rtimes S_6\), whose order does not admit a subgroup of order 168.

## 6. Reproducibility

Run:
- python3 scripts/audits/t316_gl32_full_h2_character_extension.py
- python3 -m unittest discover -s tests -p "test_t316_gl32_full_h2_character_extension.py" -v

Only the Python standard library is used.
