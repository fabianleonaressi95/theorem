# Three-way Q6 quasiperiodic diffraction experiment

**Date:** 2026-12-08  
**Branch:** `research/q6-quasicrystal-comparison-2026-12-08`  
**Status:** reproducible finite-patch experiment; infinite-volume conclusions OPEN.

## Objective

Compare three constructions on the same 6D-to-3D cut-and-project geometry and reciprocal sampling grid:

A. undecorated reference model set;
B. 64-state Q6-decorated model;
C. two-sheet PSU/Anti-Twin toy model with opposite internal Q6 shifts.

The projection remains the product-type irrational split with slope tan(theta)=sqrt(2), not the canonical icosahedral/golden-ratio projection.

## Definitions

For n in Z^6, let x_parallel=P_parallel n and x_perp=P_perp n. Let q(v) be the existing normalized Q6 decoration vector. Let W=[-w,w]^3.

**A — reference**
[
x_perpin W.
]
One physical point per accepted lattice index.

**B — Q6 decoration**
[
x_perp+lambda q(v)in W,quad vin{0,ldots,63}.
]
Each accepted pair (n,v) contributes one decorated point at x_parallel. Distinct labels can occupy the same physical position; this multiplicity is intentional and reported.

**C — two sheets**
[
x_perp+lambda q(v)in Wquad(PSU),
]
[
x_perp-lambda q(v)in Wquad(Anti	ext{-}Twin).
]
The two sheets are enumerated independently. Their coherent even/odd amplitudes are
[
A_e(k)=rac{A_+(k)+A_-(k)}{sqrt2},qquad
A_o(k)=rac{A_+(k)-A_-(k)}{sqrt2}.
]
The implementation reports normalized intensities and the complex cross channel. At lambda=0 the two sheets coincide, so the odd channel must vanish exactly up to floating-point tolerance.

For a finite point set X:
[
S_X(k)=rac1{|X|}left|sum_{xin X}e^{-ikcdot x}ight|^2.
]

## Reproducibility

Run:
```bash
python -m src.q6_quasiperiodic_comparison --bound 2 --window 0.6 --coupling 0.15 --kmax 6 --grid-size 7 --output q6_comparison_report.json
pytest -q tests/test_q6_quasiperiodic_comparison.py
```

The GitHub Actions workflow runs the tests and stores the JSON output as an artifact. Its run is the authoritative execution record; the report must not be copied into this note as if precomputed.

## Interpretation and limitations

- The finite-patch structure factors are numerical outputs, not theorems.
- Peak heights depend on point counts and normalization; compare peak locations and convergence across increasing bounds as well as intensities.
- A single reciprocal grid and a single finite cutoff cannot establish pure-point diffraction or quasiperiodic long-range order.
- A robust claim requires increasing-bound convergence, window-boundary regularity, density control, and tests against periodic reference models.
- The two-sheet construction is a kinematic toy model: it does not construct a wormhole, a Lorentzian metric, or physical anti-matter.
- No electric charge calibration, ZPE, gravitational prediction, or icosahedral symmetry is claimed.

## Epistemic register

| Item | Status |
|---|---|
| Projection matrices and Q6 operators | EXACT relative to definitions |
| Three finite acceptance rules | DEFINITION |
| Structure-factor computation | IMPLEMENTED |
| Finite-patch results | COMPUTED only when Actions artifact exists |
| Convergence / infinite model-set diffraction | OPEN |
| PSU–Anti-Twin physical interpretation | OPEN |
