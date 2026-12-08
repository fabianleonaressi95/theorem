# T204 — Lefschetz existence audit: three obstructions, no HL found

**Status:** complete · **Script:** `scripts/audit_q6_t204_lefschetz.py` ·
**Audit:** `audits/Q6_T204_LEFSCHETZ.json`

Existence audit per the user's directive: test whether any
object supports a nontrivial Lefschetz structure — do not
presume one.

## A. Relative cohomology `H*(I⁶, K⁽²⁾)` — verified

Exact ranks confirm the user's deduction:

```
H^q(I⁶,K) = R^111  for q=3,   0 otherwise
```

(`H~²(K)=R¹¹¹` shifted by one; `H¹(K)=0` kills degree 2.)

**Consequence:** every Lefschetz map `L^r: H^{3-r} -> H^{3+r}`
has zero source or target for r>0; `L⁰=id` on H³.  Hard
Lefschetz holds **vacuously** — the pair carries no nontrivial
Lefschetz module.  `(I⁶,K⁽²⁾)` is NOT a candidate for
meaningful HL.

## B. Intersection pairing on `ker ∂₃` — vanishes

Candidate bulk pairing (the one T202 flagged as necessary):
algebraic intersection of cubical 3-cells.  `J[σ,τ] ≠ 0` iff
`S_τ = S_σ^c` (complementary free axes → unique shared vertex),
shuffle sign, summed over the 8 vertex variants.

```
rank J on C_3      = 20
rank of J|_{ker∂3} = 0      (49×49 matrix ~ 1e-30)
```

**The naive cubical intersection form vanishes identically on
the 49-dimensional kernel** — `ker ∂₃` is isotropic for this
pairing.  Either the kernel is genuinely Lagrangian-type
(codimension-111 inside the 160-dim middle space — plausible:
it is the "cycle" part while boundaries carry the pairing), or
the dual-cell bit convention needs revision.  Recorded as an
obstruction; alternative conventions deferred.

## C. Symplectic candidate `ω = dx₁dx₄+dx₂dx₅+dx₃dx₆` — exact on K

The standard Kähler form of the flat `I³×I³` product structure,
pulled back to a 2-cochain on the skeleton:

```
|c_ω| = 6.93,   residual mod im d1 = 8.4e-15  ->  [ω|_K] = 0
```

**ω restricts to an exact class on the carrier.**  Any
Lefschetz operator `L = [ω]⌣·` is therefore zero on
`H*(K⁽²⁾)`; combined with `(H²)²=0` (no 4-cells), ω-based HL is
impossible on the skeleton for two independent reasons.

## Summary table

| Candidate object | Metric | PD | HL | Verdict |
|---|---|---|---|---|
| `K⁽²⁾` skeleton | — | impossible (not pseudomanifold) | impossible (b1=0, no H⁶, ω exact) | dead end |
| `(I⁶,K⁽²⁾)` pair | flat product | relative version only | vacuous (H³ only) | no module structure |
| `ker∂₃` pairing | intersection J | — | J|ker = 0 | isotropic, needs different pairing |
| PSU two-sector | `g±=gc±gr` | to verify | to verify | **open — T205** |

## Conclusion

Three independent constructions fail to produce a nontrivial
Lefschetz structure on every object tried so far.  The metric
and Hodge star exist (T203-J), but **Lefschetz requires a
symplectic/Kähler class that survives in cohomology — and every
candidate class on the carrier is exact**.  The surviving
direction is the PSU two-sector geometry itself: `g± = gc ± gr`
may carry a non-exact 2-form (the throat area form) whose class
is nonzero precisely because the two sectors are glued — the
first place where a Lefschetz module could live.
