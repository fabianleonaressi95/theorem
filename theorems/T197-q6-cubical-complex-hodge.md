# T197 — Q6 as a cubical cell complex: which complex, and its Hodge theory

**Status:** audit complete (`scripts/audit_q6_cell_hodge.py` →
`audits/Q6_CELL_HODGE.json`). Answers items 1 and 2 of the
structural program: which simplicial/cellular complex Q6 actually
is, and what its combinatorial Hodge theory gives.

## 1. Which complex is Q6?

The carrier used in T190–T196 — 64 vertices, 192 edges, 240 square
faces — is the **2-skeleton of the 6-dimensional hypercube**, not
a simplicial complex and not the flag complex.

| complex | cells | verdict |
|---|---|---|
| cubical 6-cube (full) | f = (64,192,240,160,60,12,1) | χ = 1, contractible |
| cubical boundary | k ≤ 5 cells | χ = 0, ≃ S⁵ |
| **2-skeleton (our carrier)** | 64+192+240 | **b₂ = 111** |
| flag/clique complex | = graph only | max clique = 2 (no triangles in Q6!) |

Two consequences:

- **The flag complex collapses**: Q6 has no triangles, so any
  clique-based filling gives just the graph — useless for
  2-form physics.  The cubical complex is the only natural
  cellular structure.
- **The 2-skeleton is NOT contractible**: it has
  b₀ = 1, b₁ = 0, **b₂ = 111**.  Every square is a potential
  2-cycle; 111 independent homology classes survive because the
  160 three-cells that would kill them are absent.  The discrete
  curvature 2-form of T190 lives precisely in this 111-dimensional
  space — curvature is not a boundary artifact, it is genuine
  cohomology of the carrier actually used.

## 2 comp. Boundary maps and Hodge

Cubical boundary d_k with standard alternating-face incidence:
**d_{k−1}d_k = 0 exactly** (max entry 0.0, machine exact).

Ranks: rank d₁=63, d₂=129, d₃=111, d₄=49, d₅=11, d₆=1.
Betti numbers of the full 6-cube: b = (1,0,0,0,0,0,0) —
contractible, as required.

### 0-Laplacian spectrum — exact match

L₀ = d₁d₁ᵀ (graph Laplacian of Q6):

| eigenvalue | multiplicity | C(6,j) |
|---|---|---|
| 0 | 1 | C(6,0) |
| 2 | 6 | C(6,1) |
| 4 | 15 | C(6,2) |
| 6 | 20 | C(6,3) |
| 8 | 15 | C(6,4) |
| 10 | 6 | C(6,5) |
| 12 | 1 | C(6,6) |

Exact agreement — the spectral fingerprint of the hypercube,
including the middle eigenvalue 6 with multiplicity 20 = C(6,3).
Spectral gap λ₂ = 2 (Q6 is an expander family member).

## 3. What this means for the program

- **Cohomology is trivial only for the full cube**: all the
  interesting topology of the *carrier we simulate* sits in
  H₂ (dim 111).  The T190 holonomy is a 2-cochain; its cohomology
  class in H²(skeleton) is a well-defined, basis-independent
  object — a concrete next audit: project the curvature 2-form
  onto harmonic 2-forms (ker d₂ ∩ ker d₃* in the 2-skeleton,
  dim = 111 − rank d₂... precisely b₂ = 240 − rank d₂ = 111).
- **The 1+7+7+49 question (T199) gains context**: the
  decomposition is a *coordinate* splitting; the Hodge/Laplacian
  spectrum above is the symmetry-adapted one (hyperoctahedral
  B₆ irreps organize the eigenspaces by weight j).
- **Lefschetz (T198)**: on the contractible full cube HL is
  vacuous; on the 2-skeleton there is no middle-dimensional
  cohomology pairing for HL either (b₂ is the top nonzero group,
  but the complex isn't a manifold — HL needs Poincaré duality
  which fails: χ₂-sk = 112 ≠ 0... the honest statement is that
  no hard Lefschetz can hold on a non-closed complex).
