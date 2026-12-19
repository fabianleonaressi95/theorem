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


## Intrinsic FEEC M1 restriction (new)

The previous raw-edge Gram is now complemented by the intrinsic square-stratum FEEC edge mass. It is assembled on the 240 unit square faces of the Q6 2-skeleton, using the same lowest-order tensor-product Nedelec local Gram as `scripts/audit_q6_feec_mass_isometry.py`:
each local directional edge block has diagonal 1/3 and same-direction off-diagonal 1/6, with orientation-signed global assembly. This is the finite-level intrinsic stratified metric already used by the repository's FEEC mass-isometry audit; it is not an ambient smooth six-dimensional Hodge star.

For the 192-edge global matrix:
- shape 192×192; minimum eigenvalue 5/6 = 0.8333333333 (positive definite);
- the oriented Q6 antipodal pullback preserves the mass exactly in this ordering (maximum congruence defect 0);
- on either 60-edge interface half separately, the principal block is exactly (5/3) I_60. Therefore the normalized A/B cross-block singular values on each individual side are unchanged from the raw-edge calculation;
- the full 120-edge interface block is not block diagonal: its lower/upper cross block has 180 nonzero entries, each of magnitude 1/6.

The FEEC-M1 normalized A/B cross-block singular values are:
| Restriction | Singular values | Frobenius norm |
|---|---:|---:|
| Both interface halves | 0.333392, 0.170274, 0.070724 | 0.380979 |
| Lower interface | 0.309347, 0.194202, 0.017612 | 0.365678 |
| Upper interface | 0.389068, 0.351656, 0.140311 | 0.542884 |

Thus the combined-interface metric changes the joint comparison through FEEC coupling across the equator, while each side's restricted metric is a scalar multiple of the Euclidean metric. This explains why the side-specific normalized singular values remain unchanged. The exact antipodal invariance belongs to the abstract Q6 mass matrix; it does not repair the separate failure of the archived RGS embedding/modes to intertwine with the abstract Q6 antipode.

Epistemic status: **NUMERIC_ARCHIVE_CONDITIONAL_FEEC_M1** for the archive-derived Gram blocks; **EXACT_FINITE_ASSEMBLY** for the stated local-mass assembly and its Q6 antipodal congruence check. Physical polarization remains **OPEN**.

## CI verification and archive boundary

GitHub Actions run [50483454445](https://github.com/fabianleonaressi95/theorem/actions/runs/50483454445),
run number 51, completed successfully on 2026-12-19.

- Archive-independent Q6 equator/FEEC regression tests: **5 passed**.
- QAT regression suite: **32 passed**.
- QAT phase-response, robustness, response-operator, cap-coherence,
  cap-groundstate, and throat-sign-reversal scripts: **all completed**.
- Audit artifacts uploaded successfully.

**Important limitation:** this workflow did not execute the archive-dependent
`audit(rgs_bundle, a13_bundle)` calculation. The script requires two external
ZIP inputs (`--rgs-bundle` and `--a13-bundle`), which are not staged by this
workflow. Therefore the stored archive hashes, 188D transport ranks, raw Gram
blocks, FEEC Gram diagnostics, and 0.996039 / 0.932897 leakage figures remain
**NUMERIC_ARCHIVE_CONDITIONAL**, not independently reproduced by this CI run.

The exact Q6 equator counts, 60+60 interface partition, antipodal edge
permutation, and side swap are covered by the passing archive-independent
tests. The interpretation of the transported triplets as physical
polarizations remains **OPEN**.
