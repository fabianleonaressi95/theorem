# GEOM-BB-25 — Fano (2O) obstruction versus Q8 cubical correction

**Parent:** GEOM-BB-24 / PR #2027.  
**Branch:** `research/q6-fano-q8-obstruction-comparison-v01`.  
**Scope:** compare the restriction of the binary-octahedral extension to the Fano (V_4) with the Q8 lift and its Q6 plaquette correction (B).

## 1. Restrict the Fano binary extension

The local Fano stabilizer is (S_4). Its normal Klein subgroup (V_4) consists of the identity and the three double transpositions. The audit computes the preimage of this (V_4) under (2O\to S_4) and verifies exactly that it is the quaternion subgroup (Q_8):
\[
1\longrightarrow C_2\longrightarrow Q_8\longrightarrow V_4\longrightarrow1.
\]
This is not just an order count: the eight-element preimage is compared element-by-element with the exact Hamilton (Q_8) embedded in (2O).

## 2. The extension class is nontrivial

Choose a set-theoretic section (s:V_4\to Q_8). Its factor set
\[
f(a,b)=s(a)s(b)s(ab)^{-1}\in\{\pm1\}
\]
is checked on all 64 pairs and satisfies the 2-cocycle identity on all 64 triples. More invariantly, the commutator pairing is
\[
[s(a),s(b)]=-1
\]
for each of the six ordered pairs of distinct nonidentity elements of (V_4). Thus the central extension class in (H^2(V_4,C_2)) is nontrivial. This is the same quaternionic obstruction already present in the Q6 Fano (V_4) connection.

## 3. What the Q6 plaquette (B) does — and does not do

The Q6 cochain
\[
B_{01}(x)=(-1)^{x_2},\qquad B_{34}(x)=(-1)^{x_5}
\]
is checked separately on all 320 channel/cube pairs:
- the uncorrected Q8 lift has 16 central (-1) Bianchi defects;
- the cubical coboundary of (B) is (-1) on exactly those 16 channel-internal cubes;
- the corrected Bianchi products are all (+1).

The factor set (f) and the plaquette cochain (B) live on different cochain complexes: (f) is a group-extension 2-cocycle on (V_4\times V_4), whereas (B) is a cubical 2-cochain on Q6. They must **not** be identified as the same cochain merely because both are central signs.

## 4. Exact bridge and remaining theorem

The exact bridge established here is:
\[
\boxed{\text{Fano }2O\to S_4\text{ restricted to }V_4
\;=\;Q_8\to V_4,}
\]
and this is precisely the Q8 subgroup used to lift the Fano half-turn connection on Q6.

The Q6 (B) is an explicit cubical trivialization of the resulting Bianchi 3-defect. What remains OPEN is a chain map (or a specified cohomological comparison map) identifying the pulled-back group-extension cocycle with the Q6 cubical obstruction class. The current finite certificates do not establish that stronger identification.

## 5. Epistemic ledger

| Claim | Status |
|---|---|
| The preimage of Fano (V_4\triangleleft S_4) in (2O) is exactly Hamilton (Q_8) | **EXACT_CERTIFICATE** |
| The extension (Q_8\to V_4) has nontrivial class in (H^2(V_4,C_2)) | **EXACT_CERTIFICATE** |
| The Q6 plaquette (B) cancels all 16 central Bianchi defects | **EXACT_CERTIFICATE** |
| The Fano extension restricts to the same Q8 lift used on Q6 | **EXACT_CERTIFICATE** |
| A chain map identifying group-extension and cubical obstruction cochains | **OPEN** |
| B7 T381 chain-level torsion equivalence | **OPEN** |

## 6. Reproduction

```bash
python scripts/audit_q6_fano_q8_obstruction_comparison.py
python -m unittest tests.test_q6_fano_q8_obstruction_comparison -v
```
