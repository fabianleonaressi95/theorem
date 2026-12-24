# Fano–Singer incidence benchmark over `GF(2)`

**Status:** `EXACT_COMBINATORIAL` and `EXACT_LINEAR_ALGEBRA` certificate, pending repository/CI execution.

## Conventions

Points and lines are indexed by `Z/7Z`. Let `D={0,1,3}`; line `k` is `k+D`. The incidence matrix is

```
B[k,j] = 1 iff (j-k) mod 7 is in {0,1,3}.
```

All matrix arithmetic is over `GF(2)`. A vector in the right kernel is a parity selection of points meeting every line in an even number of selected points. This is a parity statement, not geometric non-incidence.

## Exact certificate

The standalone GAP script `scripts/audits/fano_singer_incidence_gf2.g`:

1. constructs and checks the explicit 7-by-7 incidence matrix;
2. enumerates all 128 vectors in `GF(2)^7` and computes the right kernel directly;
3. extracts a basis and checks the three displayed generators;
4. computes `rank(B)=4`, `dim ker(B)=3`, and `|ker(B)|=8`;
5. verifies the factorization
   `t^7-1=(t+1)(t^3+t+1)(t^3+t^2+1)`
   by polynomial arithmetic over `GF(2)), and checks irreducibility of both cubics;
6. checks that every row and column has weight three.

The kernel basis, in coordinate order 0 through 6, is

```
(1,0,1,1,1,0,0)
(1,1,1,0,0,1,0)
(0,1,1,1,0,0,1)
```

The script uses exhaustive enumeration for the right kernel, avoiding ambiguity about left-versus-right nullspace conventions in computer algebra APIs.

## Representation-theoretic interpretation

The regular permutation module is

`GF(2)[C7] ~= 1 direct_sum W3 direct_sum W3'`,

with the two nontrivial simple modules corresponding to the two irreducible cubic factors. Under the cyclic identification of point and line modules fixed by the indexing convention, the incidence map is multiplication by `1+t+t^3`. It is invertible on the trivial component, zero on the component corresponding to `t^3+t+t^3` (that is, `t^3+t+1`), and invertible on the other cubic component. Thus its module-wise behavior is `isomorphism direct_sum zero direct_sum isomorphism`.

This is an equivariant map between point and line permutation modules identified using the chosen Singer labels; it is not a claim that the 7-dimensional permutation representation itself has dimension reduced.

## Scope and exclusions

- The kernel consists of parity vectors (subsets modulo 2), not individual geometrically invisible points.
- `rank(B)=4` is specifically the rank over `GF(2)`; it must not be conflated with the rank over the integers or over `Q`.
- The ideal-theoretic orbital closure and the degree-one point-ideal defect are separate geometric certificates; this GAP script does not claim to verify them.
- No Q6 identification or general theorem about all Singer representations is asserted.

## Run

From the repository root, with GAP 4.11.1 or compatible:

```sh
gap -q scripts/audits/fano_singer_incidence_gf2.g
```

Expected leading output:

```
FANO_SINGER_GF2: PASS
rank(B) = 4
kernel dimension = 3
kernel cardinality = 8
```
