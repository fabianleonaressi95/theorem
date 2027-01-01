# GEOM-BB-22 — Binary-octahedral gauge extension of the Q6 quaternionic lift

**Parent:** GEOM-BB-20 / PR #2024 (Q8 lift and central plaquette correction).  
**Branch:** `research/q6-binary-octahedral-twoo-extension-v01`.  
**Scope:** exact finite group (2O), its double cover of the proper octahedral (S_4), and extension of the *vertex gauge group* of the corrected Q8-valued Q6 connection.

## 1. Exact construction

Represent each quaternion coordinate by an integer pair ((a,b)), denoting ((a+b\sqrt2)/4). The 48 elements are generated explicitly as:
- 8 elements of (Q_8=\{\pm1,\pm i,\pm j,\pm k\});
- 16 Hurwitz units ((\pm1\pm i\pm j\pm k)/2);
- 24 edge-type units with exactly two nonzero coordinates, each (\pm\sqrt2/2).

All arithmetic is exact in (\mathbb Q(\sqrt2)), with no floating-point tolerance.

## 2. Finite group certificate

The audit exhausts all (48^2=2304) products and verifies:
- closure and inverses;
- (Q_8\triangleleft 2O);
- center (Z(2O)=\{\pm1\});
- conjugation on imaginary quaternions has 24 distinct proper signed-permutation rotations;
- the action on the four unoriented body diagonals is faithful and has order 24.

Therefore the exact sequence is
\[
1\longrightarrow\{\pm1\}\longrightarrow 2O
\overset{\mathrm{Ad}}{\longrightarrow} S_4\longrightarrow1.
\]
Here (2O) has order 48 and (S_4) has order 24; they are not identified.

## 3. What is extended on Q6

The underlying edge connection remains Q8-valued, and the central face correction is exactly the one introduced in GEOM-BB-20:
\[
B_{01}(x)=(-1)^{x_2},\qquad B_{34}(x)=(-1)^{x_5}.
\]
We now allow arbitrary vertex gauge transformations (g:Q_6^{(0)}\to2O). The transformed links are generally 2O-valued:
\[
U^g_{xy}=g_xU_{xy}g_y^{-1}.
\]
The audit checks 24 deterministic vertex-gauge assignments on all Q6 cells in both channels:
- 9,216 edge covariance checks;
- 11,520 face holonomy conjugation checks;
- 46,080 common-basepoint face checks;
- 7,680 corrected cube Bianchi checks.

The central correction commutes with the full (2O) group, and the corrected cube product remains the identity. Since the adjoint image is in (SO(3)), each channel volume form is preserved and (H=\mathrm{vol}_L-\mathrm{vol}_R) is invariant; channel exchange remains odd.

## 4. Important scope boundary

This does **not** yet construct a genuinely 2O-valued non-flat edge connection: it enlarges the vertex gauge group acting on the existing Q8-valued connection. That distinction is deliberate. A genuinely 2O-valued edge field, a canonical global Fano chart, and the B7 T381 chain-level torsion equivalence remain OPEN.

## 5. Reproduction

```bash
python scripts/audit_q6_binary_octahedral_q6_extension.py
python -m unittest tests.test_q6_binary_octahedral_q6_extension -v
```

## 6. Epistemic ledger

| Claim | Status |
|---|---|
| Exact binary-octahedral group of order 48 | **EXACT_CERTIFICATE** |
| Central double cover (2O\to S_4\) | **EXACT_CERTIFICATE** |
| (Q_8\triangleleft2O), center (\{\pm1\}\) | **EXACT_CERTIFICATE** |
| 2O vertex-gauge covariance of corrected Q8 Q6 connection | **EXACT_CERTIFICATE** (finite exhaustive group checks plus deterministic lattice samples) |
| Genuinely 2O-valued non-flat edge connection | **OPEN** |
| Full (GL(3,2)) equivariance in a fixed Q6 chart | **OPEN** |
| B7 T381 chain-level torsion equivalence | **OPEN** |
