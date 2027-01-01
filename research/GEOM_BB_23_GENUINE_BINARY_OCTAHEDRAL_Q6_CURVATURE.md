# GEOM-BB-23 — Genuine non-flat binary-octahedral connection on Q6

**Parent:** GEOM-BB-22 / PR #2025.  
**Branch:** `research/q6-genuine-binary-octahedral-curvature-v01`.  
**Scope:** a genuinely (2O)-valued non-flat edge field, not merely a (2O) vertex-gauge transform of a (Q_8)-valued connection.

## 1. Exact link field

Use the binary-octahedral elements
\[
h=\frac{1+i}{\sqrt2},\qquad k=\frac{1+j}{\sqrt2}.
\]
They both lie in (2O\setminus Q_8), have order 8, and do not commute. Set, in the left channel,
\[
U_0(x)=h,\qquad U_1(x)=k,
\]
on every positively oriented edge in directions 0 and 1, and set all other links (including the right channel) to the identity.

The (01)-plaquette holonomy is the nontrivial commutator
\[
C=[h,k]=hkh^{-1}k^{-1}
 =\frac{1+i-j+k}{2},
\]
which has order 6. Exactly 16 of the 480 channel-labelled square checks are nontrivial: the 16 left-channel (01)-squares. Thus this is a genuinely non-flat edge connection with link values outside (Q_8).

## 2. Cubical Bianchi and the old central correction

Using the same common-basepoint face-transport convention as the preceding Q6 audits, the uncorrected field satisfies all 320 channel/cube Bianchi products:
\[
\mathcal B_3(U)=1.
\]
Applying the GEOM-BB-20 central plaquette 2-cochain
\[
B_{01}(x)=(-1)^{x_2},\qquad B_{34}(x)=(-1)^{x_5}
\]
instead produces 16 central (-1) defects (304 identities, 16 minus identities).

This is a useful scope result: the old (B) corrects the specific (Q_8) lift defect; it is **not** a universal correction for arbitrary (2O)-valued connections. For this non-flat (2O) field the correct choice is (B=1).

## 3. Gauge covariance

The audit applies 24 deterministic vertexwise (2O) gauge assignments in both channels and checks:
- 9,216 edge covariance identities;
- 11,520 face-holonomy conjugation identities;
- 46,080 common-basepoint face transport identities;
- 7,680 cubical Bianchi identities.

All arithmetic is exact in \(\mathbb Q(\sqrt2)\); no floating-point tolerances are used.

## 4. BBGN compatibility and limits

Every (2O) element acts by an element of (SO(3)) on imaginary quaternions, so it preserves each channel's oriented volume form. Hence (H=\mathrm{vol}_L-\mathrm{vol}_R) is invariant under independent proper channel actions and odd under channel exchange.

This certificate does not classify arbitrary nonconstant (2O) connections, prove full fixed-chart (GL(3,2)) equivariance, or establish the B7 T381 chain-level torsion equivalence.

## 5. Reproduction

```bash
python scripts/audit_q6_genuine_binary_octahedral_curvature.py
python -m unittest tests.test_q6_genuine_binary_octahedral_curvature -v
```

## 6. Epistemic ledger

| Claim | Status |
|---|---|
| Noncommuting (2O\setminus Q_8) edge values (h,k) | **EXACT_CERTIFICATE** |
| Nontrivial commutator curvature of order 6 | **EXACT_CERTIFICATE** |
| All 320 uncorrected cubical Bianchi products equal identity | **EXACT_CERTIFICATE** |
| Old (Q_8)-specific (B) creates 16 defects on this new field | **EXACT_CERTIFICATE** |
| 24-sample (2O) gauge covariance | **EXACT_CERTIFICATE** |
| Classification for arbitrary nonconstant (2O) connections | **OPEN** |
| Full fixed-chart (GL(3,2)) equivariance and B7 T381 equivalence | **OPEN** |
