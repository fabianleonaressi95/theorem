# T318 — Explicit rational 6D modules of GL(3,2)

## Why there are two different rational 6D constituents

The T316 character extension is
\[
4(\chi_3+\overline{\chi_3})+\chi_6+7\chi_7+4\chi_8.
\]
There are two inequivalent rational representations of dimension six in this expression:
- \(\chi_6=(6,2,0,0,-1,-1)\), absolutely irreducible over \(\mathbb Q\);
- \(\chi_3+\overline{\chi_3}=(6,-2,0,2,-1,-1)\), the rational form of a Galois-conjugate pair of complex 3D irreducibles.

T318 constructs both explicitly. This distinction matters: the 111D decomposition contains one copy of the first and four copies of the second.

The class order is \((1,2,3,4,7,7)\), and the class sizes are \((1,21,56,42,24,24)\).

## A. The absolutely irreducible 6D module

Let \(G=GL(3,2)\) act on the seven nonzero vectors of \(\mathbb F_2^3\). The permutation module \(\mathbb Q^7\) splits as
\[
\mathbb Q^7=\mathbb Q\mathbf 1\oplus W_6,
\qquad
W_6=\ker(\text{augmentation}).
\]
In the integral basis \(e_2-e_1,\ldots,e_7-e_1\), the action gives explicit integral \(6\times6\) matrices.

The exact character is
\[
\chi_6=(6,2,0,0,-1,-1).
\]
Its norm is
\[
\frac{36+21\cdot4+24+24}{168}=1,
\]
so this is absolutely irreducible over \(\mathbb Q\).

## B. The rational form of the 3D Galois pair

Choose a subgroup \(C_3\leq G\). Its left-coset action has degree 56:
\[
\mathbb Q[G/C_3].
\]
The sum of the two degree-three Galois-conjugate characters is
\[
\chi_{3+\bar3}=(6,-2,0,2,-1,-1).
\]
The corresponding rational central idempotent acts on the 56D coset module as
\[
P=\frac1{56}\sum_{g\in G}\chi_{3+\bar3}(g)\,\rho_{\rm coset}(g).
\]
Writing \(M=56P\), the audit verifies exactly
\[
M^2=56M,\qquad \operatorname{rank}_{\mathbb Q}M=6.
\]
A rational basis of \(\operatorname{im}P\) is extracted from six independent columns. Restricting the coset action to this image yields explicit rational \(6\times6\) matrices.

The character is exactly \(\chi_{3+\bar3}\). The module is irreducible over \(\mathbb Q\), while its complexification splits as the two conjugate 3D irreducibles.

## C. Exact verification

The standard-library audit:
- enumerates all 168 elements of \(GL(3,2)\);
- verifies the six conjugacy classes and their sizes;
- constructs the natural augmentation 6D representation;
- constructs the 56-coset permutation representation and its central projector;
- checks \(M^2=56M\) and projector rank six over \(\mathbb Q\);
- extracts the second rational 6D representation;
- checks the representation law for all \(168^2\) ordered pairs in each module;
- verifies both characters and their inequivalence.

## D. Scope

**EXACT_RATIONAL_MODULES:** both distinct 6D rational constituents in the T316 character extension now have explicit matrices.

**STILL OPEN:** assembling the 111D direct sum in one fixed basis and constructing an explicit intertwiner from that model to the original cubical \(H_2(Q_6;\mathbb Q)\) basis. This audit does not claim a chain-level or cubical-geometric \(GL(3,2)\) action.

## Reproduction

```sh
python3 scripts/audits/t318_explicit_gl32_six_dimensional_modules.py
```

Only the Python standard library is used; no Lean.
