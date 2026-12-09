# Q6 Whitney kernel exception — exact 2D certificate

Date: 2026-12-05
Status: research audit, exact rational arithmetic
Script: `scripts/audit_q6_whitney_kernel_exception_2d.py`
Tests: `tests/test_q6_whitney_kernel_exception_2d.py`
Report: `results/json/q6_whitney_kernel_exception_2d.json`

## 1. Question

The 6-cube Whitney refinement study established that

```
ker(delta_c) subset ker(R),   R = delta_f I_1 - I_0 delta_c
```

holds for the pair `(n_c, n_f) = (1, 2)` and fails for `(1,3)`, `(1,4)`,
`(2,4)`, `(2,6)`, `(3,6)`.  The unweighted coboundary analogue
`d0f^T I_1 = T' d0c^T` shows the obstruction is combinatorial, not metric.
This audit isolates the mechanism in a minimal 2D cubical model: the unit
square subdivided into an `n x n` grid, with the same Whitney spaces, the
same Nédélec/Q1 mass matrices and the same prolongation weights
(`(1-v)/r`, `v/r`; `1/r` on coarse grid lines) as
`build_nested_whitney_prolongations`.

## 2. Reduction chain (each step certified exactly)

```
ker(delta_c) = im(delta_{1,c})              (H^1 = 0 on a contractible grid)
row(A) subset row(B)   <=>   H := A . delta_{1,c} = 0
H_w = d0f^T M1f P1 M1c^{-1} d1c^T M2c       (weighted)
H_u = d0f^T P1 d1c^T M2c                    (unweighted)
PG  = d1c M1c^{-1} P1^T M1f d0f = d1c P1^{+M} d0f
H_w = 0  <=>  PG = 0  <=>  P1^{+M} d0f subset ker(d1c)
PG = n_c^2 H_w^T                            (exact identity, all cases)
```

`delta_0 delta_1 = 0`, `dim im(delta_1) = dim ker(delta_0)` and the Euler
identity are verified exactly for every case.

## 3. Results (exact, rational)

| case | H_w | H_u | PG | midpoint offsets survive | c_f support |
|------|-----|-----|----|--------------------------|-------------|
| 1→2  | 0   | 0   | 0  | offset 1 (= r/2)         | own face only |
| 1→3  | ≠0  | ≠0  | ≠0 | none (r odd)             | own face only |
| 1→4  | ≠0  | ≠0  | ≠0 | offset 2 (= r/2) only    | own face only |
| 1→5  | ≠0  | ≠0  | ≠0 | none (r odd)             | own face only |
| 2→4  | ≠0  | ≠0  | ≠0 | none — r=2 midpoint fails| spills to 3 faces |
| 2→6  | ≠0  | ≠0  | ≠0 | —                        | spills |
| 3→6  | ≠0  | ≠0  | ≠0 | —                        | spills |

Exact witnesses: `H_u(1→3)[1,0] = 1/9`, `H_u(1→4)[1,0] = 1/8`,
`H_u(2→4)[1,1] = 1/16`.

## 4. Mechanism — two independent necessary conditions

### 4.1 Midpoint condition (transverse position)

For `nc = 1` the coexact column `c_f = M1c^{-1} d1c^T M2c e_f` is the pure
boundary circulation `6 s` (verified: `nnz = 4`, `own_face_only = True`;
the Nédélec mass satisfies `M1l s = (1/6) s` exactly, so
`M1l^{-1} s = 6 s`).  A fine edge parallel to an axis at transverse offset
`o` inside the coarse cell (`t = o/r`) receives

```
value = (6/r) (1 - 2t)      up to orientation sign
```

`max_abs_deviation_from_formula = 0` for all `nc = 1` cases — this is an
exact closed form, not a fit.  It vanishes iff `t = 1/2`, i.e. iff `r` is
even and `o = r/2`.  Consequently:

- `r` odd → every interior offset fails → `H ≠ 0` ((1,3), (1,5));
- `r` even, `r ≥ 4` → only the midpoint stratum survives; the stratum
  decomposition shows `k1_edge_int_off{r/2}` has zero defect rows while all
  other `k1` offsets fail ((1,4): off2 clean, off1/off3 fail);
- `r = 2` → the only interior offset IS the midpoint → all interior edges
  vanish → `H = 0`.

The strata decomposition also shows `k2_face_int` rows are identically zero
at every refinement (face-interior vertices never carry the defect), in
agreement with the 6-cube finding.

### 4.2 Regularity condition (edge face-degree)

A first hypothesis — confinement of `c_f` to `∂f` — was tested and
**falsified as the relevant invariant**: for `nc ≥ 2` the columns do spill
onto neighbouring faces (3 faces in 2D), but the decisive 6-cube probe
shows the spill is irrelevant: at Q6 `n = 1` every `c_f` column has 64
nonzero edges touching **144 of 240 faces**, yet `(1,2)` gives `H = 0`.

The correct invariant is **edge-regularity**: every edge of the coarse
complex incident to the same number of faces.

| complex | edge face-degree distribution | edge-regular |
|---------|-------------------------------|--------------|
| 2D nc = 1 (single square) | {1: 4} | yes |
| 2D nc ≥ 2 | {1, 2} mixed | no |
| Q6 n = 1 | {5: 192} — every cube edge in exactly 5 faces | **yes** |
| Q6 n = 2 | {2: 960, 5: 384} | no |
| Q6 n = 3 | {2: 2880, 5: 576} | no |

The (2,4) case proves the midpoint condition alone is not sufficient:
`r = 2` holds, yet every `k1` row — including the midpoint offset —
fails, and the coarse complex is not edge-regular.  The refined
conjecture, consistent with **all** tested pairs in both dimensions:

```
H = 0   <=>   r = 2  AND  the coarse complex is edge-regular.
```

In 2D the only edge-regular cubical grid is `nc = 1`; in Q6 the only
edge-regular skeleton is `n = 1` (degree 5 = number of 2-faces through a
cube edge).  The conjecture therefore predicts the **uniqueness** of the
`(1,2)` exception rather than merely observing it.

### 4.3 Alternative prolongation probe — obstruction splits

A geometrically natural alternative prolongation was tested exactly:
the **skeleton (trace) prolongation** `P_s`, which maps a coarse edge
cochain to the same circulation sampled on the coarse 1-skeleton
(fine edges on coarse grid lines get weight `1/r`, all interior fine
edges get `0`).  It is not the Whitney interpolant — it fails
commutation and isometry — but it is the discrete analogue of
extension-by-zero.

Exact results for `P_s`:

| case | H_w(P_s) | H_u(P_s) |
|------|----------|----------|
| 1→2  | 0        | 0        |
| 1→3  | ≠0       | **0**    |
| 1→4  | ≠0       | **0**    |
| 1→5  | ≠0       | **0**    |
| 2→4  | ≠0       | **0**    |
| 2→6  | ≠0       | **0**    |
| 3→6  | ≠0       | **0**    |

`H_u(P_s) = 0` identically: the prolongated image of a coarse
circulation is a fine circulation around the same boundary, hence
combinatorially divergence-free — the obstruction is **not**
combinatorial once the prolongation is chosen correctly.  What
survives is purely metric: `M1f` couples frame edges to interior
edges, so the *weighted* divergence `d0f^T M1f P_s c_f` no longer
vanishes.  The remaining design problem is therefore: find `P1'` such
that `M1f P1' c` stays in the fine cycle space for every coexact `c` —
equivalently `δ_{0,f} P1' = J δ_{0,c}` for some source prolongation
`J` (the factorization already isolated for the Whitney case).

### 4.4 Coexact projection — the exception becomes universal

The decisive construction: let `L0 = d0f^T M1f d0f` be the fine vertex
Hodge Laplacian and `L0^+` any inner inverse.  Define

```
P1' = (I - d0f L0^+ d0f^T M1f) P1
```

the `M1f`-orthogonal projection of the Whitney prolongation onto
`ker(delta_{0,f})` (the fine coexact plus harmonic fields).  Then:

**Theorem (exact algebra).** `delta_{0,f} P1' = 0` identically.
Indeed `delta_{0,f} = M0f^{-1} d0f^T M1f`, and `d0f 1 = 0` implies every
column of `d0f^T M1f` is orthogonal to the constants `= ker L0`; hence
`[I - L0 L0^+] d0f^T M1f = 0` for *any* inner inverse `L0^+`, so
`delta_{0,f} P1' = M0f^{-1}[I - L0 L0^+] d0f^T M1f P1 = 0`.

**Corollary.** `A_w' = d0f^T M1f P1' = M0f delta_{0,f} P1' = 0`, so
`row(A_w') = {0} subset row(B_w)` and therefore
`ker(delta_c) subset ker(R')` for **every** nested pair `(n_c, n_f)`,
in every dimension — the kernel exception is universal for this
prolongation.

Numerical certificate (floating point, `pinv`): `||delta_{0,f} P1'||`
and `||H_w'||` are `< 1e-9` for all seven tested pairs; a direct check
on random co-closed fields gives `|R'c|/|c| ~ 1e-14` at (1,3), (2,4),
(3,6).

**Honest limitation.** `P1'` annihilates the exact (sourced) component
of every prolongated field: `delta_{0,f} P1' c = 0` for all `c`, so it
is a prolongation adapted to the *co-closed sector* (the Maxwell
relevant one), not a general FEEC-commuting interpolant.  It does not
satisfy `d_{1,f} P1' = P2 d_{1,c}` and is nonlocal through `L0^+`.
The refined open problem is whether a *local* prolongation can achieve
`delta_{0,f} P1'' = J delta_{0,c}` with `J != 0` — preserving sources
while still factoring the defect.

### 4.5 Support condition (mass coupling across faces)

For `nc ≥ 2` the columns `c_f` are no longer confined to `∂f`: the
assembled Nédélec mass couples edges shared by adjacent faces, so `c_f`
touches 3 faces already in 2D (`nnz = 6`, `own_face_only = False`).  The
(2,4) case proves the midpoint condition alone is not sufficient: `r = 2`
holds, yet every `k1` row — including the midpoint offset — fails.

### 4.6 The (1,2) certificate

For (1,2): all 4 cell-interior fine edges get exactly `0`; the 8 boundary
frame edges carry the closed circulation; every fine vertex has zero
divergence (`vertex_divergence_all_zero = True`).  This is an exact
combinatorial certificate, not a numerical accident.

## 5e. Epistemic classification

| Result | Status |
|--------|--------|
| Reduction chain H = A·δ_{1c}, PG = n_c²H_wᵀ | VERIFIED (exact) |
| Exception (1,2) in 2D | VERIFIED (exact zeros) |
| Midpoint closed form (6/r)(1−2t) | VERIFIED (deviation 0) |
| Midpoint stratum survival at (1,4) | VERIFIED (exact strata) |
| Mass-coupling support spill at nc ≥ 2 | VERIFIED (exact support) — but NOT the obstruction: Q6 c_f columns touch 144/240 faces at n=1 and H=0 still holds |
| Edge-regularity of Q6 n=1 ({5:192}) vs n≥2 ({2,5}) | VERIFIED (exact counts) |
| Conjecture H = 0 ⟺ r = 2 ∧ edge-regular | CONJECTURE — consistent with all 10 tested pairs (7 in 2D, 3+ in Q6), not proved |
| Generalization to Q6 (nc = 1, nf = 2) | SUPPORTED — Q6 n=1 is edge-regular with r=2, matching the observed exception |
| Uniqueness of the exception | SUPPORTED by conjecture (only edge-regular skeleton is n=1), not proved |
| Alternative prolongation valid for every r | PARTIAL — skeleton prolongation kills H_u identically (all cases); coexact projection kills the WHOLE weighted defect for every pair but annihilates the sourced sector (nonlocal, degenerate). Open: a LOCAL prolongation with δ_{0,f}P1'' = Jδ_{0,c}, J ≠ 0 |
| Kernel exception universal under coexact projection | VERIFIED (numerical certificate; δ_{0,f}P1' = 0 is exact algebra) — but the prolongation is sector-degenerate |
| Mass-coupling support spill at nc ≥ 2 | VERIFIED (exact support) |
| Two necessary conditions (midpoint ∧ nc = 1) | VERIFIED as separate obstructions; sufficiency for H = 0 in 2D: VERIFIED for tested cases |
| Generalization to Q6 (nc = 1, nf = 2) | OPEN — same two conditions hold there (5-face edge stars, vertex-transitive), consistent with the observed exception |
| Uniqueness of the exception | OPEN — tested pairs only; no proof that no other (nc, nf) satisfies both conditions |
| Alternative prolongation valid for every r | OPEN — next step, only after this certificate |

## 6. Consequence for the original problem

The 6-cube exception (1,2) is now explained at the level of exact
combinatorics: it is the unique tested pair satisfying both

1. `r = 2` — every transverse fine-edge position is a midpoint, so the
   antisymmetric face circulation cancels in pairs (closed form
   `(6/r)(1-2t)`, exact);
2. edge-regularity of the coarse complex — Q6 `n = 1` is the only
   skeleton whose 192 edges all lie in exactly 5 faces; every refinement
   `n ≥ 2` splits the incidence into degrees {2, 5} and breaks the
   cancellation pairing, as (2,4) demonstrates despite `r = 2`.

The mass-coupling spill of the coexact columns is large in 6D (144/240
faces) and harmless: the cancellation is a *local pairing* property,
not a support property.  The skeleton-prolongation probe (§4.3) then
shows the obstruction is not intrinsically combinatorial: with the
trace prolongation the unweighted defect vanishes for every refinement,
and only the mass-weighted residual survives.  The remaining program
is a metric design problem — find `P1'` with
`δ_{0,f} P1' = J δ_{0,c}` — not a search for another combinatorial
identity.  Whether such a `J` exists for every `r` (and whether it can
be chosen geometrically natural, e.g. a vertex-source prolongation)
is the open question handed to the next stage.
   antisymmetric face circulation cancels in pairs;
2. `nc = 1` — every coarse edge belongs to a single "unsplit" incidence
   pattern with no shared-edge mass coupling spill.

Whether the Q6 geometry satisfies condition 2 in the required strong form
(edge stars of size 5 with the cancellation pairing of §4.1) is the
remaining gap before transferring the certificate to 6D.  Any alternative
prolongation `P1'` must be tested against the same two conditions; the
obstruction is combinatorial, so metric modifications of the masses
cannot remove it — only changes to the incidence/prolongation structure
can.
