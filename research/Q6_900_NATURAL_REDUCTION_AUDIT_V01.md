# Q6 -> 900: natural-reduction audit (v0.1)

## Purpose

This note tests the proposed numerical factorization

\[
900=5\cdot12\cdot15.
\]

It does **not** claim that a 900-resource DQI reduction has been constructed. The aim is to separate exact finite combinatorics from the missing canonical maps.

## Certified inputs reused

1. The antipodal relative CSS construction has parameters \([[192,1,6]]\), with 62 independent X checks and 32 explicitly constructed syndrome sectors in the Q6-to-logical-qubit isometry (#1522).
2. The source factorization used in that isometry is \(v=e_0\), \(\chi(x)=x_0\). It is explicit, but the source certificate labels its canonical status OPEN.
3. For a fixed binocular Fano character \(\chi=(0,0,1)\), the stabilizer in \(GL(3,2)\) has order 24. Its action yields two mixed product orbits A and B, each of size 12; eye exchange sends A to B. The exact orbit audit is in `scripts/audit_q6_binocular_fano_orbits.py`.

## Exact arithmetic

- The source factorization singles out five transverse binary coordinates: \(\dim\ker\chi=5\).
- The binocular Fano audit has two mixed orbits, each of cardinality 12.
- Six coordinate axes have \(\binom62=15\) unordered pairs.

Consequently,

\[
5\times12\times15=900.
\]

This is an exact cardinality identity.

## What the symmetry audit says

The two 12-element mixed orbits are exchanged by the left/right eye swap. Therefore neither A nor B is selected by the full eye-exchange symmetry alone. The invariant mixed set is \(A\sqcup B\), of size 24.

Also, the five syndrome directions used in #1522 are an explicit choice among 62 X-check coordinates; the source certificate does not establish that this five-dimensional syndrome subspace is invariant or canonical under the full Q6 automorphism group. The chosen \(v,\chi\) factorization is itself marked noncanonical.

Thus the factor 5 and a choice of one factor 12 are not yet canonically coupled by the existing certificates.

## Missing theorem obligations

To obtain a natural reduction, a later proof must provide all of the following:

1. A symmetry-defined rank-5 syndrome subspace (or another intrinsic five-dimensional object), not merely five lexicographically selected checks.
2. A symmetry-compatible selector or replacement for the two mixed Fano orbits. A selector of A alone or B alone must explain how the eye-exchange symmetry is broken by already-certified geometric data.
3. A canonical association of the 15 axis pairs with actual circuit resources.
4. An explicit bijection from the resulting 900 labels to the target circuit's 900 resources.
5. A semantics-preserving circuit transformation, with exact verification of values, phases, and ancilla conditions.

Until these are supplied, the DQI map and correctness theorem remain OPEN.

## Reproducibility

Run:

```sh
python scripts/audit_q6_900_natural_reduction.py
python -m unittest tests.test_q6_900_natural_reduction -v
```

The audit is a finite exact enumeration over \(\mathbb F_2\), not a numerical experiment.
