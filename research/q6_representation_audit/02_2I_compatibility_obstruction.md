# Q6–2I compatibility audit: obstruction to direct restriction

**Status: PROVED (group-theoretic obstruction), with the proposed alternative bridge OPEN.**

## 1. The two actions under comparison

The Q6 permutation-module audit in PR #1504 uses the product action
\[
G=GL(3,2)_L\times GL(3,2)_R
\]
on
\[
X=\mathbb F_2^3\times\mathbb F_2^3,\qquad |X|=64.
\]
Since \(|GL(3,2)|=168\),
\[
|G|=168^2=28224.
\]

The binary icosahedral group is
\[
2I\cong SL(2,5),\qquad |2I|=120,
\]
with centre of order 2 and quotient \(A_5\) of order 60.

## 2. Direct subgroup restriction is impossible

By Lagrange's theorem, an embedding \(2I\hookrightarrow G\) would require
\[
120\mid28224,
\]
which is false.

In fact, the obstruction is stronger. The group \(SL(2,5)\) is perfect and its normal subgroups are \(1\), its centre \(C_2\), and the whole group. Thus the image of any homomorphism
\[
\varphi:2I\longrightarrow G
\]
has order 1, 60, or 120. But neither 60 nor 120 divides 28224. Since the image must have order dividing \(|G|\), every such homomorphism is trivial.

Therefore the existing Q6 product action admits **no nontrivial action obtained by restricting it along a homomorphism from \(2I\)**. In particular, the proposed comparison cannot be carried out by treating \(2I\) as a subgroup of \(GL(3,2)_L\times GL(3,2)_R\).

This conclusion concerns the specific product action audited in PR #1504. It does not rule out a different action of another group on Q6, or a bridge that is not a group restriction.

## 3. What the Q6 computation actually establishes

The recorded user-run GAP/MeatAxe calculations in PR #1504 give the composition-factor dimension profile
\[
60=8\cdot3+4\cdot9.
\]
The eight 3-dimensional factors fall into four isomorphism classes, each with multiplicity two. Those four classes were identified by Hom-space comparisons with
\[
T_L,\quad T_L^*,\quad T_R,\quad T_R^*,
\]
the natural and contragredient modules for the two \(GL(3,2)\) factors. The four 9-dimensional factors are pairwise non-isomorphic and were reported absolutely irreducible over \(\mathbb F_2\).

These are composition factors of a module for \(G\), not modules for \(2I\). The dimension list alone does not identify them with any ordinary complex irreducible representation of \(2I\).

## 4. Why the quaternionic character data cannot simply be imported

The ordinary complex irreducible representations of \(2I\) have degrees
\[
1,2,2,3,3,4,4,5,6.
\]
The quaternionic Frobenius–Schur type occurs in degrees
\[
2,2,4,6.
\]

Those Frobenius–Schur indicators concern ordinary complex representations. They do not classify the modular representations over \(\mathbb F_2\). Since the characteristic 2 divides \(|2I|=120\), Maschke's semisimplicity theorem does not apply to \(\mathbb F_2[2I]\). A characteristic-2 comparison would require a separate modular representation calculation (for example, MeatAxe modules and Brauer-character data on 2-regular classes).

Consequently, no identification between the Q6 factors of dimensions 3 and 9 and the quaternionic ordinary irreducibles of \(2I\) is claimed.

## 5. A mathematically legitimate alternative: start from the 600-cell action

The 600-cell has 120 vertices, naturally identified with the 120 unit quaternions forming \(2I\). Left multiplication gives a regular action of \(2I\) on those vertices; left and right multiplication together give the familiar binary-icosahedral symmetry structure.

This is a genuine and independent \(2I\)-action, unlike the Q6 product action above. A defensible next programme is:

1. Construct and certify the 120-point permutation action of \(2I\) arising from the 600-cell.
2. Compute its permutation module and relevant invariant/subquotient structure over both \(\mathbb C\) (ordinary characters) and \(\mathbb F_2\) (modular representations).
3. Independently define a candidate correspondence, incidence operator, or spectral map between the 120-point 600-cell data and the 64-point Q6 data.
4. Test whether that map intertwines explicitly specified operators or a common symmetry group. Do not assume a group embedding or an equivariant map in advance.
5. Only if such a map is found, compute its kernel, image, ranks, and induced module structure, and compare those invariants with the Q6 decomposition \(4+60\) and \(3^8+9^4\).

The cardinalities 120 and 64 differ, so any bridge must be a specified construction (for example, a linear map between permutation modules), not a vertex bijection.

## 6. Epistemic ledger

- **PROVED:** \(|G|=28224\), \(|2I|=120\), and no nontrivial homomorphism \(2I\to G\) exists, using the normal-subgroup structure of \(SL(2,5)\) and Lagrange's theorem.
- **EXACT COMPUTATIONAL OBSERVATION (user-run; PR #1504):** Q6 product-action orbit/fixed-space and module calculations, including the reported composition-factor profile \(3^8+9^4\) and the identification of the four 3-dimensional types.
- **KNOWN GROUP ACTION:** \(2I\) acts regularly on its 120 elements, identified with the 600-cell vertices by unit-quaternion multiplication.
- **OPEN:** any nontrivial correspondence or intertwiner between the 600-cell module and the Q6 module; any modular-character comparison that could make the relationship precise.
- **NOT CLAIMED:** that Q6 is generated by the 600-cell, that the 2I quaternionic irreducibles occur as Q6 constituents, or that the 120-point and 64-point actions are equivalent.

## 7. Reproducibility boundary

The Q6 observations above are recorded in PR #1504 as user-run GAP/MeatAxe results. This note is a mathematical compatibility audit, not a claim that the GAP session was rerun here. A pinned standalone replay (GAP version, exact external `reps` source revision/checksum, and archived input/output) remains a separate reproducibility task.
