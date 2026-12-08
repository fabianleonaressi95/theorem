# T199 — Q6 Symmetry vs the 1+7+7+49 Decomposition

Audit of whether the rep×sign coordinate splitting is adapted to
the *effective* symmetry group of the embedded carrier, or merely
a coordinate artifact. Script: `scripts/audit_q6_symmetry_rep.py`;
data: `audits/Q6_SYMMETRY_REP.json`.

## 1. The isometry group is exactly B3 (order 48) — proven, not assumed

Two independent computations agree:

- All 48 signed permutation matrices (hyperoctahedral B3 ≅ S4×Z2)
  preserve the point set X: **48/48**.
- Exhaustive enumeration of the isometry group via congruent
  triangles + Kabsch Procrustes (both chiralities): exactly **48**
  isometries, **0 extra**, **0 missing** vs B3.

The embedded carrier has no symmetry beyond the hyperoctahedral
group. No accidental isometries.

## 2. Orbits: 8 + 24 + 24 + 8

| Orbit | Size | Shells |
|---|---|---|
| cap inner | 8 | {0} |
| middle A | 24 | {1,2,3} |
| middle B | 24 | {4,5,6} |
| cap outer | 8 | {7} |

The two caps are *isolated orbits*; the six middle shells merge
into two 24-orbits. This is the symmetry-level shadow of the
T193 radial ordering (caps = innermost levels) and of the T196
result that caps carry ~no chirality.

## 3. The ANOVA sectors ARE invariant — but they are not irreducible

Testing all 48 group elements on pure-sector test functions:

| Test function | Own sectors | Foreign-sector additions |
|---|---|---|
| rep-only δ_{k=1} | {00,10} | **0** |
| rep-only δ_{k=4} | {00,10} | **0** |
| sign-only δ_{s=1} | {00,01} | **0** |
| mixed (kr·ks) | {11} | **0** |

Every translate stays inside the function's own ANOVA sector
support. Mechanism: each group element acts as a **product
action** (k,s) ↦ (σ_M(k), τ_M(s)) — the rep permutation σ_M is
independent of s (rep points have all-positive coordinates) and
the sign permutation τ_M is independent of k. Hence the four
sector subspaces {00,10,01,11} are each G-invariant, and their
orthogonal direct sum 1+7+7+49 is a symmetry-adapted decomposition
of R^64 — *not merely a coordinate choice*.

## 4. But B3 has no 7-dimensional irrep

The permutation representation on the 64 vertices decomposes into
B3 = S4×Z2 irreps (character computation, verified
dim-check = 64):

```
V_perm = 4·(1+) ⊕ 4·(1'−) ⊕ 2·(2+) ⊕ 2·(2−)
       ⊕ 6·(3+) ⊕ 2·(3−) ⊕ 2·(3'+) ⊕ 6·(3'−)
```

Irrep dims of B3: {1,1,2,3,3}×{±} — maximum 3. **There is no
7-dimensional irrep**, so neither the rep-sector (7) nor the
sign-sector (7) nor the mixed sector (49) can be isotypic
components. The 1+7+7+49 splitting is a *coarse invariant
grading* respected by the group, finer structure than irreps but
coarser than the isotypic decomposition.

## 5. Verdict on point 4 of the structural program

- The decomposition is **compatible with the effective symmetry
  group**: all four ANOVA sectors are G-invariant subspaces.
- It is **not** the representation-theoretic decomposition: the
  true isotypic content is the B3 table above (8 irreps with
  multiplicities summing to 64).
- The "7" is not accidental — it is dim of the permutation rep of
  the sign octahedron / rep-shell orbit structure — but it is a
  *permutation-module* dimension, not an irrep dimension.

Consequence for the EM program: operators built to be
G-equivariant will respect the ANOVA grading automatically;
operators mixing sectors must break the product action
(e.g., rep↔sign coupling like the T196 chirality observable,
which lives in the 49-sector precisely because χ is *not*
G-invariant — it is a pseudoscalar).
