# GEOM-BB-27 — Q8 factor set along Q6 square boundaries

**Parent:** GEOM-BB-26 / PR #2031.  
**Branch:** `research/q6-q8-factor-set-square-transgression-v01`.  
**Scope:** express the Q6 central face discrepancy as the ordered product of the Q8-to-V4 extension factor set evaluated along the four projected edge labels.

## 1. Group extension cocycle

Fix the normalized section
`s_0(0)=1, s_0(i)=i, s_0(j)=j, s_0(k)=k`.
Its factor set is
`alpha(a,b)=s_0(a)s_0(b)s_0(a+b)^(-1) in {+1,-1}`,
where V4 is written additively as `F2^2` (the code labels 0,1,2,3 and uses XOR).

The audit verifies the normalized 2-cocycle identity on all 64 triples and the standard section-change coboundary law on all 8 normalized sections and 16 pairs.

## 2. Square-boundary evaluation

For an oriented Q6 square `(x;a,b)`, the edge word is
`q1 q2 q3^(-1) q4^(-1)`,
with projected labels `g1,g2,g3,g4` in V4. Since every V4 element has order two, a reversed lift is rewritten as
`s(g)^(-1)=alpha(g,g)^(-1)s(g)`.

Starting with accumulated label 0, multiply the central corrections for reversed edges and the factor-set terms `alpha(g_acc,g_edge)` after each edge. The resulting central sign is exactly
`eta(square)=H_Q8(square) s_0(proj(H_Q8(square)))^(-1)`.

The audit verifies this identity on all 240 squares, including mixed-channel identity faces.

## 3. Section-change law

For another normalized section `s'(g)=lambda(g)s_0(g)`, with `lambda:V4->C2` and `lambda(0)=1`,
`eta_s'(square)=eta_s(square) lambda(proj(H(square)))^(-1)`.

Exact enumeration gives:
- 240 squares;
- 8 normalized sections;
- 1,920 face/section evaluations;
- 96 nonidentity projected holonomies (32 each of i,j,k);
- 384 section-dependent face values.

Thus eta is a genuine section-dependent factor-set evaluation along the square edge word. It is not a canonical section-free face cochain.

## 4. Section-independent cubical obstruction

Although the face cochain eta depends on the chosen section (384 changes across the 1,920 face/section evaluations), its cubical coboundary does not. The audit checks all 8 normalized sections on all 160 geometric cubes:
- `d eta_s = dB`: 1,280 exact checks;
- `d eta_s = d eta_s0`: 1,280 exact checks;
- channel-labelled raw Q8 Bianchi compatibility: 2,560 checks.

Thus the section dependence is confined to the face-level trivialization; the resulting cubical 3-defect is section-independent for this Q6 connection and equals the prescribed central Bianchi obstruction.

## 5. Epistemic boundary

**EXACT_CERTIFICATE (if audit and CI pass):** factor-set cocycle identity; section-change coboundary law; exact factor-set product reproduces eta on all Q6 squares; section-independent cubical coboundary and exact counts above.

**OPEN:** interpreting this as an ordinary pullback in group cohomology, because the projected edge field is not a flat V4 1-cocycle; constructing the full simplicial/2-group cochain map and identifying its cubical 3-defect with the prescribed Bianchi correction; B7 T381 chain-level torsion equivalence.

## 6. Reproduction

```bash
python scripts/audit_q6_q8_factor_set_square_transgression.py
python -m unittest tests.test_q6_q8_factor_set_square_transgression -v
```
