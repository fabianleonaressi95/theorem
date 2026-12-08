# Q6 cut-off convergence study (R = 1, 2, 3, 4)

**Status:** implementation and reproducible GitHub Actions run; numerical values live in the run artifact.

## Question

Do accepted-point counts, nonzero diffraction peak locations, and normalized structure-factor profiles stabilize as the six-dimensional lattice cube grows?

## Protocol

For each (R=1,2,3,4), enumerate (n\in[-R,R]^6\cap\mathbb Z^6), using unchanged:
- internal window (W=[-0.6,0.6]^3);
- Q6 displacement parameter \(\lambda=0.15\);
- projection with \(\tan\theta=\sqrt2\);
- reciprocal grid of 343 wavevectors in \([-6,6]^3\).

Compute the undecorated reference, Q6-decorated model, and two-sheet PSU/Anti-Twin toy model. The same (k)-grid and normalization (S(k)=N^{-1}|\sum_j e^{-ik\cdot x_j}|^2) are used at every (R).

For each model and cutoff, report accepted multiplicities, largest nonzero sampled peak, peak location, and relative (L^2) change in the sampled spectrum compared with the preceding cutoff:
\[
\varepsilon_R=\frac{\|S_R-S_{R-1}\|_2}{\|S_{R-1}\|_2}.
\]

The two-sheet even/odd channels are evaluated coherently. The output also records whether accepted counts are nondecreasing, as expected from nested lattice cubes.

## Reproduction

```bash
python -m src.q6_quasiperiodic_convergence --bounds 1 2 3 4 --window 0.6 --coupling 0.15 --kmax 6 --grid-size 7 --output q6_cutoff_convergence.json
pytest -q tests/test_q6_quasiperiodic_convergence.py
```

GitHub Actions runs the study and uploads `q6-cutoff-convergence-R1-R4.json`. The artifact is the numerical record; no numbers are pre-asserted in this document.

## Interpretation rules

- A falling \(\varepsilon_R\) is evidence of stabilization on this particular finite reciprocal grid, not a proof of convergence in the thermodynamic limit.
- Peak locations must be interpreted relative to grid resolution; a refined (k)-grid is a separate sensitivity study.
- Counts are multiplicities of accepted lattice-label pairs for the decorated model, not necessarily distinct physical positions.
- The projection is the product-type irrational 6D-to-3D split, not the canonical icosahedral/golden-ratio construction.
- The two-sheet model is kinematic. It does not derive a wormhole, a Lorentzian geometry, electric charge, or ZPE.

## Epistemic register

| Statement | Status |
|---|---|
| Nested lattice cubes and common-grid protocol | Exact by construction |
| Finite counts and sampled spectra | Numerical output of the Actions run |
| Decreasing spectral relative change | Empirical only, if observed |
| Infinite-volume diffraction theorem | Open |
| Physical PSU/Anti-Twin interpretation | Open |
