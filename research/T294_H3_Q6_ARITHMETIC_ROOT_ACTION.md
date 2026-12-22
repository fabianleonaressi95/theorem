# T294 — Arithmetic coefficient conjugation on the H3–Q6 root blocks

## Objective

T292 identifies the absolute extension over Q as
\[
\operatorname{Gal}(E/\mathbb Q)\cong (S_3)^4\rtimes C_2,
\qquad [E:\mathbb Q]=2592.
\]
T293 gives a faithful degree-12 permutation model. T294 connects the
arithmetic coefficient-conjugation certificate to that permutation
model.

## Arithmetic input

Let \(K=\mathbb Q(\sqrt5)\). For each sign \(\varepsilon\in\{+,-\}\),
T289–T292 certify that the cubic blocks \(3_\varepsilon\) and
\(3'_\varepsilon\) are conjugate under
\[
\sigma(\sqrt5)=-\sqrt5.
\]
Their cubic coefficients are conjugate, their T290 degree-six primitive
minimal polynomials are conjugate, and their primitive-element
coefficients match. The two degree-six splitting fields are therefore
identified by the coefficient-conjugation isomorphism on their chosen
primitive generators.

## Transported root labels

Choose any ordering of the three roots in each source cubic block. Define
the ordering in the paired target block by transporting the source
ordering through the coefficient-conjugation field isomorphism. In
these transported labels, the lift acts by
\[
\tau=(1\;4)(2\;5)(3\;6)(7\;10)(8\;11)(9\;12).
\]
It squares to the identity and swaps the two conjugate pairs
simultaneously. The T293 local generators \(s_b=(1\;2)\) and
\(r_b=(1\;2\;3)\), translated to each triple, are conjugated by
\(\tau\) to the corresponding generators in the paired block.

The construction fixes a compatible labelling; it does not claim that
independently preselected numerical root orderings are preserved.

## Exact checks

The audit reuses T292's exact identities for both signs:
- cubic coefficient conjugacy;
- matching primitive-element coefficients;
- degree-six primitive-polynomial conjugacy;
- relative S3 group and degree-six splitting-field checks.

It then verifies the induced twelve-point action, its involutivity, its
agreement with T293, and the group orders 1296 and 2592.

## Epistemic status

| Claim | Status |
|---|---|
| Coefficient conjugation on paired primitive generators | EXACT_CERTIFICATE |
| Induced action on transported root labels | EXACT_CERTIFICATE |
| Agreement with the degree-12 T293 model | EXACT_CERTIFICATE |
| Explicit radical/numerical formulas for all roots | OPEN |
| Root ordering independent of transport | OPEN |
| Eigenvectors over the absolute normal closure | OPEN |
| PSU–AntiTwin filter | OPEN |

## Reproduction

    python -m pip install sympy
    python -m audits.t294_h3_q6_arithmetic_root_action
    python -m unittest tests.test_t294_h3_q6_arithmetic_root_action -v
