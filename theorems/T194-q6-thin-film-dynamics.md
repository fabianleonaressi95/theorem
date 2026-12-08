# T194 — Conservative thin-film dynamics on the Q6 carrier

**Status:** audit complete (`scripts/audit_q6_thin_film.py` →
`audits/Q6_THIN_FILM.json`). Discrete analogue of the lubrication
equation of Duruk–Boujo–Sellier (*Fluids* 6(9):318, 2021): scalar
film thickness h_v(t) on the 64 Q6 vertices, transported by
antisymmetric edge fluxes.

## 1. The scheme

    dh_i/dt = Σ_j K_ij (μ_j − μ_i),     μ_v = V_v + ε h_v
    J_{i→j} = K_ij(μ_i − μ_j)  ⇒  d/dt Σ_v h_v = 0  exactly.

Geometric vertex observables aggregated from the T190 Cartan data
(mean over the 15 incident faces per vertex): curvature charge
κ_v (holonomy angle), torsion charge τ_v, t2_v, radius r_v,
shell, sign.

## 2. Results

### Conservation — exact

| check | value |
|---|---|
| mass drift, uniform mobility | 5.0e-14 |
| mass drift, metric mobility | 0.0 |
| mass drift, nonlinear h³ run | 3.0e-12 |
| integrated vs closed-form h* | 1.9e-15 |

### Mobility invariance — proved numerically

Uniform vs metric (1/|ΔX|) edge weights give identical steady
states to **3.6e-15**.  This is the graph statement that the null
space of any positive weighted Laplacian on a connected graph is
the constants: for the linear chemical potential μ = V + εh the
steady state h* = (c−V)/ε is **mobility-independent**.  The
mobility only sets the relaxation timescale, not the final film.

### Nonlinear lubrication h³ — converges to the same state

Explicit Euler with face mobility h³, geometric edge lengths,
T = 400: final profile has corr = **1.000000** with the linear
h*, positivity preserved (min h = 0.857, never clipped), mass
drift 3e-12.  The h³ mobility slows transport where the film is
thin but does not change the attractor for this potential.

### Curvature-driven steady state — the paper's migration law

For V = κ_v the steady film is h* = const − κ_v: **corr(h*, κ) =
−1 exactly**, i.e. the film evacuates high-curvature regions —
the discrete version of "film moves from high to low curvature".

Per-shell steady thickness (V = κ):

| shell | r | κ charge | h* |
|---|---|---|---|
| 0 | 0.83 | high (2π/3 faces) | 1.005 |
| 1–3 | 2.19 | **lowest** (1.154 interior) | **1.109** |
| 4–6 | 2.02 | high (2π/3) | 0.86–0.93 |
| 7 | 1.65 | high (2π/3) | 1.016 |

The film piles up precisely on the **large_1 family — the unique
shells with suppressed interior curvature (T193)** — and is
thinnest at shell 4, where T193 found the torsion/anisotropy
maximum.  The dynamic observable (film thickness) and the static
observables (curvature, torsion) select the *same* transition
region from opposite sides: curvature says "deplete where R is
high", torsion says "the boundary is where T peaks", and the
steady film's minimum sits exactly at that boundary.

### Positivity caveat

For strong potentials (V = ±t2, V = −r) the linear steady state
goes negative (min −2.56 for t2) — the linear μ = V + εh model
has no positivity mechanism.  The h³-mobility run stayed positive
because the potential was mild; a production model needs a
repulsive short-range term (e.g. Π(h) → ∞ as h → 0) or
entropic regularization.  Flagged OPEN.

### Shell-degeneracy limitation

All vertex observables are constant within each shell (sign
symmetry of the seed): the steady film has **no intra-shell
structure**.  Any angular (sign-channel) film structure requires
sign-resolved geometric observables, which the current
face-averaged charges do not provide.  Flagged OPEN.

## 3. Status

- Conservative graph thin-film scheme on Q6: **built, mass
  conserved exactly**.
- Mobility independence of the linear steady state: **proved**
  (numerically to 3.6e-15, analytically via Laplacian null space).
- Curvature-driven migration law (film → low-curvature region):
  **reproduced**, and its minimum coincides with the T193
  torsion/anisotropy maximum at shell 4.
- Positivity and intra-shell structure: **OPEN** — need
  short-range repulsion and sign-resolved observables.
