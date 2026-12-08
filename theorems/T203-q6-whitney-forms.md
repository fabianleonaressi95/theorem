# T203-Q6 — Whitney forms: the discrete/continuous bridge on I⁶

**Status:** complete · **Script:** `scripts/audit_q6_whitney.py` ·
**Audit:** `audits/Q6_WHITNEY.json`

## Construction

The Whitney map is the tensor product of interval Whitney maps.
A cubical basis cochain `cell = (S, fixed)` maps to the
polynomial differential form on `I⁶`

```
W(cell) = prod_{i notin S} lambda_i^{bit_i}(x_i)  dx_S ,
```

`lambda^1(x)=x`, `lambda^0(x)=1-x`, `dx_S` the wedge over the
sorted free axes.  Each Whitney form is a single monomial
(multilinear coefficient times a constant-coefficient form).

## Verification (the user's 5 steps)

1. **Conventions** — cells `(S,fixed)` identical to T197;
   boundary/coboundary matrices unchanged.
2. **de Rham diagram** — `d W(c) = W(delta c)` verified at random
   points on `C^1->C^2` and `C^2->C^3`: max error
   **1.8e-15**.  The Whitney map is a cochain map.
3. **Stokes / interpolation** — `W(basis cell)` integrated over
   its own face = 1, over any other same-dim face = 0, verified
   by exact Gauss quadrature: max error **0.0** (exact for these
   multilinear forms).
4. **Skeleton vs full cube** — `W` is defined on the full
   complex; skeleton cocycles extend canonically.  Since
   `H*(I^6) = R` (contractible), every closed Whitney form is
   exact — consistent with the T202 trivial cup algebra.  The
   nontrivial topology lives in `ker d3` / relative cohomology,
   where Whitney 3-forms give piecewise-multilinear
   representatives.
5. **The T201 six-dim channel** — `W_0: C^0 ->` multilinear forms
   on `I⁶` is an **isomorphism** (dim 64 = 2⁶): the ANOVA sector
   decomposition `1+7+7+49` transports verbatim to polynomial
   form.  The rank-6 source subspace of `V11` (pulled back
   through the T201 intertwiner) maps to a 6-dimensional space
   of multilinear polynomials with all singular values = 1.0 —
   an isometric embedding.  Explicit monomial characterization
   deferred to T203-J where Jitterbug geometry fixes a preferred
   basis.

## Status of the Q6 → PSU chain

| Step | Object | Status |
|---|---|---|
| Q6 discrete | cochains, sectors, T201 channel | done T197–T202 |
| Whitney | `W_k: C^k -> Omega^k`, de Rham map | **done T203** |
| Metric/Hodge | `star_g` on `I⁶` or Jitterbug family | open — T203-J |
| Duality | PD / Lefschetz on the correct space | open — T204 |
| PSU throat | matching conditions at `l=0` | open — T205 |

## Consequence

The discrete Q6 data now have a rigorous continuous
representative: every cochain is an explicit polynomial form,
the coboundary is the exterior derivative, and cohomology classes
are de Rham classes.  What remains for the PSU program is a
**metric** — the Jitterbug family `J(theta)` (T188: `Q6 =
Q3_sign square Q3_rep`, `Aut(Q3) = Oh` order 48; T189: embedding
exists, curvature/edge sectors complementary) is the natural
candidate to supply `g_{J(theta)}` and a primal-dual complex for
the Hodge star.
