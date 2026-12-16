# 52 — Q6 Dynamic Binocular Sheaf Network: formal project spec (issue #1434)

**Status:** project charter + model scaffold + synthetic benchmark.
**Date:** 17 Dec 2026. **Predecessors:** PR #1432 (GazeBaseVR × Q6,
NUMERIC), PR #1430 (learned sheaf — negative result), PR #1431
(Bochner–Weitzenböck on Q6, F=0/B=A for the tested class),
PR #1429 (D0–D6 architecture).

**Thesis.** Q6 is not only a 64-state classifier: it is the discrete
structure on which a *sheaf of local binocular observations* is built.
The learnable objects are the restriction maps that decide when two
partial observations describe the same visual event — and the temporal
gate that decides which regime (persistence vs transition) the system
is in. GazeBaseVR is the first real-data testbed.

---

## 1. Three-level architecture

```
Level 1 — local observations          Level 2 — Q6 encoding        Level 3 — dynamic sheaf
x_L(t), x_R(t)  ────────────────►   q(t) = 8·T_L(t)+T_R(t)   ────►   ρ_L, ρ_R learned
(per-eye continuous                    ∈ {0,…,63}                     restrictions into
 deviation features)                   63/64 occupied                 the joint stalk
                                                                    + sheaf Laplacian
                                                                    + temporal gate g(t)
```

- **Vertices** of the sheaf base: the local observation channels
  (left eye, right eye, and their temporal neighbours).
- **Stalks**: local feature vectors `x_E(t) ∈ R^{d_E}`.
- **Restriction maps**: `ρ_E : x_E ↦ s_E ∈ R^{64}` — per-eye
  compatibility logits over joint Q6 states. The joint posterior is
  the product-of-experts `p(q) ∝ exp(s_L(q) + s_R(q))`, i.e. the
  two eyes "vote" on the same joint state and coherence is measured
  by the disagreement between `softmax(s_L)` and `softmax(s_R)`.
- **Sheaf Laplacian / Hodge**: the Dirichlet energy of the
  state-posterior cochain on the Q6 cubical graph measures how
  smoothly compatibility varies across adjacent states; used as a
  diagnostic and, optionally, a regulariser.
- **Temporal gate**: `g(t) = P(change | features)` separates the
  persistence regime from the transition regime — the decomposition
  that made #1432's result readable.

Pipeline label (aspirational, per level of rigour):
`Q6 → Sheaf → Hodge → Weitzenböck → Prediction`.

## 2. What is implemented now (scaffold, `src/q6_dynamic_sheaf.py`)

Closed-form ridge heads — **no deep-learning dependency**, matching
the repo's numpy/scipy convention and the #1406–#1413 benchmark style
("one fixed layer + ridge readout, not deep end-to-end networks"):

| Component | Form | Role |
|---|---|---|
| `RestrictionHead` | `s_E = W_E x_E + b_E`, `W_E ∈ R^{64×d_E}` ridge-fit | learned `ρ_L, ρ_R` |
| joint posterior | `p(q) ∝ exp(s_L(q)+s_R(q))` | product-of-experts gluing |
| `coherence(x_L,x_R)` | JS-divergence `softmax(s_L)` vs `softmax(s_R)` | sheaf inconsistency |
| `TemporalGate` | ridge on `[x_t, x_{t−1}, Δx]` → P(change) | regime separator |
| `TransitionHead` | ridge `[φ_t, onehot(q_t)] → next state` | learned Q6 dynamics |
| `sheaf_energy(p)` | `pᵀ L_{Q6} p`, L = 6-regular cubical graph Laplacian | Hodge diagnostic |

**Deliberately NOT implemented yet** (spec'd, not claimed):
learned edge transports on the Q6 graph (the #1430 object), the
Bochner–Weitzenböck decomposition for the new Laplacian, deep or
iterated architectures. The scaffold exists to make the *protocol*
executable end-to-end before any architectural claim.

## 3. Weitzenböck caveat (explicit)

PR #1431 proved `A = B + F` with `F = 0`, `B = A` for the Q6
Laplacian built from **Levi-Civita orthogonal degree-zero
transports**. That identity does **not** transfer automatically to
(i) learned non-orthogonal restrictions, (ii) the product-of-experts
posterior, or (iii) the gated transition operator. Any future
Bochner–Weitzenböck claim for this network requires a fresh
derivation for the specific operator, with the curvature term
identified — `EXACT` only for the class actually analysed.

## 4. Benchmark protocol (pre-registered)

Four models, identical splits, change-gated evaluation:

| # | Model | What it isolates |
|---|---|---|
| M0 | persistence | trivial floor (≈0.887 all-transition acc; 0 on changes) |
| M1 | marginal product of per-channel stats | independence baseline |
| M2 | joint Markov(1) on Q6 states | state-only dynamics |
| M3 | gated Markov (change-only training) | the #1432 winner |
| M4 | **Q6 Dynamic Binocular Sheaf** (this spec) | learned restrictions + coherence + gate |

- **Split**: participant/cluster-held-out (synthetic: cluster id;
  GazeBaseVR: subject key — same discipline as #1432, no leakage).
- **Primary metric**: accuracy + log-loss on **change-only**
  transitions (the #1432 lesson: persistence is trivial).
- **Secondary**: sheaf coherence (JS-divergence) — does the learned
  model reduce inter-ocular inconsistency vs the fixed certified map?
- **Ablations**: full Q6 (64) vs factored per-eye (8+8); 49-sector
  mass; gate on/off.
- **Negative control**: time-shuffled sequences — any gain must
  collapse toward the marginal baseline.

## 5. Status labels

- Architecture/encoding identities: `EXACT_CERTIFICATE` where
  applicable (zone→T map unchanged).
- All benchmark numbers: `NUMERIC` on declared ensembles.
- Physiological interpretation: `OPEN` — GazeBaseVR availability is
  not validation of Q6, and a better sheaf is not validation either.
- #1430 stands: if M4 does not beat M3/M2 honestly, that is the
  result to report.

## 6. Relation to the talk

Slide 16 currently compresses sheaf/D6/Weitzenböck into ~3.5 min.
This project is the concrete programme behind the "quale struttura
geometrica deve avere davvero un operatore" question — the closing
slide's third falsifiable test ("Markov order-2 e modelli temporali
più ricchi") is the first step of this benchmark.
