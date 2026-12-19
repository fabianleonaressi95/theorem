# Q6-REP-001 — permutation module and quotient: replay record (2026-12-19)

**Status:** EXACT COMPUTATIONAL OBSERVATION (user-run GAP session); mathematical interpretation qualified below.  
**Repository branch:** `research/q6-representation-audit`  
**Field:** \\(\mathbb F_2\\)

## 1. Scope and conventions

Let \\(H=GL(3,2)\\), \\(G=H\times H\\), and
\\[
X=\mathbb F_2^3\times\mathbb F_2^3,\qquad |X|=64.
\\]
The action is the product action on the two coordinates. Let
\\[
R=\mathbb F_2[X]
\\]
be the 64-dimensional permutation module. The orbit-indicator fixed submodule is denoted by \\(Inv\\), and
\\[
Q=R/Inv.
\\]

The GAP construction used row-vector right actions and the four generators of the direct product. The reconstructed permutation group had order 28224, with generator orders `[2,3,2,3]` and orbit sizes `[1,7,7,49]`. The representation was built with the local Peter Webb `reps.g` implementation at `/home/fabianleo/gap-local/reps.g`.

This record reports the commands and outputs explicitly pasted from the user's GAP session on 2026-12-19. No claim is made that this repository commit itself executes GAP or independently reruns the session.

## 2. Module dimensions and fixed points

Construction and outputs:

- `Size(H) = 168`
- `Size(G64) = 28224`
- four action generators, of orders `[2,3,2,3]`
- orbit sizes on 64 points: `[1,7,7,49]`
- `R64.dimension = 64`
- `Length(FixedPoints(R64)) = 4`
- `Inv.dimension = 4`
- `Q.dimension = 60`
- `Length(FixedPoints(Inv)) = 4`
- `Length(FixedPoints(Q)) = 0`

The quotient is formed by:

```gap
Inv := SubmoduleRep(R64, fp);;
Q := QuotientRep(R64, fp);;
```

## 3. Equivariant splitting certificate

The four orbit-indicator basis vectors were assembled into `inc` (4×64), and the retraction matrix was set to `p := TransposedMat(inc)` (64×4).

Observed checks:

- `DimensionsMat(inc) = [4,64]`
- `DimensionsMat(p) = [64,4]`
- `RankMat(inc) = 4`
- `RankMat(p) = 4`
- `inc*p = IdentityMat(4,F)` is `true`
- `64-RankMat(p) = 60`

Equivariance was tested generator by generator:

```gap
eqChecks := [];;
for k in [1..4] do
    Add(eqChecks,
        R64.genimages[k] * p = p * Inv.genimages[k]);
od;;
Print("Equivariance checks = ", eqChecks, "\\n");
Print("All equivariant = ", ForAll(eqChecks, x -> x), "\\n");
```

Output:

```text
Equivariance checks = [ true, true, true, true ]
All equivariant = true
```

Thus the session supplies an explicit G-equivariant retraction of the 64-dimensional permutation module onto the 4-dimensional invariant submodule. In particular, the short exact sequence splits, and the complementary kernel has dimension 60, matching \\(Q\\). This is an explicit splitting certificate; it does not rely on Maschke's theorem (the characteristic divides \\( |G|=168^2\\)).

## 4. Decomposition of the 60-dimensional quotient

The user reran:

```gap
decQ := Decompose(Q);;
Print("Component dimensions = ",
      List(decQ, Length), "\\n");

compsQ := List(decQ, b -> SubmoduleRep(Q,b));;
Print("Reconstructed dimensions = ",
      List(compsQ, r -> r.dimension), "\\n");

Print("Endomorphism dimensions = ",
      List(compsQ, r -> Length(HomBasis(r,r))), "\\n");
```

Output:

```text
Component dimensions = [ 6, 6, 6, 6, 36 ]
Reconstructed dimensions = [ 6, 6, 6, 6, 36 ]
Endomorphism dimensions = [ 1, 1, 1, 1, 1 ]
```

The pairwise Hom-dimension matrix was:

```text
[ [ 1, 0, 0, 1, 0 ],
  [ 0, 1, 1, 0, 0 ],
  [ 0, 1, 1, 0, 0 ],
  [ 1, 0, 0, 1, 0 ],
  [ 0, 0, 0, 0, 1 ] ]
```

The nonzero off-diagonal Hom spaces are exactly between components 1 and 4, and between components 2 and 3. Representative maps in both indicated directions were tested for full rank:

```gap
RankMat(HomBasis(compsQ[1],compsQ[4])[1]);  # 6
RankMat(HomBasis(compsQ[2],compsQ[3])[1]);  # 6
```

Both outputs were 6. Hence the observed block decomposition has the isomorphism pattern
\\[
Q\cong C_1\oplus C_2\oplus C_3\oplus C_4\oplus C_5,
\qquad C_1\cong C_4,\quad C_2\cong C_3,
\\]
with dimensions `[6,6,6,6,36]`. The one-dimensional endomorphism spaces certify that each of these five reconstructed blocks is indecomposable: a nontrivial direct-sum decomposition would yield a non-scalar idempotent endomorphism. They do **not** certify simplicity.

## 5. Proper-submodule descent and composition-factor candidates

The MeatAxe helper `ProperSubmodule` was applied to the five indecomposable blocks:

```gap
properQ := List(compsQ, ProperSubmodule);;
List(properQ, Length);
```

Output:

```text
[ 3, 3, 3, 3, 18 ]
```

These are dimensions of bases returned for one proper submodule in each block (not counts of submodules). The corresponding submodules and quotients were reconstructed:

```gap
properMods := List([1..5], i ->
    SubmoduleRep(compsQ[i], properQ[i])
);;
quotQ := List([1..5], i ->
    QuotientRep(compsQ[i], properQ[i])
);;
List(properMods, r -> r.dimension);
List(quotQ, r -> r.dimension);
```

Both outputs:

```text
[ 3, 3, 3, 3, 18 ]
```

The quotient decomposition check:

```gap
decQuotQ := List(quotQ, Decompose);;
List(decQuotQ, d -> List(d, Length));
```

Output:

```text
[ [ 3 ], [ 3 ], [ 3 ], [ 3 ], [ 18 ] ]
```

The next descent found:

```gap
properNestedMods := List(properMods, ProperSubmodule);;
properNestedQuot := List(quotQ, ProperSubmodule);;
List(properNestedMods, Length);
List(properNestedQuot, Length);
```

Both outputs:

```text
[ 0, 0, 0, 0, 9 ]
```

Here `0` means the returned basis list was empty. For the fifth 18-dimensional submodule and fifth 18-dimensional quotient, a proper submodule of dimension 9 was returned.

The four 9-dimensional factors were then reconstructed:

```gap
M18 := SubmoduleRep(properMods[5],
    properNestedMods[5]);;
M18quot := QuotientRep(properMods[5],
    properNestedMods[5]);;
N18 := SubmoduleRep(quotQ[5],
    properNestedQuot[5]);;
N18quot := QuotientRep(quotQ[5],
    properNestedQuot[5]);;

factors9 := [M18, M18quot, N18, N18quot];;
List(factors9, r -> r.dimension);
```

Output:

```text
[ 9, 9, 9, 9 ]
```

Finally:

```gap
proper9 := List(factors9, ProperSubmodule);;
List(proper9, Length);
```

Output:

```text
[ 0, 0, 0, 0 ]
```

Thus the current replay found no nonzero proper submodule in any of these four 9-dimensional modules. The same empty-basis observation occurred for the eight 3-dimensional submodule/quotient candidates arising from the first four 6-dimensional blocks (four submodules and four quotients).

## 6. Current structural picture and epistemic limits

The observed composition-series dimension count is:

\\[
\underbrace{3+3}_{C_1}
+\underbrace{3+3}_{C_2}
+\underbrace{3+3}_{C_3}
+\underbrace{3+3}_{C_4}
+\underbrace{9+9+9+9}_{C_5}
=24+36=60.
\\]

Equivalently, the quotient has eight 3-dimensional factors and four 9-dimensional factors in the constructed filtrations:
\\[
60=8\cdot3+4\cdot9.
\\]

**What is established by this replay:** dimensions, explicit splitting and generator-wise equivariance, the five-block decomposition returned by `Decompose`, endomorphism dimensions, the two full-rank isomorphisms, the displayed Hom-dimension matrix, and the nested submodule/quotient dimensions.

**What is not yet upgraded to a formal certificate:** the current transcript used `ProperSubmodule` returning an empty basis as the irreducibility test for the 3D and 9D candidates. Before labelling all twelve factors as simple in the final register, run the direct predicates `IsIrreducibleRep` (and, if required, `IsAbsolutelyIrreducibleRep`) on the reconstructed factors and preserve their outputs. The current replay also does not repeat the historical pairwise isomorphism classification of the twelve composition factors.

No claim of absolute irreducibility, uniqueness of the chosen filtrations, or a complete module classification is made by this file. The result remains an exact computational observation tied to the reported GAP/MeatAxe session and the local `reps.g` implementation.

## 7. Immediate next verification

Run in the same GAP session:

```gap
simple3Candidates := Concatenation(
    List([1..4], i -> [
        SubmoduleRep(compsQ[i], properQ[i]),
        QuotientRep(compsQ[i], properQ[i])
    ])
);;

Print("3D irreducibility = ",
    List(simple3Candidates, IsIrreducibleRep), "\\n");
Print("3D absolute irreducibility = ",
    List(simple3Candidates, IsAbsolutelyIrreducibleRep), "\\n");

Print("9D irreducibility = ",
    List(factors9, IsIrreducibleRep), "\\n");
Print("9D absolute irreducibility = ",
    List(factors9, IsAbsolutelyIrreducibleRep), "\\n");
```

Preserve the complete output before upgrading the epistemic status of the twelve factors.
