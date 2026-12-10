# T245 — Exact representation decomposition of the Q6 anisotropic orbit hulls

**Date:** 2026-12-10  
**Status:** MIXED — exact full-rank certificates for five orbit hulls; the joint corrected-edge orbit hull remains OPEN in the interval [95,96].

## 1. Why the six-dimensional seed is not a representation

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
Thus none of these nonzero seed spaces is \(G\)-invariant. A restricted representation \(G\to GL(Y_{AB})\) is not induced by the ambient action. The alternatives \(3\oplus3\) and \(5\oplus1\) are **not meaningful decompositions of this six-dimensional seed space under \(G\)**.

## 2. Orbit hull and the regular-module criterion

For a seed frame \(F\) of dimension \(d\), define
\[
\mathcal H_G(F)=\operatorname{span}\{\rho(g)F:g\in G\}.
\]
Because the seed stabilizer is trivial, its 16 orbit subspaces are distinct. If their sum is direct, then
\[
\dim\mathcal H_G(F)=16d
\]
and the induced representation is \(d\) copies of the regular representation of \(G\). Indeed, choosing a basis of \(F\) and transporting it by each group element gives \(d\) free regular orbits of basis vectors.

For \(G=D_8\times C_2\), the regular representation contains each of the eight one-dimensional irreducibles once and each of the two two-dimensional irreducibles twice. Therefore \(d\) copies have multiplicities \(d\) and \(2d\), respectively. This gives the irreducible decomposition without constructing large rational coordinate matrices.

## 3. Exact rank certificates from modular minors

For an integer matrix \(A\), a nonzero \(k\times k\) minor modulo a prime \(p\) is also a nonzero integer minor. Hence
\[
\operatorname{rank}_{\mathbb Q}(A)\ge k.
\]
If \(k\) equals the number of columns, this proves full column rank exactly. If modular rank is smaller than the number of columns, it supplies only a lower bound; the rational rank must not be asserted without a separate upper-bound certificate.

The audit computes the orbit matrix
\[
\mathcal O(F)=[\,\rho(g_1)F\mid\cdots\mid\rho(g_{16})F\,]
\]
and stores pivot rows, pivot columns and a nonzero minor determinant modulo the selected prime whenever full column rank is certified. Eight prime checks are recorded; a deficient modular rank is left OPEN.

## 4. Archive replay results

The two archive hashes match the prior exact stabilizer certificate:
- 188D_FINAL_BUNDLE.zip: a2660035925a63e04e63ba2ccf15496fb2ef76be75dd3ad9c814977324b76aa2
- A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip: 7ca0cdfeadbe1d693d4f776a5e22d957630b206b842f4b822f3afb578c488922

Using the corrected nodal-to-edge map \(B_1\), the modular-minor replay gives:

| Orbit hull | Matrix size | Modular rank lower bound | Exact conclusion |
|---|---:|---:|---|
| A nodal | \(192\times48\) | 48 | EXACT rank 48 |
| B nodal | \(192\times48\) | 48 | EXACT rank 48 |
| A⊕B nodal | \(192\times96\) | 96 | EXACT rank 96 |
| A corrected edge | \(192\times48\) | 48 | EXACT rank 48 |
| B corrected edge | \(192\times48\) | 48 | EXACT rank 48 |
| A⊕B corrected edge | \(192\times96\) | 95 | OPEN: rank is 95 or 96 |

For the first five matrices, the pivot minor is nonzero modulo \(p=1{,}000{,}003\), proving full column rank over \(\mathbb Q\). The joint corrected-edge matrix has rank 95 modulo each of the eight checked primes. This proves only
\[
95\le \dim\mathcal H_G(Y_{AB})\le96.
\]
Since the separate A and B edge orbit hulls each have dimension 48, their intersection has dimension either zero or one. No exact claim is made about that intersection yet.

## 5. Representation conclusions

The exact full-rank results imply:
- A nodal orbit hull is three copies of the regular representation.
- B nodal orbit hull is three copies of the regular representation.
- Their joint nodal orbit hull is six copies of the regular representation; the A and B nodal orbit hulls form a direct sum.
- A corrected-edge orbit hull is three copies of the regular representation.
- B corrected-edge orbit hull is three copies of the regular representation.
- The joint corrected-edge orbit hull is not yet decomposed: its dimension bracket [95,96] is insufficient to determine its irreducible multiplicities.

Thus the group-theoretic result is not \(3\oplus3\) or \(5\oplus1\) on the original six seed directions. Instead, the nodal joint orbit hull is \(6\) times the regular \(16\)-dimensional representation. The corrected-edge joint case has a one-dimensional unresolved rank gap.

## 6. Reproducibility

Run:
\`\`\`bash
python scripts/audits/q6_t245_orbit_representation.py \\
  --rgs-bundle 188D_FINAL_BUNDLE.zip \\
  --a13-bundle A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip \\
  --output reports/Q6_T245_ORBIT_REPRESENTATION_2026-12-10.json
\`\`\`

The report is generated from the exact hash-identified input bundles. The implementation uses integer arithmetic modulo known primes; a full-column-rank minor is an exact rational certificate. The unresolved joint corrected-edge rank is explicitly retained as OPEN.
