# T345 — Finite exact search over rational sections

## Mathematical setup

For the T341 integral map (P:\mathbb Z^{15}\to\mathbb Z^9), a rational
right inverse is a matrix (R\in M_{15,9}(\mathbb Q)) with (PR=I_9).
All such sections form an affine space of dimension (6\cdot9=54).

T343 selected the zero-free-parameter Gauss–Jordan section. T345 searches
a finite, explicitly specified family: for each of the nine columns,
enumerate all (3^6=729) integer assignments in the cube
\([-1,1]^6) to that column's six free parameters. Select a denominator-minimizing
candidate for each column, with deterministic lexicographic tie-breaking,
then assemble the nine selected columns.

## Exact checks

- Reconstruct the original integral pairing matrix through T343.
- Verify exactly (PR=I_9) for the assembled section.
- Compute each column denominator and the common denominator.
- Compute the finite-index overlattice index by exact HNF.
- Compare with the T343 zero-parameter section.
- Evaluate the diagonal subfamily where all 54 free parameters equal -1, 0, or 1.

## Epistemic boundary

**EXACT_CERTIFICATE:** exhaustive enumeration of the stated finite search
box, exact rational identities, and exact HNF/index calculations.

**NOT PROVED:** global minimality over all rational sections. The parameter
search is bounded and does not exhaust \(\mathbb Q^{54}\).

**OPEN:** whether the prime 11 can be eliminated by an arbitrary rational
section, whether an optimal section is unique, and whether a geometric or
functorial choice exists. No geometric canonicity is inferred.
