# T276-S implementation — T225 cellular action and H2 module

The exact Python audit builds the four adjacent transpositions generating
S3 x S3, acts on relative cells C0,C1,C2 with orientation signs, checks
P0*d1=d1*P1 and P1*d2=d2*P2 over Z, constructs an integral basis of
ker(d2) from the existing unimodular pivot minor, induces the four
91-dimensional matrices, and checks the S3 x S3 relations.

The action is built on the cubical representative (K_6,A) underlying the
T225 chain groups. T225's chain-homotopy equivalence to the subdivision
(D,A_0) has not yet been shown equivariant.

## GAP comparison

The GAP adapter uses the four induced 91x91 H2 matrices and constructs
the 60-dimensional quotient of the 64-point permutation module by the
four orbit-constant vectors. Both are converted from column-coordinate
matrices to GAP's row-action convention. Integer coefficients are mapped
explicitly to Zero(GF(2)) or One(GF(2)).

It computes both Hom dimensions directly as exact nullities over GF(2).
For source generator matrices A_g and target generator matrices B_g,
a linear map X is equivariant exactly when A_g X = X B_g for every
generator. The adapter stacks these linear equations and obtains the
dimension of their common nullspace; it does not call GAP's ordinary
two-argument Hom operation on MeatAxe module records.

Run from repository root:

    python -m unittest tests.test_t276s_t225_h2_module -v
    python scripts/audits/t276s_t225_h2_module.py --gap scripts/audits/t276s_h2_generated.g
    gap -q -b scripts/audits/t276s_gap_hom_compare.g

The GAP invocation disables the interactive break loop so a runtime error
fails CI rather than leaving a false-success process exit. Hom dimensions
are certified only after the workflow completes with the printed values.

## Lefschetz: correct degree bookkeeping

The T225 input is a relative complex truncated at degree 2. It supplies
H_2(D,A_0), but it does not supply the complementary degree groups needed
for a classical Hard Lefschetz map. In particular, a 91x91 endomorphism
of H_2 is not, by itself, a Hard Lefschetz operator.

The existing T212 classical Hard Lefschetz audit and the C4 torus
Lefschetz audit remain separate prior results. They are references for
the method, not operators that can be transplanted onto T225. A genuine
relative Lefschetz test requires first extending the pair and its chain
complex through the relevant complementary degrees, defining a relative
cohomology class, and then checking the induced degree-raising maps.
Accordingly this bridge records Lefschetz as OPEN and does not fabricate
a same-degree operator.

## Epistemic status

- Existing T225 relative homology: EXACT_CERTIFICATE (pre-existing).
- New cellular action and induced H2 module: EXACT_INTEGER_AUDIT (CI required).
- GAP Hom comparison: EXACT_GF2_NULLSPACE (CI required).
- Equivariant subdivision equivalence: OPEN.
- Relative Hard Lefschetz extension: OPEN.
