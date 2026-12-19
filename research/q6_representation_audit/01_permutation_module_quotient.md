# Q6-REP-001: permutation-module and quotient audit

**Status: EXACT COMPUTATIONAL OBSERVATION (user-run GAP session); splitting is certified, module simplicity remains OPEN.**

## Scope and action

Let
\[
G=GL(3,2)\times GL(3,2)
\]
act independently on
\[
X=\mathbb F_2^3\times\mathbb F_2^3,
\qquad |X|=64.
\]
The four orbits have sizes \(1,7,7,49\). Let \(R=\mathbb F_2[X]\) be the associated 64-dimensional permutation module over \(\mathbb F_2\).

The session used Peter Webb's GAP `reps` source (loaded locally by the user from https://www-users.cse.umn.edu/~webb/GAPfiles/reps) and GAP's permutation representation constructor. The user executed the commands and supplied the terminal output; this repository note records that run. The GAP version and a source checksum were not recorded, so this is not yet a fully pinned replay artifact.

## Recorded computations

The permutation representation was constructed as `R64`. The user reported:

- `R64.dimension = 64`;
- `Length(FixedPoints(R64)) = 4`.

The four fixed vectors are the orbit-constant functions, supported on the four orbits. Let `fp := FixedPoints(R64)` and define:

```gap
Inv := SubmoduleRep(R64, fp);;
Q := QuotientRep(R64, fp);;
```

Reported output:

```text
Inv.dimension = 4
Length(FixedPoints(Inv)) = 4
Q.dimension = 60
Length(FixedPoints(Q)) = 0
```

Thus the session identifies the short exact sequence
\[
0\longrightarrow Inv\longrightarrow R\longrightarrow Q\longrightarrow0,
\]
where \(Inv\cong\mathbf1^{\oplus4}\), and \(Q\) has no fixed vectors.

The user then ran:

```gap
decInv := Decompose(Inv);;
decQ := Decompose(Q);;
List(decInv, Length);
List(decQ, Length);
```

Reported dimensions:

```text
decInv: [ 1, 1, 1, 1 ]
decQ:   [ 6, 6, 6, 6, 36 ]
```

Each quotient component was reconstructed as a representation:

```gap
compsQ := List(decQ, b -> SubmoduleRep(Q, b));;
List(compsQ, r -> r.dimension);
List(compsQ, r -> Length(FixedPoints(r)));
List(compsQ, r -> Length(HomBasis(r,r)));
```

Reported output:

```text
dimensions:             [ 6, 6, 6, 6, 36 ]
fixed-space dimensions: [ 0, 0, 0, 0, 0 ]
endomorphism dimensions:[ 1, 1, 1, 1, 1 ]
```

The pairwise intertwiner dimensions were:

```text
[ [ 1, 0, 0, 1, 0 ],
  [ 0, 1, 1, 0, 0 ],
  [ 0, 1, 1, 0, 0 ],
  [ 1, 0, 0, 1, 0 ],
  [ 0, 0, 0, 0, 1 ] ]
```

Finally, bases for the two nonzero off-diagonal Hom spaces were checked:

```gap
h14 := HomBasis(compsQ[1], compsQ[4]);;
h23 := HomBasis(compsQ[2], compsQ[3]);;
List(h14, RankMat);  # [ 6 ]
List(h23, RankMat);  # [ 6 ]
```

Since these maps are between 6-dimensional spaces and have rank 6, they are isomorphisms. Hence, for the five summands returned by `Decompose(Q)`:

\[
C_1\cong C_4,\qquad C_2\cong C_3.
\]

The vanishing cross-Hom spaces distinguish these two 6-dimensional isomorphism types and the 36-dimensional component from one another.

## Interpretation and limitations

The decomposition returned for the quotient can be written, with the summands labelled by the returned bases, as

\[
Q\cong U_6^{\oplus2}\oplus V_6^{\oplus2}\oplus W_{36},
\]
where \(U_6\not\cong V_6\), and the 36-dimensional summand is not isomorphic to either 6-dimensional type. The one-dimensional endomorphism spaces imply that each of these five returned components is **indecomposable**: a nontrivial direct-sum decomposition would produce a non-scalar idempotent endomorphism. This does **not** prove that any component is simple/irreducible.

**Splitting certificate (user-run GAP session):** reconstruct the inclusion matrix `inc` from the four orbit-indicator basis vectors and compute `p := TransposedMat(inc)`. The user verified:

```text
DimensionsMat(inc) = [ 4, 64 ]
DimensionsMat(p)   = [ 64, 4 ]
p = TransposedMat(inc)                         true
RankMat(inc) = RankMat(p) = 4
inc * p = IdentityMat(4, GF(2))                 true
64 - RankMat(p) = 60
```

The four orbits have sizes \(1,7,7,49\), all odd and pairwise disjoint. Thus the Gram matrix of their indicator vectors is diagonal with those orbit sizes on the diagonal; over \(\mathbb F_2\), it is exactly \(I_4\). This gives an explicit equivariant retraction \(p:R\to Inv\) with \(p\circ i=I_{Inv}\). Consequently the short exact sequence splits:
\[
R\cong Inv\oplus\ker(p),\qquad \ker(p)\cong Q.
\]
In particular,
\[
R\cong\mathbf1^{\oplus4}\oplus
U_6^{\oplus2}\oplus V_6^{\oplus2}\oplus W_{36},
\]
where this is a decomposition into the five returned **indecomposable** quotient summands, not yet an irreducible decomposition. Maschke's theorem is not being invoked; its usual semisimplicity criterion does not apply because the characteristic is 2 and \(2\mid |G|=168^2\).

The `Decompose` routine in the inspected `reps` source is exploratory (its own documentation qualifies the outputs as “probably indecomposable”). The reported endomorphism and Hom-space calculations support indecomposability of the returned summands, but do not prove simplicity/irreducibility. An independent invariant-subspace search and a pinned standalone replay remain OPEN.

## Epistemic status

- **EXACT COMPUTATIONAL OBSERVATION (user-run):** dimensions, fixed-space dimensions, Hom dimensions, and ranks reported above, computed over \(\mathbb F_2\).
- **SUPPORTED STRUCTURAL CONCLUSION:** the returned quotient components form two isomorphism pairs and one distinct 36-dimensional component; all five are indecomposable if the reported HomBasis calculations are correct.
- **EXACT COMPUTATIONAL CERTIFICATE (user-run):** the inclusion/retraction matrices satisfy \(p=i^T\), \(ip=I_4\), and \(\operatorname{rank}(p)=4\); hence the short exact sequence splits and \(Q\cong\ker p\).
- **OPEN:** simplicity/irreducibility of the 6- and 36-dimensional indecomposable summands; a pinned standalone replay with GAP version and exact `reps` source checksum; an independent invariant-subspace search.
- **NOT CLAIMED:** an irreducible decomposition of the original 64-dimensional module.


## Explicit retraction matrix and orbit-parity certificate

The user subsequently reconstructed the inclusion from the orbit-indicator basis and obtained the retraction as its transpose:

```gap
vsInv := VectorSpace(GF(2), fp, [1..64]*Zero(GF(2)));;
baseInv := Basis(vsInv, fp);;
inc := BasisVectors(baseInv);;
p := TransposedMat(inc);;
```

The same retraction was independently recovered from the previously computed Hom basis. With `hRI := HomBasis(R64, Inv)`, the restriction matrices `inc * hRI[j]` admit the identity as a linear combination. The reported coefficient vector was:

```text
[ 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1 ]
```

Here `1` denotes `Z(2)^0` and `0` denotes `0*Z(2)`. Thus, for the ordering of `hRI` in that GAP session:

```gap
coeff := SolutionMat(TransposedMat(restrVectors), Flat(id4));;
p := Sum(List([1..Length(hRI)], j -> coeff[j] * hRI[j]));;
```

The user reported the following exact checks:

```text
DimensionsMat(inc) = [ 4, 64 ]
DimensionsMat(p)   = [ 64, 4 ]
p = TransposedMat(inc)                         true
RankMat(inc) = 4
RankMat(p) = 4
inc * p = IdentityMat(4, GF(2))                 true
64 - RankMat(p) = 60
```

The displayed matrix `p` has one 1 in each row, selecting the orbit containing that configuration. The inclusion rows are the four disjoint orbit-indicator vectors. Therefore `inc * TransposedMat(inc)` is diagonal with entries equal to the four orbit sizes. Since those sizes are (1,7,7,49), this diagonal matrix is (I_4) over (GF(2)). The retraction is consequently explained directly by orbit parity, in addition to the Hom-space construction.

A compact reproducibility check is:

```gap
Print(p = TransposedMat(inc), "\\n");
Print(inc * p = IdentityMat(4, GF(2)), "\\n");
Print(RankMat(p), "\\n");
Print(64 - RankMat(p), "\\n");
```

This records the explicit matrix identity without hard-coding a 64-by-4 printout whose rows are fully determined by the four orbit indicators.


## MeatAxe composition-factor audit (user-run GAP session)

The user subsequently tested the five returned summands with the `IsIrreducibleRep`, `IsAbsolutelyIrreducibleRep`, and `ProperSubmodule` routines from Peter Webb's `reps` source, which delegate to MeatAxe. The reported results for the five original summands were:

```text
IsIrreducibleRep(compsQ):           [ false, false, false, false, false ]
IsAbsolutelyIrreducibleRep(compsQ): [ false, false, false, false, false ]
Length(ProperSubmodule(compsQ)):    [ 3, 3, 3, 3, 9 ]
```

For the first four 6-dimensional summands, the proper invariant submodules and corresponding quotients both have dimension 3. All eight 3-dimensional modules were reported irreducible:

```text
dimensions of submodules: [ 3, 3, 3, 3 ]
dimensions of quotients:  [ 3, 3, 3, 3 ]
irreducibility of submodules: [ true, true, true, true ]
irreducibility of quotients:  [ true, true, true, true ]
```

The 36-dimensional summand was resolved recursively. The user reported:
- a 9-dimensional proper submodule, irreducible;
- a 27-dimensional quotient, with a 9-dimensional proper submodule that is irreducible;
- the resulting 18-dimensional quotient, with a 9-dimensional proper submodule and a 9-dimensional quotient, both irreducible.

Thus the composition-factor dimensions of the 36-dimensional summand are exactly \(9,9,9,9\). The checks on the final 18-dimensional stage were:

```text
sub9.dimension = 9
quot9.dimension = 9
IsIrreducibleRep(sub9), IsIrreducibleRep(quot9): true, true
IsAbsolutelyIrreducibleRep(sub9), IsAbsolutelyIrreducibleRep(quot9): true, true
Length(ProperSubmodule(sub9)), Length(ProperSubmodule(quot9)): 0, 0
```

The 9-dimensional submodule of the 27-dimensional quotient was also reported absolutely irreducible. At this stage, absolute irreducibility remained untested for the first 9-dimensional submodule of the original 36-dimensional summand and for all eight 3-dimensional factors.

The user then assembled the 12 simple factors into:
```gap
simple3 := Concatenation(subQ{[1..4]}, quotQ{[1..4]});;
simple9 := [subQ[5], sub27, sub9, quot9];;
```
The reported dimensions were `[3,3,3,3,3,3,3,3]` and `[9,9,9,9]`. Pairwise Hom-space dimensions were:

```text
H3 =
[ [1,0,0,1,0,0,0,0],
  [0,1,1,0,0,0,0,0],
  [0,1,1,0,0,0,0,0],
  [1,0,0,1,0,0,0,0],
  [0,0,0,0,1,0,0,1],
  [0,0,0,0,0,1,1,0],
  [0,0,0,0,0,1,1,0],
  [0,0,0,0,1,0,0,1] ]

H9 = identity matrix of size 4.
```

For the four nonzero off-diagonal Hom spaces in `H3`, the reported basis-map ranks were all 3:
```text
1 -> 4: [3]
2 -> 3: [3]
5 -> 8: [3]
6 -> 7: [3]
```
No nonzero off-diagonal Hom spaces were found among the four 9-dimensional factors. Since all 12 factors had already been tested simple, a nonzero homomorphism between two of them is an isomorphism. The Hom data therefore identifies exactly four isomorphism classes among the 3-dimensional factors, each occurring twice, and four pairwise non-isomorphic 9-dimensional factors, each occurring once.

Finally, the user reported:
```text
IsAbsolutelyIrreducibleRep(simple3): [true,true,true,true,true,true,true,true]
IsAbsolutelyIrreducibleRep(simple9): [true,true,true,true]
```
Thus **all 12 composition factors are absolutely irreducible over GF(2)**. In particular, this resolves the previous untested status for the first 9-dimensional factor and all eight 3-dimensional factors.

The resulting composition-factor dimension count for the 60-dimensional quotient is:

\[
Q:\quad 8\text{ factors of dimension }3
\quad+\quad4\text{ factors of dimension }9,
\]
or
\[
60=8\cdot3+4\cdot9.
\]

This is a complete composition-factor profile, including dimensions, isomorphism classes, and multiplicities, for the five returned indecomposable summands, as reported by the MeatAxe and Hom-space tests. The exact submodule bases and a pinned replay script/source version have not yet been archived, so the recorded computation is not yet an independently replayable certificate.

## Updated epistemic status

- **EXACT COMPUTATIONAL OBSERVATION (MeatAxe, user-run):** all five returned indecomposable summands are reducible; recursive proper-submodule/quotient tests give the composition-factor dimension profile \(3^8+9^4\), with all 12 factors reported irreducible.
- **EXACT COMPUTATIONAL OBSERVATION (user-run MeatAxe/Hom tests):** the 12 composition factors are absolutely irreducible over GF(2); among them there are four pairwise non-isomorphic 3-dimensional simple modules, each with multiplicity 2, and four pairwise non-isomorphic 9-dimensional simple modules, each with multiplicity 1.
- **OPEN:** pinned standalone replay with GAP version and exact `reps` source checksum; independent invariant-subspace verification.
- **NOT CLAIMED:** a semisimple/irreducible direct-sum decomposition of the original 64-dimensional module.


## Identification of the four 3-dimensional simple types (user-run GAP session)

The user constructed four 3-dimensional candidate representations of
\[
G=GL(3,2)_L\times GL(3,2)_R:
\]
- `natL`: natural representation on the left factor, trivial on the right;
- `dualL`: contragredient representation on the left factor, trivial on the right;
- `natR`: trivial on the left factor, natural on the right;
- `dualR`: trivial on the left factor, contragredient on the right.

The left and right generator matrices were extracted from the corresponding 8-point actions. The user checked that both ordered pairs of matrices agree with the chosen standard `glgens` in the same generator order. The dual matrices were constructed as
`TransposedMat(g^-1)`. The four candidate modules were each reported irreducible and absolutely irreducible:

```text
List(candidates, IsIrreducibleRep):
[ true, true, true, true ]

List(candidates, IsAbsolutelyIrreducibleRep):
[ true, true, true, true ]
```

Using the `HomBasis` operation exposed by `GroupRepOps`, the user computed
`DimHom(simple3[i], candidates[j])`. The resulting matrix (rows in the order
`simple3[1..8]`; columns in the order `[natL, dualL, natR, dualR]`) is:

```text
[ [ 0, 0, 0, 1 ],
  [ 0, 1, 0, 0 ],
  [ 0, 1, 0, 0 ],
  [ 0, 0, 0, 1 ],
  [ 0, 0, 1, 0 ],
  [ 1, 0, 0, 0 ],
  [ 1, 0, 0, 0 ],
  [ 0, 0, 1, 0 ] ]
```

The column multiplicities are `[2,2,2,2]`. Since the eight source modules and all four candidates are absolutely irreducible, each nonzero Hom space identifies an isomorphism. The observed assignments are therefore:

| Simple factors | Candidate | Identification |
|---|---|---|
| `simple3[1]`, `simple3[4]` | `dualR` | right-factor dual |
| `simple3[2]`, `simple3[3]` | `dualL` | left-factor dual |
| `simple3[5]`, `simple3[8]` | `natR` | right-factor natural |
| `simple3[6]`, `simple3[7]` | `natL` | left-factor natural |

Thus the four 3-dimensional simple isomorphism classes in the recorded composition
series are identified with
\[
T_L,\quad T_L^*,\quad T_R,\quad T_R^*,
\]
each occurring with multiplicity two. This gives a concrete representation-theoretic
identification of the four classes; it does not assert that the 60-dimensional
quotient is semisimple or a direct sum of these simple modules and the 9-dimensional
factors.

**Epistemic status:** EXACT COMPUTATIONAL OBSERVATION from the user-run GAP
`DimHom` matrix and absolute-irreducibility tests. The result is not yet a pinned,
independently replayable certificate: the GAP version, exact `reps` source checksum,
and complete candidate-construction transcript still need to be archived. The
generator-order checks and the reported candidate irreducibility tests are part of
the recorded evidence.

## Reconciliation update — full 36D tensor intertwiner (2026-12-19)

This section supersedes earlier status sentences in this historical note that
said the 36D tensor replay had not yet been performed, or that its matrix had
not yet been archived. Those statements described the earlier checkpoint and
are no longer current.

### Tensor-product identification

Let the five quotient components be the representations reconstructed from
the `Decompose(Q)` output. The recorded factor-supported 6D components are
`compsQ[2]` (left-supported) and `compsQ[1]` (right-supported). Set

```gap
UL := compsQ[2];;
UR := compsQ[1];;
W36 := compsQ[5];;
U36 := TensorProductRep(UL, UR);;
```

In the user's GAP 4.11.1 replay, the Hom-space computation returned

```text
dim_Hom_W36_U36 = 1
Hom_basis_ranks = [ 36 ]
intertwiner_rank = 36
generator_equations = [ true, true, true, true ]
All generator equations hold = true
```

The Hom space is one-dimensional and its nonzero basis map has full rank.
Consequently the computed map is an isomorphism of representations:
[
W_{36}\cong U_L\boxtimes U_R.
]
This is an exact finite-field computational conclusion for the supplied
representations and generator ordering. It is not a Lean proof.

### Archived matrix and provenance

The resulting matrix is archived in `research/q6_representation_audit/scripts/` as
[`Q6_REP_001_intertwiner_P.g`](scripts/Q6_REP_001_intertwiner_P.g). It defines
`Q6_P` as a 36-by-36 matrix over GF(2), in GAP syntax.

- Byte length: **11,185**
- SHA-256: `5278ceae2dd036226f4eb6df607befa5cd5f856bbe8b4d2390d3bf014a54a21e`
- Git blob SHA-1: `2a4a027eecaee19f7c22850f033016377e291f00`
- GAP version reported by the successful replay: **4.11.1**
- Webb `reps.g` SHA-256 checked by the launcher:
  `d2f421ff61f5f9c6fe7544d762c0b2560dc2d9a5a8cc8ad6ac644ab7172647f8`
- Replay terminal status: `PASS_FULL_36D_TENSOR_ISOMORPHISM`

The archived matrix's Git blob SHA-1 was matched against the supplied local
file; its SHA-256 was computed over the exact 11,185 archived bytes.

### Reproducibility status after repository reorganization

The successful GAP 4.11.1 run was executed by the user and its terminal results are recorded above. The current reorganized `main` tree contains the matrix artifact at `research/q6_representation_audit/scripts/`, but does not currently contain the earlier standalone launcher or GAP audit source. Thus this PR records the exact computational observation and archived matrix; it does not claim that the replay can be rerun from the current checkout without restoring those source files.

### Updated epistemic status

- **EXACT COMPUTATIONAL OBSERVATION — PASSED REPLAY:** the user-run GAP 4.11.1
  computation gives a one-dimensional Hom space, a rank-36 intertwiner, and
  four satisfied generator equations. Hence the computed modules
  \(W_{36}\) and \(U_L\boxtimes U_R\) are isomorphic.
- **ARCHIVED EXACT DATA:** the 36-by-36 matrix is present in the repository
  root with the byte-level SHA-256 recorded above.
- **NOT CLAIMED:** a Lean/formal proof, an independent CI replay, or
  semisimplicity of the 64-dimensional permutation module.
- **OPEN:** a separately implemented matrix checker and a fully self-contained
  bundle pinning every generator/module input and the complete construction
  transcript.
