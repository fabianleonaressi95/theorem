# GEOM-BB-26 — Q8 face discrepancy and Q6 cubical Bianchi comparison

**Parent:** GEOM-BB-25 / PR #2029.  
**Branch:** `research/q6-extension-cubical-transgression-v01`.  
**Scope:** define a central face discrepancy from the Q8-valued plaquette holonomy, compare its cubical coboundary with the Q8 Bianchi defect, and solve the residual cochain difference.

## 1. Algebraic input and limitation

The Fano local extension restricts to
`1 -> C2 -> Q8 -> V4 -> 1`,
whose group-extension class is nonzero in `H^2(BV4; C2)`.

For the Q6 connection, choose the section `s(1)=1, s(i)=i, s(j)=j, s(k)=k`. For each oriented square, let `H(square)` be its Q8 face holonomy and `p(H(square))` its projection to V4. Define
`eta(square) = H(square) * s(p(H(square)))^(-1)`.

This is a central face discrepancy. It is **not yet proved** to be the pullback/transgression of the group-extension factor set. In particular, we must check whether the projected face holonomies actually visit nonidentity elements of V4. If they are all identity, section-independence is vacuous for this connection and eta reduces to the central face holonomy itself.

The exact face formula in GEOM-BB-20 implies every Q8 plaquette holonomy is central: within a channel, the only nontrivial face commutators are commutators of distinct quaternion units, and these equal -1; mixed-channel faces are identity. Thus every projected face holonomy in V4 is the identity. The audit nevertheless exhausts all eight normalized set-theoretic sections on all 240 squares (1,920 evaluations), and asserts zero nonidentity projections and zero section-dependent discrepancies. This proves section-independence for this connection, but it is **vacuous**: the section is only evaluated at the identity element. Consequently eta is just the central Q8 plaquette holonomy, not a sampled value of the nontrivial Q8 -> V4 extension factor set. The audit makes no ordinary classifying-map pullback claim and does not identify the group H2 class with a cubical cohomology class.

## 2. Cubical obstruction comparison

The audit is designed to check:
- all 160 geometric Q6 cubes;
- both channel-labelled Q8 Bianchi products, 320 checks total;
- the central 3-defect and the cubical coboundary of the prescribed plaquette correction B;
- the identity `d eta = d B` on all 160 cubes.

The known correction is
`B_01(x)=(-1)^(x_2)` and `B_34(x)=(-1)^(x_5)`.

## 3. Exact cochain comparison

Over `F2`, solve the 240 edge-to-square equations for a 1-cochain A:
`eta * B^(-1) = dA`.

The cubical edge-to-square coboundary matrix has rank 129. The audit uses deterministic exact elimination and checks every face equation. If successful, the conclusion is a cochain-level equivalence between two face trivializations of the same cubical 3-defect. It is **not** an equality of H2 classes, since eta and B need not be cocycles. The section-exhaustion result is recorded separately and does not establish a transgression of the group-extension factor set; indeed, the trivial projected face holonomies show that the present connection does not probe the nonidentity part of that extension.

## 4. Epistemic ledger

| Claim | Status |
|---|---|
| Fano extension restricts to the nontrivial Q8 -> V4 extension | **EXACT_CERTIFICATE** (GEOM-BB-25) |
| eta is central for the specified Q6 connection | **TO BE CONFIRMED BY CI** |
| d eta and d B give the same cubical 3-defect | **TO BE CONFIRMED BY CI** |
| eta B^(-1) = dA on all 240 faces | **TO BE CONFIRMED BY CI** |
| eta is a genuine extension-class transgression | **OPEN** |
| section-independence beyond the chosen connection | **OPEN** |
| B7 T381 chain-level torsion equivalence | **OPEN** |

## 5. Reproduction

```bash
python scripts/audit_q6_extension_cubical_transgression.py
python -m unittest tests.test_q6_extension_cubical_transgression -v
```
