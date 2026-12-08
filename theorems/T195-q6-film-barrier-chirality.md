# T195 — Positivity barrier + first sign-resolved observable on Q6

**Status:** audit complete (`scripts/audit_q6_film_barrier_sign.py`
→ `audits/Q6_FILM_BARRIER_SIGN.json`). Two upgrades over T194:
(a) a logarithmic barrier giving a strictly positive steady state
for *any* potential, and (b) a pseudoscalar observable that breaks
the sign symmetry which made all T194 vertex charges
shell-constant.

## 1. A. Logarithmic barrier — positivity proved

Chemical potential

    μ_v = V_v + ε h_v − μ_b / h_v,     ε = 1, μ_b = 0.05

derives from F = Σ_v [V_v h_v + (ε/2)h_v² − μ_b log h_v].  On a
connected graph the steady state is μ_v = Λ (constant), giving the
closed form

    h*_v = [(Λ − V_v) + √((V_v − Λ)² + 4εμ_b)] / (2ε)  > 0 always.

Λ is fixed by total mass by bisection (h* increases with Λ).

Results for five potentials — κ, τ, r, χ, mixed — **all strictly
positive** (min h* = 0.108 for the χ potential, which has the
largest dynamic range), mass = 64 to 1e-13, and the trajectory
check confirms **monotone free-energy dissipation**
dF/dt = μᵀL_Kμ ≤ 0 (F: 74.891 → 74.626 over 4000 steps, mass
drift 8.5e-14, h stayed > 0.86 throughout).

The barrier mechanism is generic — it does not rely on tuning to
κ.  The earlier T194 positivity failure (min −2.56 for V = t2) is
resolved.

## 2. B. Sign resolution — a pseudoscalar finally breaks the shell
degeneracy

### Why scalars failed

T194's vertex charges (κ, τ, r) are constant within each shell.
Reason: the 8 sign patterns inside a shell are related by
coordinate reflections (improper rotations, det = −1).  Any
observable built from polar vectors only — e.g. the radial torsion
T·X̂ transported to vertex frames — is invariant under reflections
and therefore sign-blind.  Verified: tau_radial within-shell std
≈ 1e-16 on all shells.

### The pseudoscalar

    χ_f = T_f · axis(H_f)

is the dot product of a polar vector (torsion) and an axial vector
(holonomy axis): a pseudoscalar, odd under parity and under each
sign reflection.  Per-vertex χ_v = mean over the 15 incident
faces.

### What χ reveals

| shell | χ mean | χ std (intra-shell) | χ range |
|---|---|---|---|
| 0 | −0.169 | 0.565 | [−0.75, +0.41] |
| 1 | −0.167 | 0.157 | [−0.34, 0.00] |
| 2 | −0.317 | 0.052 | [−0.37, −0.27] |
| 3 | −0.072 | 0.287 | [−0.36, +0.21] |
| 4 | **+0.605** | 0.599 | [−0.11, **+1.32**] |
| 5 | +0.220 | 0.311 | [−0.18, +0.62] |
| 6 | +0.165 | 0.319 | [−0.30, +0.63] |
| 7 | +0.023 | 0.150 | [−0.19, +0.23] |

Three structural facts:

1. **Genuine intra-shell resolution**: χ varies within every
   shell (std up to 0.60) — the first observable to do so.
2. **Chiral flip at the rep boundary**: shell means are negative
   on {0,1,2,3} and positive on {4,5,6,7} — the sign change occurs
   exactly at the large_1 | large_2 boundary, the same transition
   region identified by T193 (torsion/anisotropy peak at shell 4)
   and T194 (film minimum at shell 4).
3. **Not parity**: the even/odd popcount split gives differences
   ~1e-16 — χ resolves the individual sign *bits*, not just
   two-fold chirality.  The sign sector is 8-dimensional, not
   Z₂.

Shell 4 is exceptional: largest |χ| mean, widest range with a
strong positive tail (+1.32) — the transition shell is also the
most chiral.

> **CORRECTION (T196):** the shell-mean sign flip reported above
> was an artefact of the eigenvector sign ambiguity in
> `axis_of(H)`.  With the canonical axial vector
> a = sinθ·n (see T196), χ_v has mean exactly 0, vanishing rep
> sector, and ~79% of its energy in the mixed rep×sign sector.
> The barrier/positivity results of §1 are unaffected; only the
> χ-based rows of §3 used the buggy observable.

## 3. The film now has angular structure

Steady states with the barrier:

| potential | min h | max h | within-shell std (max) |
|---|---|---|---|
| κ | 0.866 | 1.104 | 0 (shell-degenerate) |
| τ | 0.523 | 1.267 | ~0 |
| r | 0.716 | 2.027 | 0 |
| **χ** | 0.108 | 1.737 | **0.540** |
| κ + ½χ | 0.319 | 1.377 | **0.270** |

With V = χ the film develops real intra-shell structure — thick
and thin vertices coexist inside each shell, correlated with the
pseudoscalar (corr(h*, χ) = −0.99 by construction of the linear
response, but the *existence* of the angular pattern is the new
content).  With V = κ + ½χ both radial-shell and angular
structure appear simultaneously: per-shell means still show the
T194 pattern (max at shells 1–3, min at shell 4) while within-shell
std = 0.27 carries the sign-sector modulation.

## 4. Status

- Positive steady state for arbitrary potentials: **proved**
  (closed form + monotone dissipation verified).
- Sign resolution: **achieved** via the pseudoscalar χ = T·axis(H)
  — the first observable sensitive to the 8 sign sectors.
- Chiral structure: shell-mean χ flips sign at rep boundary 3|4 —
  third independent observable (after torsion and film thickness)
  selecting the same transition region.
- χ is a *candidate* order parameter for the sign sector; its
  relation to the 1+7+7+49 decomposition and to physical
  right/left sectors remains **OPEN** — do not identify with
  chirality of matter yet.
