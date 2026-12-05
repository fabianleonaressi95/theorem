# Algebraic and interval rank audit of the Stachel M_O branch

**Date:** 5 December 2026  
**Target interval:** \(t\in[1/4,3/4]\).

## Algebraic reformulation

The floating-point hinge Jacobian uses normalized face normals, normalized lever arms, and a conditional orthonormal basis transverse to each hinge axis. These are unnecessary for rank if every scaling factor is nonzero on the target interval.

Let \(P(t)\) be the unscaled polynomial vertex coordinates and \(C_f(t)\) the corresponding face centroid. Let \(n_f(t)\) be the oriented, unnormalized cross product of the two face edges. The point-coincidence rows may be transformed by nonzero row and translational-column scalings so that their entries contain only \(P-C_f\). The two angular rows replace normalized transverse vectors by
\[
q_1(t)=n_f(t)\times r,\qquad
q_2(t)=n_f(t)\times q_1(t),
\]
where \(r\) is a fixed coordinate reference.

The implementation now checks, with exact rational-polynomial real-root counts on the closed interval, that:
- every face-normal squared norm is strictly positive;
- the oriented normal-centroid scalar does not vanish or change sign;
- every selected transverse vector \(q_1\) has strictly positive squared norm.

These checks justify the normal/orientation/transverse-basis parts of the polynomial row transformations on the whole interval. The resulting \(120\times120\) matrix has polynomial entries in \(t\).

## Fixed-minor strategy

At the midpoint, rank-revealing QR selects fixed row and column sets defining a \(113\times113\) minor. On each interval sub-box, interval Gaussian elimination uses outward-rounded interval arithmetic and a midpoint pivot ordering. If every interval pivot excludes zero, the minor determinant is nonzero throughout that subinterval. A covering of \([1/4,3/4]\) by accepted subintervals therefore proves rank at least 113 everywhere on the target interval.

The zero-exclusion decision uses the exact endpoint tuples of mpmath's interval representation; endpoints are not converted to binary floats. Accepted pivot lower bounds are retained as exact rational values. The implementation reports unresolved subintervals rather than silently treating a numerical pivot as a proof.

The initial depth-5 replay did not certify the cover: all 32 terminal intervals remained unresolved around elimination pivots 63–66. The revised replay increases adaptive subdivision to depth 8. Its result is determined by the dedicated CI run; a nonempty unresolved set remains a hard failure.

## Logical scope

A nonvanishing \(113\times113\) minor proves only \(\operatorname{rank}J(t)\ge113\). To conclude constant rank exactly 113, one also needs a uniform proof that the six global \(SE(3)\) generators and the Stachel tangent are defined and independent throughout the interval; that gives nullity at least seven and hence rank at most 113.

The interval minor test is a rank lower-bound certificate for the ideal analytical hinge model. It is not a global assembly-uniqueness theorem and says nothing about CAD tolerances or physical realization.
