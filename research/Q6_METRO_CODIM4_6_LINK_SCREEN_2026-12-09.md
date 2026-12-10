# Q6 métro: higher-codimension link diagnostic

**Scope:** links of ambient faces of dimensions 2, 1 and 0, hence link dimensions 3, 4 and 5. This is a reproducible structural diagnostic, not a PL recognition theorem.

## What is enumerated

For each ambient face tau with dimension in {2,1,0}, reconstruct its link from the 6-simplices containing tau. Each link facet inherits the prefix label lambda(sigma) = minimum global tabula rank among the three republic vertices in sigma. For each distinct threshold, the script forms the selected top-dimensional link facets and records:

- codimension-one face incidences;
- connectedness of the selected-facet dual graph;
- whether a boundary face is present;
- the Euler characteristic of the selected simplicial subcomplex.

The implementation is exact and combinatorial. It does not use floating-point homology calculations.

## Interpretation

These data can expose branching, disconnected facet unions, closed proper subsets, and Euler-characteristic obstructions. They cannot establish that a selected complex is a PL ball or sphere. In dimensions three through five, that requires recognition of all lower-dimensional links, or another independently proved PL recognition certificate. Homology and Euler characteristic alone are insufficient.

The ambient face links themselves must also be checked as PL spheres; the fact that the ambient complex is intended to be a combinatorial S6 is not a substitute for checking each reconstructed link in a machine certificate.

## Reproducibility

- scripts/audits/q6_ambient_codim4_6_link_screen.py
- tests/test_q6_ambient_codim4_6_link_screen.py
- .github/workflows/q6-metro-codim4-6-link-screen.yml

The workflow prints the exact number of distinct threshold states and a histogram of structural outcomes. The test checks that all three strata are present and that the report does not claim PL recognition. No numerical outcome is claimed in this note until the workflow has completed.

## Open theorem obligations

1. Turn any favorable structural outcome into an all-face PL sphere/ball certificate.
2. Check lower-dimensional links recursively, including compatibility on every face.
3. Construct one actual codimension-zero PL métro U subset M, rather than treating ambient star unions as U.
4. Verify the métro regular-neighborhood, boundary and terminal-link conditions.
5. Compute the actual inclusion maps and certify the required injections through degree one.

Theorem 9.2 remains open.
