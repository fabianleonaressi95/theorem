# GEOM-NARESSI-32 — Obstruction to canonical Fano-to-B-cube orientation soldering

## 1. Question

GEOM-NARESSI-31 constructs the local cubical density
\[
\Omega_{31}(a,b)=\chi_0(a)\chi_1(a)\chi_2(a),\qquad \chi_i(a)=2a_i-1,
\]
as a top-degree object relative to an ordered frame of the B-cube. GEOM-NARESSI-19/20 construct the Fano-to-A-coframe orientation line from a marked Fano flag. The missing claim is an equivariant identification of these two lines.

The distinction between the A and B coordinate blocks matters. The unmarked product cube
\[
Q_6=Q_3^A\square Q_3^B
\]
has independent coordinate-permutation symmetries
\[
G=S_3^A\times S_3^B.
\]
The marked Fano flag supplies the selected \(S_3^A\) action on the three A-coframe axes. It does not, by itself, identify that group with the independent \(S_3^B\) acting on the ordered B-cube frame.

## 2. The two orientation characters

Let \(\mathfrak o_F\) denote the Fano/coframe orientation line. Under the selected A-axis permutation group it carries the sign character:
\[
(\sigma,\tau)\cdot v=\operatorname{sgn}(\sigma)v,
\qquad (\sigma,\tau)\in S_3^A\times S_3^B.
\]
The B-cube determinant line \(\det(B)\) carries
\[
(\sigma,\tau)\cdot w=\operatorname{sgn}(\tau)w.
\]

An equivariant linear map \(T:\mathfrak o_F\to\det(B)\) must satisfy
\[
\operatorname{sgn}(\sigma)T
=\operatorname{sgn}(\tau)T
\]
for every pair \((\sigma,\tau)\). Taking a transposition in A and the identity in B forces \(T=-T\), hence \(T=0\). Equivalently, taking the identity in A and a transposition in B gives the same contradiction.

Therefore
\[
\boxed{\operatorname{Hom}_{S_3^A\times S_3^B}
(\mathfrak o_F,\det(B))=0.}
\]
This is an exact representation-theoretic obstruction to a nonzero canonical soldering under the full independent product symmetry.

## 3. What changes after a diagonal marking

If extra geometric data identifies the two permutation groups and restricts the symmetry to
\[
S_3^{\mathrm{diag}}=\{(\sigma,\sigma):\sigma\in S_3\},
\]
then the two characters agree:
\[
\operatorname{sgn}(\sigma)=\operatorname{sgn}(\sigma).
\]
Consequently
\[
\dim\operatorname{Hom}_{S_3^{\mathrm{diag}}}
(\mathfrak o_F,\det(B))=1.
\]
The soldering is then unique up to a nonzero scalar; after metric normalization, a residual sign remains until an orientation is chosen.

This is not a construction of the diagonal marking. It states exactly what additional datum would make the line map possible.

## 4. A second issue in the cochain formula

The cochains in GEOM-NARESSI-19/20 are
\[
c_i((a,b),(a,b+e_j))=\chi_i(a)
\quad\text{for every }j=0,1,2.
\]
The index \(i\) labels an A-coframe channel, while \(j\) ranges over all B-edge directions. There is no one-to-one pairing \(i\leftrightarrow j\) in this definition. Thus the formula does define three B-fibre cochains and the local product in GEOM-NARESSI-31, but it does not itself construct an A-to-B frame isomorphism.

In particular, the fact that the cup evaluation is \(\chi_0\chi_1\chi_2\) does not remove the independent \(S_3^A\times S_3^B\) freedom. The B top-cell orientation is a determinant-line datum; the A-channel labels alone do not select it.

## 5. Exact finite audit

Run:

    python scripts/audit_naressi_32_fano_b_cube_orientation_obstruction.py

The audit enumerates all 36 elements of \(S_3^A\times S_3^B\), checks the two determinant characters, exhibits the two generator-level sign mismatches, and checks that the characters coincide on all six elements of the diagonal subgroup. It certifies the dimensions 0 and 1 of the respective intertwiner spaces for these one-dimensional real representations.

## 6. Epistemic status

- **PROVED / EXACT_CERTIFICATE:** no nonzero equivariant line soldering exists under the independent product group \(S_3^A\times S_3^B\).
- **PROVED / EXACT_CERTIFICATE:** after restriction to a specified diagonal \(S_3\), the line-intertwiner space is one-dimensional.
- **CONDITIONAL:** a diagonal marking plus an orientation/metric normalization permits a Fano-to-B-cube line identification.
- **OPEN:** whether the physical binocular baseline, a strengthened Fano flag, or the full Spin/BBGN transport canonically supplies that diagonal marking and residual orientation.
- **NOT CLAIMED:** that GEOM-NARESSI-31 is already an unmarked Fano pseudoscalar, or that its cup density defines a global cohomology class without a complete cubical cochain/cup-product construction.

## 7. Consequence for the next construction

The next task is not to choose a convenient permutation matrix. It is to derive the diagonal reduction geometrically from the binocular baseline or an equivalent transport datum. If no such datum is available, the correct object remains the pair of orientation lines \(\mathfrak o_F\) and \(\det(B)\), with no canonical identification between them.
