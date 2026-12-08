# T203-J — Jitterbug x Q6: metric obstruction and the product Hodge star

**Status:** complete · **Script:** `scripts/audit_q6_t203j_jitterbug.py` ·
**Audit:** `audits/Q6_T203J.json`

Falsifiable audit per the user protocol.  Two metrics were
tested; one is degenerate (recorded as obstruction, not fixed),
one is canonical and gives closed-form Hodge data.

## 1. J(θ) reconstruction

`reconstruct(t)` (Stachel/HEUREGA path) -> 12 joints -> ICP +
Hungarian assignment to Q6 vertices on a 7-point grid.  rms
0.52–0.81 (simplified ICP without the T189 scale normalization —
preliminary; T189's pipeline gives 0.16–0.23).  The combinatorial
carrier is fixed; only the geometric realization moves.

## 2. Pullback metric — DEGENERATE (obstruction recorded)

The piecewise-multilinear interpolant `Phi: I^6 -> R^3` has
Jacobian rank **exactly 3 at every sample point** (40 random
interior points): the pullback metric `g = Phi^* g_Eucl` on I⁶
has rank ≤ 3 < 6.  **The 3-dimensional Jitterbug embedding
cannot induce a nondegenerate metric on the 6-dimensional
carrier.**  No Hodge star on 6-cochains can come from this
embedding alone.

## 3. Product metric — canonical, closed-form, SPD

The T188 product structure `Q6 = Q3_sign square Q3_rep` suggests
the flat product metric on `I^6 = I^3 x I^3`.  The Whitney L²
inner product yields **closed-form mass matrices**:

```
M_k(sigma,tau) = delta_{S_sigma,S_tau} * prod_{i notin S} m_{b_i,c_i}
               m_bb = 1/3,  m_bc = 1/6   (i notin S)
```

block-diagonal by free-axis set; each block a Kronecker Gram
product of `A = [[1/3,1/6],[1/6,1/3]]` — **positive semidefinite
by construction**.  Verified numerically: **all seven M_k are
SPD** (k=0..6, min eigenvalue 2.1e-5 → 1.0).

The Hodge star `*_g: C^k -> C^{6-k}` maps cell `(S,f)` to the
dual cell `(S^c, 0)` with shuffle sign `(-1)^{inv(S)}`; support
matrices computed (DEC star `M_{6-k}^{-1} B M_k` deferred to
T204).

## 4. Transport of the T201 V6 channel — the sharp result

The rank-6 source subspace of V11 (via the T201 intertwiner)
mapped to vertex functions, then to Whitney 0-forms, has L² Gram
matrix under the product metric:

```
eigenvalues: 6.43004115226337e-05 x6   (ALL SIX IDENTICAL)
```

The V6 channel is not merely isometric (T201 intertwiner) — it
is **equilateral**: a round 6-sphere inside the 49-dimensional
mixed sector, with respect to the canonical product geometry.
The kron-structured Gram computation was validated against
brute-force summation at 2.6e-18.

## 5. PSU throat — open

Theta-dependence of the channel cannot come from the degenerate
pullback metric; it requires the PSU two-sector metric
`g^± = g^c ± g^r` and matching conditions at `l=0` — deferred
to T205.

## Verdict

- Pullback metric from the 3D embedding: **degenerate, unusable**.
- Product metric `I^3 x I^3`: **canonical, nondegenerate, all
  mass matrices SPD in closed form** — a genuine Hodge
  structure on the Q6 carrier.
- V6 channel: survives as an **equilateral 6-sphere** — the
  first genuinely geometric characterization of the T201
  constituent.
- PD/Lefschetz on this structure: T204.
