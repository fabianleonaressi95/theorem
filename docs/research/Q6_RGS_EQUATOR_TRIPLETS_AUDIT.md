# Q6 equator × RGS anisotropic triplets

## Question

Do the two archived three-dimensional RGS sectors remain distinct on the Q6 equatorial interface, and does the combinatorial Q6 antipode act as a symmetry of their transported edge-cochain span?

## Data and map

The audit uses \`188D_FINAL_BUNDLE.zip\` and \`A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip\`. SHA-256 digests are recorded in the JSON report. The six tangent modes are transported to the 192 oriented Q6 edges by the archived nodal displacement map and the straight-edge trapezoidal line integral

\[
Y_e=\frac12(u_i+u_j)\cdot(X_j-X_i).
\]

The edge ordering and vertex-state ordering are taken from the A13 bundle. The archive comparison checks that the two \`K0\` arrays agree and that \`J=[J_A|J_B]\`.

## Exact combinatorics

The Q6 Hamming-weight levels have counts \`1, 6, 15, 20, 15, 6, 1\`. Thus the equator \`|v|=3\` has 20 vertices, with 22 vertices on each side. Exactly 60 Q6 edges join the equator to the lower hemisphere and 60 to the upper hemisphere; there are no Q6 edges internal to the equator. The bitwise-complement antipode induces a bijection on edges, reverses all 192 stored edge orientations (the archive orders each edge by increasing vertex index), and swaps the two 60-edge interface sets.

## Archive-conditional numerical result

The line-integral map has ranks \`rank(A)=3\`, \`rank(B)=3\`, and \`rank([A B])=6\` on all 192 edges and on each of the 60-edge interface halves. Restricting the *raw Euclidean edge-cochain Gram* to the interface gives normalized cross-block singular values:

| Restriction | Singular values of normalized A/B cross block | Frobenius norm |
|---|---:|---:|
| Both interface halves (120 edges) | 0.319373, 0.175639, 0.055967 | 0.368755 |
| Lower interface (60 edges) | 0.309347, 0.194202, 0.017612 | 0.365678 |
| Upper interface (60 edges) | 0.389068, 0.351656, 0.140311 | 0.542884 |

The two sectors therefore remain rank-three after restriction, but they are not orthogonal in this raw edge metric; the upper-side normalized cross coupling is larger in this particular archived embedding.

## Antipodal compatibility warning

Applying the exact oriented-edge pullback induced by the bitwise-complement Q6 map, the transported six-dimensional span has relative least-squares leakage \`0.996039\` (raw Euclidean edge norm). The archived coordinate embedding also fails the naive central-inversion relation \`X(anti(v))=-X(v)\` with relative residual \`0.932897\`. These are not evidence of a physical asymmetry; they show that the archived geometric realization and the abstract Q6 antipode have not been supplied with a verified intertwiner. Do not identify this Q6 involution with PSU Anti-Twin without that missing map.

## Metric limitation

The reported 3×3 blocks are computed with the unweighted Euclidean inner product on the selected edge-cochain rows. They are **not** the assembled FEEC \`M1\` metric. Therefore they are a preliminary restriction diagnostic, not a Hodge-energy calculation, shear tensor, or polarization observable. The next mathematical step is to assemble/restrict the consistent \`M1\` metric on the same interface and repeat the block and equivariance tests.

## Epistemic status

- **EXACT_COMBINATORIAL:** Q6 weight partition, interface edge counts, antipodal edge permutation and side swap.
- **NUMERIC_ARCHIVE_CONDITIONAL:** 188D-to-edge rank preservation, raw restricted Gram blocks, and antipodal leakage for the supplied archive pair.
- **OPEN:** FEEC-\`M1\` equatorial restriction; a verified geometric/Anti-Twin intertwiner; interpretation of A/B as physical polarizations.

## Reproduction

\`\`\`bash
pytest -q tests/test_audit_rgs_q6_equator_triplets.py
python scripts/audit_rgs_q6_equator_triplets.py \\
  --rgs-bundle 188D_FINAL_BUNDLE.zip \\
  --a13-bundle A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip \\
  --output Q6_RGS_EQUATOR_TRIPLETS_AUDIT.json
\`\`\`

The unit tests use no external archives. The archive-level numerical audit requires the two original ZIP files and does not fabricate fallback data.
