# Q6-REP-001: permutation-module and quotient audit

**Status: EXACT COMPUTATIONAL OBSERVATION (user-run GAP session); independent replay and module simplicity remain OPEN.**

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

**Important modular caveat:** the computations establish a short exact sequence, not a splitting:
\[
0\to\mathbf1^{\oplus4}\to R\to
(U_6^{\oplus2}\oplus V_6^{\oplus2}\oplus W_{36})\to0.
\]
Because the coefficient field has characteristic 2 and \(2\mid |G|=168^2\), Maschke's theorem does not guarantee semisimplicity. It is therefore **not established** that
\[
R\cong\mathbf1^{\oplus4}\oplus U_6^{\oplus2}
\oplus V_6^{\oplus2}\oplus W_{36}.
\]
The splitting question remains OPEN.

The `Decompose` routine in the inspected `reps` source is exploratory (its own documentation qualifies the outputs as “probably indecomposable”). The reported endomorphism and Hom-space calculations strengthen the classification of the returned summands, but a standalone reproducible certificate and an independent invariant-subspace search are still needed.

## Epistemic status

- **EXACT COMPUTATIONAL OBSERVATION (user-run):** dimensions, fixed-space dimensions, Hom dimensions, and ranks reported above, computed over \(\mathbb F_2\).
- **SUPPORTED STRUCTURAL CONCLUSION:** the returned quotient components form two isomorphism pairs and one distinct 36-dimensional component; all five are indecomposable if the reported HomBasis calculations are correct.
- **OPEN:** simplicity of the components; splitting of the short exact sequence; a pinned standalone replay with GAP version, exact `reps` source checksum, and committed executable module-audit script.
- **NOT CLAIMED:** an irreducible decomposition of the original 64-dimensional module.
