# GEOM-BB-24 — Binary lift of the Fano local S4 cocycle

**Parent:** GEOM-BB-23 / PR #2026.  
**Branch:** `research/q6-fano-binary-lift-cocycle-v01`.  
**Scope:** pull the local Fano (S_4) cocycle through the binary-octahedral central extension (2O\to S_4), and compute the exact central-sign defect of a chosen set-theoretic lift.

## 1. The local binary extension does not split

The Fano-line stabilizer in (GL(3,2)) has order 24 and acts faithfully as (S_4) on the four points of the complementary affine plane. The proper octahedral rotation group realizes this (S_4), and its binary preimage is (2O), order 48:
\[
1\longrightarrow\{\pm1\}\longrightarrow 2O
\overset{\mathrm{Ad}}{\longrightarrow}S_4\longrightarrow1.
\]
The extension is non-split. The audit checks the six transpositions of (S_4): each has binary lifts whose square is (-1), not (+1). Hence no lift can define a homomorphic section on (S_4).

## 2. Lift of the Fano groupoid cocycle

For the selected Fano line (L_0=\ker(1,1,1)\setminus\{0\}), choose one representative (s(L)in GL(3,2)) for each of the seven lines. The stabilizer cocycle is
\[
c(g,L)=s(gL)^{-1}g,s(L)\in S_4.
\]
Choose a set-theoretic lift (widetilde c(g,L)\in2O) of each local (S_4) element. The lifted composition need not be exact; instead:
\[
\omega(g_1,g_2,L)=
\widetilde c(g_1,g_2L)\widetilde c(g_2,L)
\widetilde c(g_1g_2,L)^{-1}\in\{\pm1\}.
\]
The exact reproduction gives 71,344 (+1) defects and 126,224 (-1) defects, totaling all
\[
168^2\cdot7=197,568
\]
composable triples ((g_1,g_2,L)), using exact quaternion arithmetic in (\mathbb Q(\sqrt2)). It verifies the projected (S_4) cocycle exactly and that every lift defect lies in the central kernel.

The counts depend on the chosen set-theoretic section. Their nonzero value is evidence of the binary obstruction in this chosen gauge, not by itself a proof of a section-independent global cohomology class. The local nonsplitting result above is the stronger invariant statement.

## 3. BBGN compatibility

Every element of (2O) acts by a proper rotation on each imaginary three-space. Therefore it preserves each channel volume form and the BBGN form
\[
H=\mathrm{vol}_L-\mathrm{vol}_R.
\]
Exchanging left and right channels sends (H\mapsto-H).

## 4. Epistemic ledger

| Claim | Status |
|---|---|
| (2O\to S_4) is a central double cover | **EXACT_CERTIFICATE** |
| The local extension is non-split | **EXACT_CERTIFICATE** |
| The selected Fano cocycle projects correctly in all 197,568 cases | **EXACT_CERTIFICATE** |
| The chosen lift defect is central and has a nonzero (-1) sector | **EXACT_CERTIFICATE** |
| Section-independent global cohomology class and canonical lift | **OPEN** |
| Full fixed-chart (GL(3,2)) cubical equivariance | **OPEN** |
| B7 T381 chain-level torsion equivalence | **OPEN** |

## 5. Reproduction

```bash
python scripts/audit_q6_fano_binary_lift_cocycle.py
python -m unittest tests.test_q6_fano_binary_lift_cocycle -v
```
