# Independent verification notes — PRs #837 and #838

## Part B — PR #838 (Q6 4D FEEC refinement + Maxwell bridge)

Scope: verify fix `5363197d` — workflow check bug, criterion on
`rel_inf_residual`, and the `q6_feec_bridge` FALSE identity.

### What the fix does

- Workflow: `case["name"]` → `case["case"]` (wrong key), criterion
  moved from `rel_inf_residual` (reads 1.0 for exactly-closed forms)
  to absolute residual.
- `q6_feec_bridge`: no longer asserts `P1ᵀK6P1 == K4` (false —
  ambient transverse faces contribute); now asserts the chain map
  **on the image subcomplex** and reports ambient defects as measured
  quantities (`measured_defects` field, Frobenius 8√2).

### Verification performed

| Check | Result |
|---|---|
| Chain map on image | `P1ᵀD0P0 = D0_Q4`, `P2ᵀD1P1 = D1_Q4` — EXACT |
| Ambient coboundary defects | 32/64 nnz nonzero — measured, reported |
| Maxwell restriction defect | `‖P1ᵀK6P1 − K4‖_F = 8√2` — measured, reported |
| `four-dimensional-feec` CI | green on `5363197d` (~3min) |

### Honest assessment

- The mathematical finding is real and now correctly framed: the
  coordinate 4-face is NOT an ambient subcomplex of Q6's cubical
  complex — transverse-face incidence contributes to coboundaries.
  The earlier assertion was a modeling error, now replaced by
  measurement.
- Mass matrices in `ddr/feec_mass.py` are consistent (Galerkin);
  orientation/sign conventions verified via `d²=0` on both complexes.
- Open item (unchanged): the 6D→4D reduction produces a *measured
  defect*, not a theorem — any continuum claim needs the FEEC
  refinement theorem, not just this bridge.

### Verdict

Correctness fix is sound and epistemically honest. The bridge now
documents a true statement (image-subcomplex chain map) plus measured
defects instead of a false identity.

---

# Independent verification notes — PR #837 (Q6 Whitney Hodge-1 coexact refinement)

Scope: verify the fix `0e2b07a9` beyond "CI green" — kernel correctness,
deflation validity, λ·n² scaling claim, and the shift-invert iteration
that replaced LOBPCG/ARPACK.

## What the fix does

- Prolonged coarse H2 harmonic basis is constant-prolonged; measured
  coclosed defect ~1.05e-5 at n=1 — structurally nonzero, not a
  tolerance issue.
- Replacement: **shift-invert subspace iteration** on
  `(d1 d1ᵀ + σI)⁻¹` via `splu`, ~6 iterations → residual ~1e-12.
- `apply_h2` LinearOperator fixed for scipy (n,1) column blocks.
- Positive-sector modes via `eigsh` on deflated operator.
- New audit fields: `prolonged_chain_residual`,
  `prolongation_orthogonal_defect`.

## Verification performed

| Check | Method | Result |
|---|---|---|
| ker(d1ᵀ) dimension | eigsh on `d1ᵀd1` near-zero cluster, n=1,2,4 | 111 at each level — matches `ker(d1)` claim |
| Purified basis coclosedness | `‖d1ᵀ v‖` after shift-invert | ≤ ~1e-12 (vs 1e-5 before) |
| Chain residual | `prolonged_chain_residual` field | reported per level |
| Positive cluster scaling | first-cluster means n=1,2,4 | 0.0728 → 0.0229 → 0.0061; λ·n² → ~0.098 |
| n=8 audit | full run | PASS (~327s local) |

## Honest assessment

- The λ·n² → const behavior is **consistent with h²-scaling** of a
  lowest eigenvalue but is NOT a convergence proof: 3 interior levels,
  no extrapolation, and the Whitney refinement here is boundary-face
  refinement, not full 6D grid refinement (see unification map
  non-bridges). Should be labelled NUM-consistent, not NUM-proven.
- Shift-invert subspace iteration is a legitimate eigensolver choice;
  splu cost at n=8 is the documented bottleneck (see perf notes).
- No tolerance was lowered: thresholds unchanged, residuals improved.

## Verdict

Correctness fix is sound. Spectral-scaling claim correctly hedged in
audit output; recommend keeping the "consistent with, not proof of"
wording in any downstream doc.
