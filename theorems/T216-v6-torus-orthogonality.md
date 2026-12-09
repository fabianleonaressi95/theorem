# T216 — V6 channel vs torus cohomology: ORTHOGONAL

Script: `scripts/audit_q6_t216_v6_torus.py`
Data: `audits/Q6_T216_V6_TORUS.json`

## Method

Character chi_V6 of the 6-dim channel subspace (T201
intertwiner top-6 singular subspace of vertex functions)
computed under all 4608 elements of G0=(B3xB3)Z2 via the
vertex permutation action.  Multiplicity in each
H^k(T^6)=Lambda^k R^6 via class-sum inner product.

## Validation

- chi_V6 norm: (1/|G|) sum |chi|^2 = 1.0 -> V6 is a
  genuine IRREDUCIBLE character (consistent with T201).
- Overlap with chi_v11 = 1.0 -> V6 sits exactly once in
  the mixed sector, as T201 states.  Alignment verified.

## Result: ZERO multiplicity everywhere

```
multiplicity of V6-isotypic content in H^k(T^6):
  k=0..6: all 0.0
```

The six-dimensional channel does NOT appear in ANY graded
piece of the torus cohomology.  H*(T^6) decomposes into
G0-irreps that exclude the V6 irrep entirely.

## Interpretation

This is the representation-theoretic form of the earlier
structural orthogonality (T206-W2b/W6/W7):

- On the ball: V6 lives in ker d3 = im d4, killed by every
  coboundary/cocycle probe.
- On the torus: V6 is invisible to H*(T^6) because its
  irrep is absent from Lambda*R^6.

The channel and the throat/Lefschetz class coexist on the
same carrier and the same symmetry group, but in
ORThogonal isotypic sectors.  Any future coupling must be
non-equivariant -- i.e., mediated by a metric or operator
that breaks G0, which is exactly the missing star/dual
structure of T207-T208.

## Status of the Adiprasito question

The Lefschetz structure exists and is canonical (T212-215).
The distinguished channel exists and is irreducible (T201,
re-certified here).  They are symmetry-orthogonal: the
"distinguished role" the question hoped for is NOT realized
at the level of G0-equivariant cohomology.  Remaining
possibilities: (a) coupling through the PSU metric
(non-equivariant), (b) a different complex where V6's
irrep appears in cohomology, (c) accept orthogonality as
the theorem -- the two structures are complementary facets
of the same geometry.
