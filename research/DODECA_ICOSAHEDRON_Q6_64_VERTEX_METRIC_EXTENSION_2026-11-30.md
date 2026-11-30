# 64-vertex Q6 metric-extension audit

Date: 2026-11-30

## Question

Can the A5-invariant Reynolds squared-distance metric on the selected twelve
icosahedral vertices be extended to all 64 vertices of Q6 by a function of
Hamming distance alone, while remaining squared-Euclidean?

## Result: no, with an exact obstruction

Let t=PSI_SG. The three prescribed squared distances are

```
E = (12 + 8 t^2 - 8 t)/5       at Hamming distance 2,
N = ( 8 +12 t^2 + 8 t)/5       at Hamming distance 4,
A = 4(1+t^2)                   at Hamming distance 6.
```

A radial squared-Euclidean kernel on the Hamming cube has a nonnegative
Krawtchouk expansion. For the six-cube this implies the necessary inequality

```
d^2(6) <= 3 d^2(2).
```

The prescribed orbit data violate it:

```
A - 3 E = (4/5)(-t^2 + 6t - 4) > 0
```

because 1<t<2 for the positive root of t^3=t^2+1, and
t^2-6t+4<0 throughout (1,2). Numerically the gap is approximately
2.1164226844. Thus no Hamming-radial squared-Euclidean extension to all 64
vertices exists. This is not a numerical-rank conjecture; it is an analytic
negative-type obstruction.

As a reproducibility check, the audit builds the 64x64 distance matrix from
the unique cubic interpolant through h=0,2,4,6 and centers it. Its Gram
matrix has a negative eigenvalue (approximately -2.1164), independently
exhibiting failure of this particular radial continuation.

## The 240 squares

The audit enumerates all `C(6,2) 2^4 = 240` cubical squares, checks each
four-edge boundary, and verifies that the exact signed A5 action permutes
the complete set of 240 cells. The twelve selected codes still induce the
30 icosahedral edges exactly as Hamming-distance-two pairs.

This verifies the combinatorial 2-skeleton, not a global metric on its
vertices, not metric compatibility of all square fillings, and not a
Cartan connection.

## What follows

The next admissible construction is **non-radial**: a metric/kernel on Q6
that may depend on cell incidence, the selected 12-orbit, and/or a discrete
coframe. It must be tested for positive semidefiniteness and exact A5
equivariance on all 64 vertices and 240 faces. Do not average away the
obstruction or tune free parameters to force positivity. The metric lift on
the 12-point orbit remains valid, but its global radial extension is now
ruled out.
