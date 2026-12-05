# Algebraic and interval rank audit of the Stachel M_O branch

**Date:** 5 December 2026  
**Target interval:** \(t\in[1/4,3/4]\).

## Algebraic reformulation

The floating-point hinge Jacobian uses normalized face normals, normalized lever arms, and a conditional orthonormal basis transverse to each hinge axis. These are unnecessary for rank.

Let \(P(t)\) be the unscaled polynomial vertex coordinates and \(C_f(t)\) the corresponding face centroid. Let \(n_f(t)\) be the oriented, unnormalized cross product of the two face edges. The point-coincidence rows may be transformed by nonzero row and translational-column scalings so that their entries contain only \(P-C_f\). The two angular rows may replace the normalized transverse vectors by
\[
q_1(t)=n_f(t)\times r,\qquad
q_2(t)=n_f(t)\times q_1(t),
\]
where \(r\) is a fixed coordinate reference not parallel to \(n_f(t)\) on the interval. These are invertible row transformations wherever the normal and transverse vectors are nonzero.

The resulting \(120\times120\) matrix has polynomial entries in \(t\). Thus the rank question can be addressed without interval normalization of square roots or trigonometric functions.

## Fixed-minor strategy

At the midpoint, rank-revealing QR selects fixed row and column sets defining a \(113\times113\) minor. On each interval sub-box, interval Gaussian elimination uses outward-rounded interval arithmetic and a midpoint pivot ordering. If every interval pivot excludes zero, the minor determinant is nonzero throughout that subinterval. A covering of \([1/4,3/4]\) by accepted subintervals therefore proves rank at least 113 everywhere on the target interval.

The implementation reports unresolved subintervals rather than silently treating a numerical pivot as a proof.

## Logical scope

A nonvanishing \(113\times113\) minor proves only \(\operatorname{rank}J(t)\ge113\). To conclude constant rank exactly 113, one also needs a uniform proof that the six global \(SE(3)\) generators and the Stachel tangent are defined and independent throughout the interval; that gives nullity at least seven and hence rank at most 113.

The interval minor test is a rank lower-bound certificate for the ideal analytical hinge model. It is not a global assembly-uniqueness theorem and says nothing about CAD tolerances or physical realization.
