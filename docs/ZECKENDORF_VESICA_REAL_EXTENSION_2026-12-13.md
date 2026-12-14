# Binary–Zeckendorf coordinates through the Vesica: extension to rationals and reals

**Date:** 13 December 2026  
**Classification:** exact rational coordinate map; exact integer Zeckendorf coding; numerical real/area evaluation.  
**Status:** implementation specification and regression suite. No physical interpretation is asserted.

## 1. Scope

Canonical Zeckendorf representation applies to nonnegative integers. It is not a representation theorem for arbitrary real numbers or fractions. The extension separates: (i) integer Zeckendorf coding; (ii) rational/real geometric coordinates measured by two equal circles; (iii) binary and golden-base finite prefixes of the same coordinate. A golden-base real expansion is not called an integer Zeckendorf representation.

## 2. Injective coordinate for finite reals

For every finite real x, retain its sign epsilon(x) and define
[
t(x)=rac{|x|}{1+|x|}in[0,1).
]
The inverse is
[
x=epsilon,rac{t}{1-t}.
]
Thus this is injective on the real line when paired with the sign. For rational x=p/q, q>0,
[
t(x)=rac{|p|}{q+|p|}
]
is exact rational. This compression is a coordinate convention, not a claim that the physical observable is bounded by one.

## 3. Vesica measurement

Take two Euclidean circles of common radius R>0, with center separation
[
d=2Rt(x).
]
If L is the common-chord length and A the lens area, then
[
rac{L}{2R}=sqrt{1-t^2},
qquad
rac{A}{pi R^2}
=rac{2}{pi}left(\arccos t-t\sqrt{1-t^2}\right).
]
Both are dimensionless and independent of R.

For rational input, t and 1-t^2 are exact rationals. The chord is algebraic (not necessarily rational); the area is evaluated numerically because of the inverse trigonometric term. For arbitrary real input, values are numerical approximations at declared precision.

## 4. Binary and golden-base expansions

The binary fractional expansion is
[
t=sum_{j\geq1}b_j2^{-j},\quad b_j\in\{0,1\}.
]
The greedy golden-base expansion is
[
t=sum_{j\geq1}a_j\varphi^{-j},\quad
\varphi=(1+\sqrt5)/2,\quad a_j\in\{0,1\}.
]
For 0<=t<1, the greedy base-phi expansion is admissible and has no adjacent 1s. The software returns finite prefixes only. It does not claim that a general real has a finite expansion or that a finite prefix is exact.

For rational t, binary digits are generated with exact rational remainders. Golden digits are numerically generated with Decimal precision; the output records prefix length and precision.

## 5. Integer layer

For every integer n, the code computes the canonical Zeckendorf representation of |n| using weights 1,2,3,5,..., with no adjacent Fibonacci weights. The sign is retained independently. The code reports the number of summands and whether |n| itself is a Fibonacci number. This integer classification is not imposed on non-integral rational or real inputs.

## 6. Arbitrary finite datasets

For any finite iterable A=(x_1,...,x_N), including repeated values, the implementation returns row-wise sign and t; normalized center separation; normalized chord and lens area; binary and golden-base prefixes; and exact rational t and chord-squared value when available. Integer inputs additionally receive Zeckendorf data.

Aggregates include integer Zeckendorf-weight classes, Fibonacci/non-Fibonacci integer counts, sign frequencies, and mean normalized chord and lens area. Dataset order and multiplicity are preserved. An infinite set or probability distribution requires an explicitly supplied measure and limiting procedure; a finite sample cannot establish an asymptotic distribution.

## 7. Exactness ledger

| Statement | Status |
|---|---|
| x -> (epsilon,t) is injective on finite reals | Exact |
| Rational x gives rational t | Exact |
| Two-circle chord and lens-area formulas | Exact Euclidean geometry |
| Integer Zeckendorf greedy representation | Exact |
| Finite binary prefix for rational t | Exact |
| Finite golden-base prefix for real t | Numerical finite-precision output |
| Lens area for rational/real input | Numerical evaluation of exact formula |
| Physical interpretation as PSU/Anti-Twin dynamics | Open; not asserted |

## 8. Reproducibility

Run python -m unittest tests.test_zeckendorf_vesica_real and python scripts/zeckendorf_vesica_real.py.
