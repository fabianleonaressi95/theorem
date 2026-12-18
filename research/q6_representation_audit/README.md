# Q6 representation audit (Q6-REP-001)

**Status: OPEN / computational audit scaffold.** No representation-theoretic decomposition is claimed by this directory yet.

## Purpose

Audit the action of finite groups on the 64 vertices of
\[
Q_6 = \mathbb F_2^3 \times \mathbb F_2^3.
\]
The first checkpoint is the independent product action of
\(GL(3,2)\times GL(3,2)\). It should have four orbits, with sizes
\(1,7,7,49\), classified by whether each coordinate is zero.

This is an orbit statement, **not** a claim that the 64-dimensional
permutation module is a direct sum of irreducible modules.

## Why GAP Reps

Peter Webb's `reps` source defines concrete operations for finite-group
representations, including `Rep`, `PermGroupToRep`, `FixedPoints`,
`TensorProductRep`, `DualRep`, `SubmoduleRep`, `QuotientRep`,
`HomBasis`, `DimHom`, and `Decompose`. The source documents that
`SubmoduleRep` and `QuotientRep` expect invariant subspaces; the caller
must verify invariance. The `Decompose` documentation describes outputs as
"probably indecomposable", so computational output is not itself a proof.

Source: https://www-users.cse.umn.edu/~webb/GAPfiles/reps

## Reproducibility

Run the first checkpoint with GAP:

```sh
gap -q scripts/audits/q6_representation_audit.g
```

The script uses standard GAP functionality and does not silently assume that
the external `reps` file has been installed. A later checkpoint will load a
pinned copy of that source and record its checksum and GAP version.

## Planned checkpoints

1. **Orbit audit (this PR):** verify the four product-action orbits and the
   cardinality 64.
2. **Permutation module:** construct the 64-point permutation representation
   and record its character/fixed-space data over explicitly declared fields.
3. **Equivariant maps:** use `HomBasis` and `DimHom` to test intertwiner
   spaces between independently constructed modules.
4. **Subquotients and decomposition:** test invariant subspaces before
   applying `SubmoduleRep`, `QuotientRep`, or `Decompose`.
5. **Comparison groups:** distinguish the actions of (GL(3,2)), the
   Hamming-cube group (B_3), and their actual common subgroup; do not
   conflate groups of different orders or actions.
6. **Geometry/sheaf bridge:** only after the finite-group audit, test whether
   continuous binocular/vesica data admit an equivariant sampling map.

## Epistemic policy

- **PROVED:** mathematical proof independent of a particular run.
- **EXACT_CERTIFICATE:** finite exact computation with reproducible input and
  output, with the certificate independently checkable.
- **NUMERIC:** floating-point or heuristic output.
- **CONDITIONAL:** conclusion depends on stated hypotheses.
- **OPEN:** not established.

The orbit checkpoint is intended to become an EXACT_CERTIFICATE after it has
actually been run in a recorded GAP environment. Until then it remains OPEN.
