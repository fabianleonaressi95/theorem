# Q6 Cartan: representative 2+2 versus Palatini link-generator matrix

## Scope

The audit in `audits/rgs_q6_cubical_cartan_2_2_link_generator_matrix.py`
compares the current holonomy-only cubical 2+2 pairing with the curvature
sector of the implemented Q6 Palatini link action.

It samples 24 canonical links: four base Hamming-weight patterns (0, 1, 2,
and 5) in each of the six coordinate directions. All six real generators
of `sl(2,C)` are tested for each link, giving 144 directional comparisons.
For each varied link, the derivative is restricted to its ten incident
four-cells. The 2+2 face-log cochain is restricted to the upper complementary
faces actually consumed by those cells.

The derivatives are exact forward directional derivatives of the
implemented 80-term logarithm polynomial, up to floating-point arithmetic.
This is not an exhaustive 192 x 6 covector comparison and does not establish
a continuum limit.

## CI result

Workflow run #65 completed successfully:
https://github.com/fabianleonaressi95/theorem/actions/runs/47159679684

| Base Hamming weight | Cases | Nonzero 2+2 pairings (>|1e-12|) | Nonzero curvature-sector gaps (>|1e-12|) | Maximum absolute pairing | Maximum absolute gap |
|---:|---:|---:|---:|---:|---:|
| 0 | 36 | 0 | 36 | 0 | 2.0194506022 |
| 1 | 36 | 0 | 36 | 0 | 1.5016401179 |
| 2 | 36 | 36 | 36 | 12.0013883168 | 10.9955691698 |
| 5 | 36 | 36 | 36 | 15.9959263339 | 13.9785872435 |
| **Total** | **144** | **72** | **144** | **15.9959263339** | **13.9785872435** |

Across all cases:
- maximum absolute Palatini curvature-sector derivative: 3.0338864227;
- maximum absolute difference (Palatini curvature sector minus current 2+2 pairing): 13.9785872435;
- all 144 curvature-sector gaps are nonzero at the stated threshold.

## Interpretation

1. The zero pairing in the earlier origin-link example is not an isolated
   generator accident: all 36 sampled cases at base weights 0 and 1 have
   zero current 2+2 pairing while their Palatini curvature-sector
   derivatives are nonzero.
2. The current 2+2 pairing does become nonzero for all sampled cases at
   weights 2 and 5. Thus it is not universally zero.
3. Nevertheless, it does not equal the Palatini curvature sector in any of
   the 144 tested cases. The discrepancies are not explained merely by
   adding the Palatini coframe-transport sector: the comparison is against
   the curvature sector alone.
4. The strong dependence on base Hamming weight is consistent with a
   support/orientation bias in the current Alexander–Whitney-type choice:
   it pairs a lower-face coframe bivector with one upper complementary
   face-log variation. The Palatini implementation instead uses a four-face
   average, transports every contribution to the cell base, and
   differentiates those transports.

The last point is a structural diagnosis suggested by the implementation
and the measured pattern, not yet a proof that this is the unique cause.
The next mathematical task is to isolate the three choices independently:
(i) lower/upper face placement, (ii) single-face versus four-face curvature
averaging, and (iii) face-cochain Whitney bivector versus the wedge of
cell-averaged coframes. A covariant Stokes/cochain-map identity must not be
claimed until those comparisons are derived and tested.

## Epistemic status

- **Verified by CI:** the 144-case diagnostic executes; structural coverage
  tests pass; the full workflow passes.
- **Numerical result:** the table above is from the CI-emitted JSON report
  for the configured non-flat background links and edge coframes.
- **Not established:** universal failure of all cubical 2+2 pairings,
  correctness of a modified pairing, equality with a discrete covariant
  Stokes theorem, convergence, or continuum Palatini/Einstein–Cartan
  equivalence.
