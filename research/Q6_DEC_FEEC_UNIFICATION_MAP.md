# Q6 / cubical / DEC / Whitney / FEEC / Hodge / Maxwell unification map

Status legend: **EXACT** = proved/verified exactly; **NUM** = numerically
verified; **OPEN** = identified gap; **REFUTED** = shown false as stated.

## Objects and their real domains

| Object | Domain | Implementation | Status |
|---|---|---|---|
| Q6 graph complex | 64 v / 192 e / 240 f (2-skeleton of 6-cube) | `src/rgs_q6_equivariant_cochains.py` (`build_q6_cochain_complex`) | EXACT |
| Q6 Whitney refinement | n×n sub-squares per Q6 face; chi=112 ∀n | `scripts/audit_q6_whitney_spectral_refinement.py` | EXACT dims; NUM spectra |
| Combinatorial cubical refinement | full (n+1)⁶ grid, all cells | `audits/audit_q6_refinement_spectral_probe.py::grid_complex` | EXACT (`d1d0=0`) |
| 4D FEEC cubical | `CubicalMesh(N,4)` + consistent masses | `projects/de_rham_benchmark/ddr/{mesh,geometry,feec_mass,hodge,feec_study}.py` | NUM verified |
| Q6 Maxwell kernel | `K = D1ᵀD1` on 192 edges | `src/q6_maxwell_kernel.py` | EXACT spectrum |
| Schur propagator | `S = PᵀM⁻¹P = 32(I₅+U₅)` | `audits/audit_q6_d5_schur_propagator.py` | EXACT |

## Verified bridges (with orientation/sign checks)

1. **Q6 → coordinate Q4 face** (`ddr/q6_feec_bridge.py`): chain map holds
   **on the image subcomplex** (`P1ᵀD0P0 = D0_Q4`, `P2ᵀD1P1 = D1_Q4`,
   EXACT). Ambient transverse contributions are NONZERO and measured:
   coboundary defects 32/64 nnz; Maxwell restriction defect
   `‖P1ᵀK6P1 − K4‖_F = 8√2` — **the ambient Maxwell operator does NOT
   restrict to the slice operator**. REFUTED-as-claimed, now reported
   as `measured_defects`.
2. **Whitney refinement**: constant prolongation of coarse H2 harmonic
   basis is only ~4.1e-6 closed (refinement-independent defect);
   exact kernel recovered by shift-invert subspace iteration.
   ker(d1ᵀ) dim = 111 at n=1,2,4 (eigsh-verified); n=8 by construction.
3. **Combinatorial Hodge non-convergence**: unweighted `H1 = d0d0ᵀ+d1ᵀd1`
   spectrum moves O(1) under refinement (min 2→1, max 12→18) — mass
   matrices are REQUIRED for any continuum statement.
4. **Whitney coexact sector** (#837): first positive cluster means
   0.0728→0.0229→0.0061 at n=1,2,4; λ·n² → ~0.098 — consistent with
   h²-scaling but NOT a convergence proof (3 levels).

## Non-bridges (explicitly NOT identified)

- Combinatorial Q6 edge Hodge ≠ FEEC mass-weighted Hodge: different
  inner products, different spectra; only comparable after mass matrices.
- Q6 2-skeleton has NO 3/4-cell incidence — it is not the full cubical
  complex; `CubicalMesh(1,6)`-type objects must not be conflated.
- Boundary-only Q6 Whitney refinement ≠ full 6D grid refinement:
  different cell sets, different Euler bookkeeping (chi=112 invariant).
- DEC (discrete exterior calculus) Hodge star ≠ FEEC mass matrices:
  DEC uses diagonal Hodge; FEEC uses consistent Galerkin masses.
  Not interchangeable without a proven map.

## Operator dictionary

| role | combinatorial | FEEC/Whitney |
|---|---|---|
| coboundary | signed incidence `Dk` (±1) | same `dmat` |
| inner product | implicit Euclidean `I` | consistent mass `M_k` |
| adjoint | `Dk.T` | `M_{k-1}^{-1} Dk.T M_k` |
| Laplacian | `D.T D + D D.T` | `d δ + δ d` (mass-weighted) |
| Maxwell kernel | `K = D1ᵀD1` | stiffness `D1ᵀ M2 D1`-type |

## Epistemic register for #856

- EXACT: all incidence identities, chain-map on image, K_Q6 spectrum,
  S=32(I+U), covol=192², chi invariance.
- NUM: all spectral quantities above (eigsh/lobpcg residuals ≤1e-8
  documented per level).
- OPEN: continuum limit (needs refinement theorem + mass matrices),
  covol=192 mechanism, det(BMBᵀ) measure ID, α.
- REFUTED: ambient Maxwell restriction to Q4 slice; naive combinatorial
  spectral convergence; "24 = W(D₃) action identification".
