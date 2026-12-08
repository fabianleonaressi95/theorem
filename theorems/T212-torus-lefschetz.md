# T212 — Torus quotient T^6: cubical complex, classical
# Lefschetz, symmetry

Script: `scripts/audit_q6_t212_torus.py`
Data: `audits/Q6_T212_TORUS.json`

## LEVEL 1 — cubical orbit complex: VERIFIED

T^6 = I^6/(opposite faces).  The flip group (Z2)^6 acts on
the 704 cubical cells; orbits of k-cells are indexed by
free-axis sets S subset {0..5}, |S|=k.  Orbit boundary
computed from the ambient cubical boundary matrices:
every entry cancels pairwise (facet pairs along each free
axis land in the same orbit with opposite signs):

```
all_boundaries_zero = true,  max entry = 0.0
cell counts: 1, 6, 15, 20, 15, 6, 1  =  C(6,k)
=> H*(T^6) = Lambda* R^6   (exterior algebra)
```

## LEVEL 2 — classical hard Lefschetz: VERIFIED

H*(T^6) = exterior algebra on a1..a6.  For
omega = a1a2 + a3a4 + a5a6 (and two alternative pairings --
all give identical ranks):

```
L^{3-k}: H^k -> H^{6-k}   ISOMORPHISM for k=0,1,2,3
  k=0: rank 1   (1->1)
  k=1: rank 6   (6->6)
  k=2: rank 15  (15->15)
  k=3: rank 20  (20->20, L^0 = id)
```

Single L maps: L:H^0->H^2 injective, L:H^1->H^3 injective,
L:H^2->H^4 ISOMORPHISM (15->15), L:H^3->H^5 surjective.

This is the first VERIFIED hard Lefschetz structure in the
program -- on T^6 = (S^1)^6, the complex 3-torus.

## LEVEL 3 — symmetry: PARTIAL

G0=(B3xB3)Z2 acts on T^6: coordinate flips descend to
translations, permutations to torus diffeomorphisms.  On
H^1 = R^6_std the action is the signed-permutation defining
rep.  Character computation (chi of Lambda^k R^6 per group
element, inner products vs T201 stored characters):

- H^1 (dim 6): trace_identity = 2.0 -> splits as TWO
  inequivalent irreps (the two 3-dim sector factors,
  consistent with B3xB3 = sign-sector x rep-sector).
  Multiplicity vs chi_ker = 1.0.
- H^3 (dim 20): no overlap with chi_v11/chi_ker/sgn6.
- H^4: chi_v11 multiplicity 2/3 (non-integer -> chi_v11
  is a virtual/restricted character, interpret with care).

The 6-dim T201 channel does NOT appear verbatim in H*(T^6)
as computed; whether a twisted version embeds is OPEN.

## LEVEL 3b — Adiprasito face ring: OPEN

Theorem 9.2 of "Combinatorial Lefschetz Theorems Beyond
Positivity" applies to triangulated rational homology
manifolds via face rings + Artinian reductions -- a
DIFFERENT algebra from singular cohomology.  Building it
for T^6 requires a triangulation compatible with G0 and
the reduction data; documented, not attempted.

## What this means for the program

The dichotomy of T211 is escaped precisely by the quotient:
T^6 retains the cubical tensor product (it IS a product of
6 circles = 3+3 trigram factors) AND has full graded
cohomology.  Hard Lefschetz holds.  What is lost: the
throat equator was a feature of the BALL's interior level
sets; on T^6 the analogous object is a codim-1 subtorgus
family.  Whether the PSU throat class alpha_W survives
the quotient is the next question (T213 candidate).
