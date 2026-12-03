# Q6 Cartan U1 — local comparison of the 3+1 pairing and the Palatini link gradient

**Date:** 3 December 2026  
**Base:** `main` @ `e1a386a11c55fc3431f7e122d11752c9768b04f7`  
**Scope:** one positively oriented 4-cell, `free=(0,1,2,3)`, `base=0`; default `LINKS` and `EDGE_COFRAMES`; the 80-term logarithm polynomial used by the implementation.

## Result

The implemented 3+1 pairing does **not** reproduce the Palatini link derivative on this representative cell.

For each missing direction `last`, the pairing chooses the complementary edge
`edge_start = base | sum(1 << axis for axis in triple)`, where `triple` consists of the other three cell directions. Therefore the edge starts at a vertex with at least three set bits. No edge `(0, 1 << b)` can occur in this pairing, independently of the values of the 3-cochain or of the six Lie-algebra generators:

[
K^{\mathrm{pair}}_{(0,2^b)}[X]=0
\quad (b=0,\ldots,5).
]

This support statement is exact for the current `pairing_3_1()` implementation, including when all 60 four-cells are selected.

The Palatini action, in contrast, depends on those origin links through face holonomies and through the parallel transports used to construct the cell coframes and based curvatures. On the selected cell, an independent numerical reimplementation of the repository's matrix-path, 80-term-log and cell-action formulas gives the following central-difference estimates for the left-trivialized directional derivatives of the four origin links in that cell. The repository-native reproduction snippet below is provided, but was not executed in a checked-out repository environment during this audit. Generator order is the repository's `lorentz_sl2_basis()`: boosts `(σ1/2, σ2/2, σ3/2)`, then rotations `(-iσ1/2, -iσ2/2, -iσ3/2)`.

| Origin link | Boost 1 | Boost 2 | Boost 3 | Rotation 1 | Rotation 2 | Rotation 3 |
|---|---:|---:|---:|---:|---:|---:|
| `(0,1)` | 0.508134719 | 0.503882716 | 0.491203727 | 0.000302835 | -0.002626498 | -0.001018451 |
| `(0,2)` | -0.500283350 | 0.001314229 | 0.001698232 | -0.004300351 | 0.489966835 | -0.504513939 |
| `(0,4)` | -0.006801121 | -0.499913455 | 0.004596806 | -0.494002059 | 0.010974395 | 0.505972268 |
| `(0,8)` | -0.000409411 | -0.004640828 | -0.497829841 | 0.497122312 | -0.496575482 | -0.000380425 |

For `(0,1)` in the first boost direction, the derivative was stable under central-difference steps:
- `h=1e-4`: 0.508134718956
- `h=1e-5`: 0.508134718948
- `h=1e-6`: 0.508134719020
- `h=1e-7`: 0.508134718955

Thus the pairing covector is zero in all six directions on this link, while the Palatini derivative is approximately 0.508134719 in the first boost direction. This is a concrete numerical mismatch on the stated default field and cell. The Palatini numbers are finite-difference checks of that independent reimplementation, not a new exact-arithmetic certificate or a CI result; they use the same finite 80-term logarithm polynomial and formulas as the repository action. The repository-native snippet below should be run to confirm the values directly against the checked-out modules.

## Reproduction

From the repository root:

```python
from audits import rgs_q6_link_cartan_feec as q
from audits import rgs_q6_cartan_analytic_variation as av

cells = (((0, 1, 2, 3), 0),)
key = (0, 1)
X = q.lorentz_sl2_basis()[0]

def S(h):
    links = q.perturb_link_values(q.LINKS, key, X, h)
    return av.action_value_on_cells(links, q.EDGE_COFRAMES, cells)

for h in (1e-4, 1e-5, 1e-6, 1e-7):
    print(h, (S(h) - S(-h)) / (2*h))
```

The exact zero of the 3+1 pairing follows directly from its edge-start construction; it does not require numerical evaluation of a 3-cochain.

## Interpretation and limits

1. **Refuted for this implementation:** the current `pairing_3_1()` cannot be the transpose of the Palatini link derivative on the representative cell, since their supports already disagree and the Palatini derivative is nonzero.
2. **Not refuted:** the possibility that a different, derived pairing — for example one including the complementary lower 3-faces with correctly transported orientations, or a sum of distinct curvature-variation and coframe-transport contributions — reproduces the action gradient.
3. **Still open:** the 2+2 comparison; a covariant discrete Stokes identity; the correct full-cell transpose; exhaustive comparison over all 60 cells and 192 links.
4. The result does not identify the link EL covector with face torsion. It only rules out the present 3+1 formula as the complete action-gradient pairing.

The next mathematical task is therefore not to tune a normalization of the existing 3+1 formula. It is to derive the full transpose of the implemented action variation, keeping separate the derivative of face holonomy/logarithmic curvature and the derivative of the transported coframes. Only after that derivation should a cubical Stokes formula be tested.
