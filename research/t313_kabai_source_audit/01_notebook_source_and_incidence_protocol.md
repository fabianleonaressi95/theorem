# T313 — Kabai eight-circle notebook source audit

**Status:** SOURCE-BLOCKED / IMPLEMENTATION PREPARED. The public Wolfram Community post and its four attached renderings are accessible, but the linked Wolfram Cloud notebook does not expose readable notebook source through the available public interface. No equations have been reverse-engineered from pixels, and no equivalence claim is made.

## 1. Primary source record

Sándor Kabai, “Eight circles of the sphere,” Wolfram Community, 20 September 2023:

- Discussion: https://community.wolfram.com/t/eight-circles-of-the-sphere/22848
- Linked Wolfram Cloud notebook: https://www.wolframcloud.com/obj/c9fd2b1f-6e82-4045-a4cb-d76873860326
- The discussion exposes four attached renderings (e2, e3, e5, e6). They are visual evidence of the construction, not a coordinate or incidence certificate.
- The Cloud document resolves to a page with no readable lines/source in the current retrieval path.

A discussion reply distinguishes the displayed circles from great circles. Accordingly, T313 must not silently model them as great circles; the actual plane-section equations and labels must be extracted from the notebook.

## 2. Why T313 follows T312

T312 (PR #1717) exhaustively tested all C(24,8) = 735,471 eight-element subsets of the 24 Jessen sections and found zero subsets whose induced intersection graph is K_{2,2,2,2}. This is a result against the explicit T308 rational candidate, not against Kabai's original notebook.

Therefore cross-ratios or Möbius tests on a guessed T308 reconstruction would answer the wrong question. T313 first requires the source equations from Kabai's notebook.

## 3. Exact intake format

The audit utility scripts/audits/t313_kabai_circle_incidence.py accepts a JSON transcription of the notebook's sphere and plane sections:

    {
      "sphere_radius_sq": "3",
      "sections": [
        {"id": "C1", "normal": ["1", "1", "1"], "offset": "1"},
        {"id": "C2", "normal": ["1", "1", "1"], "offset": "-1"}
      ]
    }

All numeric values are rational strings accepted by Python's fractions.Fraction (for example "3/2", "-1", or "0"). Each section represents the plane normal · x = offset intersected with the common sphere |x|^2 = sphere_radius_sq.

This representation is suitable only if the notebook confirms that each displayed curve is a plane section of one common sphere. If the notebook uses another parametrization or non-planar curves, preserve that source model and extend the intake format rather than forcing it into this one.

## 4. Exact pair-incidence test

For planes n·x=d and m·x=e with nonparallel normals, the minimum-norm point on their intersection line has squared norm

    q = (d^2 ||m||^2 - 2 d e (n·m) + e^2 ||n||^2)
        / (||n||^2 ||m||^2 - (n·m)^2).

For sphere radius squared R2:

- q < R2: the two circle sections meet in two points;
- q = R2: they are tangent;
- q > R2: they are disjoint.

Parallel planes are handled separately: distinct parallel planes are disjoint; coincident planes are reported as coincident, not as a pairwise intersection. All comparisons use exact rational arithmetic.

The script outputs a labelled intersection graph using only the two-point-intersection relation, along with tangent, disjoint, and coincident pairs. This is the first invariant to compare with the T308 candidate.

## 5. Source extraction protocol

Before running the audit on Kabai data:

1. Obtain the actual Wolfram notebook (.nb) from its owner or an export/download route that preserves the notebook expression.
2. Preserve an untouched copy and record its SHA-256 digest, retrieval date, and source URL.
3. Export the notebook's input cells to plain text / Wolfram Language (.wl) without evaluating or simplifying away definitions.
4. Identify the sphere equation and the exact definitions of all eight curves. Record each curve's label, normal vector, offset, and any transformations used to generate it.
5. Check that all eight curves are plane sections of the same sphere. If not, stop this plane-section audit and document the actual curve type.
6. Transcribe the rational/algebraic coefficients into the JSON intake format. Do not decimalize exact values.
7. Run the incidence utility, inspect all pair classifications, and compare the resulting graph with the T308 candidate.
8. Only after incidence is established, investigate intersection coordinates, cross-ratios, Möbius maps, and S4-equivariance.

## 6. Epistemic status

| Claim | Status |
|---|---|
| Kabai published “Eight circles of the sphere” on 20 September 2023 | SOURCE-VERIFIED |
| The public post links a Wolfram Cloud notebook and four renderings | SOURCE-VERIFIED |
| Exact notebook equations and curve labels have been extracted | OPEN |
| The eight curves are all plane sections of one common sphere | OPEN |
| T308 equations yield the candidate graph K_{2,2,2,2} | EXACT_CERTIFICATE (T308 model only) |
| T312 found zero Jessen 8-subsets with that induced graph | EXACT_RESULT (T312) |
| Kabai notebook graph equals the T308 candidate graph | OPEN |
| Möbius/projective equivalence or S4-equivariance | OPEN |

## 7. Reproducibility

The utility is standard-library-only and performs exact rational comparisons. Its --self-test checks the T308 candidate model and is deliberately labelled as a test of that model only. No T313 run on Kabai's actual construction is claimed until the source notebook is obtained and transcribed.
