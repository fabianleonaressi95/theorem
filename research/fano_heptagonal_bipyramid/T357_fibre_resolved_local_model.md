# T357 — fibre-resolved local auxiliary variables

## Question

T356 shows that the fixed split-adjoint identity forces complete quotient
fibres into each positive block. T357 changes the modelling choice: instead
of compressing a fibre into one local block, retain each source lift as an
explicit auxiliary variable.

## Construction

For each degree (k=0,1,2), let (S_k) be the canonical cubical cells of
the 2-skeleton of the 6-cube. The quotient cellular map sends a
non-degenerate source cell to a target cell of Q3, with its orientation
sign. Define the resolved fibre over a target cell (	au) by
[
F_k(	au)={sigmain S_k:Delta_#(sigma)=pm	au}.
]
Each individual source cell (sigma) is retained as a separate auxiliary
coordinate. The resulting dimensions are exact:

| degree | target cells | lifts per target cell | retained variables |
|---:|---:|---:|---:|
| 0 | 8 | 8 | 64 |
| 1 | 12 | 16 | 192 |
| 2, non-degenerate | 6 | 32 | 192 |
| 2, degenerate | — | — | 48 |
| 2, total | — | — | 240 |

The 48 degenerate squares are not discarded from the source complex; they
are retained as additional vertical/fibre variables whose quotient image
is zero.

## Locality and exactness

The cellular boundary of each k-cell is supported only on its immediate
(k−1)-dimensional faces. The audit checks this support property directly
for all source edges and squares and checks (partial^2=0) on every
source square. It also checks the quotient chain-map identity cell by cell.

Thus the auxiliary-variable model is genuinely radius-one with respect to
the source cubical incidence graph: no boundary row reaches beyond a
codimension-one face. This is achieved by retaining the full Q6 cell
resolution, not by a smaller compressed representation.

## What this does and does not solve

- **PROVED / EXACT_CERTIFICATE:** fibre cardinalities 8, 16, 32; 48
  degenerate square variables; one-step boundary support; (partial^2=0);
  quotient chain-map compatibility.
- **NOT CLAIMED:** a reduced local metric on the quotient, an intertwining
  of Q6 and Q3 Hodge Laplacians, a map to the heptagonal bipyramid, or a
  Bochner–Weitzenböck curvature inequality.
- **Interpretation:** T357 gives a local *resolved* model, but it does not
  beat the T356 lower bound in variable count. It makes the fibre degrees
  of freedom explicit rather than hiding their required nonlocal coupling.

## Reproduction

```bash
python -m unittest discover -s research/fano_heptagonal_bipyramid -v
python research/fano_heptagonal_bipyramid/q6_fibre_resolution.py
```
