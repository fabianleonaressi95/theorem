# T196 — Chirality χ on Q6: clean observable, and 79% of it lives
in the mixed 49-sector

**Status:** audit complete (`scripts/audit_q6_chirality_decomp.py`
→ `audits/Q6_CHIRALITY_DECOMP.json`). Corrects a T195 artefact and
performs the exact 1+7+7+49 decomposition of the chirality
observable on Q6 = rep × sign.

## 1. The observable, done right

    χ_f = T_f · a(H_f),    a(H) = vee(H − Hᵀ)/2 = sinθ · n

Using the canonical axial vector a = sinθ·n instead of an
eigenvector axis removes the ± sign ambiguity that contaminated
the T195 version.  Audits on the corrected χ:

| test | result |
|---|---|
| gauge covariance (random SO(3) vertex gauge) | **invariant to 5e-15** |
| base-point independence (loop restarted at all 4 corners) | **spread ≤ 9e-15** |
| face-orientation reversal | **identical to 1e-14** |

χ is therefore a clean, convention-free pseudoscalar face
observable: polar torsion dotted with axial holonomy vector.  It is
odd under spatial reflections/parity but does NOT depend on the
loop orientation or starting vertex — the problems that kept the
Burgers vector of T191 open do not afflict χ.

## 2. Correction of the T195 "chiral flip"

The T195 claim that shell-mean χ flips sign at rep boundary 3|4
was an **artefact of the eigenvector sign ambiguity** — random ±
choices per face produced spurious rep-sector content.  With the
canonical axis:

- χ_v mean = **0 exactly**, range symmetric ±0.602;
- the rep profile χ10 is **identically zero**;
- no shell-mean chirality exists.  (T195 doc amended.)

## 3. The 1+7+7+49 decomposition

Vertex function χ(v) on rep×sign (8×8) splits orthogonally
(two-way ANOVA; orthogonality residual 9e-16):

| sector | dim | ‖·‖² fraction |
|---|---|---|
| χ00 mean | 1 | ~0 (2.9e-33) |
| χ10 rep-only | 7 | ~0 (3.3e-32) |
| χ01 sign-only | 7 | **0.210** |
| χ11 mixed | 49 | **0.790** |

**79% of the chirality energy lives in the mixed rep×sign
sector.**  Chirality is not carried by either trigram alone — it
is a property of their *coupling*, exactly the hypothesis that the
49 = 7×7 sector organizes the ss/sr interplay.

The sign-sector profile χ01 has support only on sign states with
z-sign ≠ y-sign, with magnitude ∝ x·(z−y): a **cubic (l = 3-type)
harmonic on the sign octahedron**, odd under global inversion as
required of a pseudoscalar.

## 4. Where the chirality lives — per rep shell

Sign-variation energy dev_k = ‖χ(k,·) − mean‖² and the fraction
of it NOT explained by the global sign profile (genuinely mixed):

| rep | dev | mixed fraction of dev |
|---|---|---|
| 0 | 0.089 | 4.46 (tiny base) |
| 1,2 | 0.226 | 0.98 |
| 3 | 0.270 | 0.13 |
| 4 | 0.801 | 0.40 |
| 5,6 | **1.299** | **0.80** |
| 7 | 0.008 | — (achiral) |

The sign/chiral structure is concentrated in **reps 4–6** — the
oblate transition family — and **vanishes at rep 7** (the second
cap, dev = 0.008).  Combined with T191 (caps curvature-dual) and
T194 (film minimum at rep 4): the caps are the *dual symmetric*
sectors; the chiral/mixed content lives in the transition region.

## 5. Status

- χ is a rigorously defined pseudoscalar: gauge-invariant,
  base-independent, orientation-independent.  **Established.**
- Decomposition: **79% mixed-49, 21% sign-7, ~0 rep-7/mean** —
  chirality is a fibre-coupling observable.  **Established.**
- T195's rep-level chiral flip: **retracted** (artefact).
- Interpretation as right/left matter sectors or Jitterbug
  vectors: **OPEN** — next step is the Jitterbug-side
  construction of T·axis(H) and the transmission/throat
  observable of the electromagnetic program.
