# T276-S implementation — T225 cellular action and H2 module

The new Python audit builds the four adjacent transpositions generating
S3 x S3, acts on relative cells C0,C1,C2 with orientation signs, checks
P0*d1=d1*P1 and P1*d2=d2*P2 over Z, constructs an integral basis of
ker(d2) from the existing unimodular pivot minor, induces the four
91-dimensional matrices, and checks the S3 x S3 relations.

Run from repository root:
    python -m unittest tests.test_t276s_t225_h2_module -v
    python scripts/audits/t276s_t225_h2_module.py
    python scripts/audits/t276s_t225_h2_module.py --gap scripts/audits/t276s_h2_generated.g
    gap -q scripts/audits/t276s_gap_hom_compare.g

The GAP adapter builds the 60-dimensional quotient of the 64-point
permutation module by the four orbit-constant vectors, then attempts both
Hom computations. API compatibility with the installed Webb/reps package
must be confirmed by running it; no Hom dimensions are claimed here.

Lefschetz remains OPEN: no relative Lefschetz class has been specified.
The C4 torus operator is not automatically an operator on the T225 pair.
A future audit must take a geometrically defined 91x91 operator and verify
commutation with all four generators.

Epistemic status:
- Existing T225 relative homology: EXACT_CERTIFICATE (pre-existing).
- New cellular action and induced H2 module: OPEN / NOT YET RUN.
- GAP Hom comparison: OPEN / NOT YET RUN.
- Relative Lefschetz class/operator: OPEN.
