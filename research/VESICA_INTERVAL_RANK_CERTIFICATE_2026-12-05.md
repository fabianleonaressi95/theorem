# Algebraic and interval rank audit of the Stachel M_O branch
# Interval-certified rank of the Stachel M_O hinge Jacobian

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

## Adaptive interval-minor cover

A single fixed \\(113\\times113\\) minor can vanish at an isolated parameter value even when the full matrix retains rank 113, because a different maximal minor may be needed in another parameter region. The audit therefore selects row and column sets by rank-revealing QR at the midpoint of each candidate subinterval.

For each selected local minor, interval Gaussian elimination uses outward-rounded interval arithmetic and a midpoint pivot ordering. Every pivot must exclude zero on the *entire closed subinterval*. If this succeeds, that local minor certifies rank at least 113 there. If it fails, the interval is bisected and both closed halves are tested independently, with their own midpoint-selected minors.

A complete finite cover by accepted closed subintervals proves rank at least 113 on \\([1/4,3/4]\\). Unresolved subintervals are reported explicitly; a failed pivot is never reinterpreted as evidence of rank loss or silently treated as a proof. A regression test also checks the adaptive-cover mechanism on an exact constant-rank 120-by-120 model.

## Logical scope

A nonvanishing \(113\times113\) minor proves only \(\operatorname{rank}J(t)\ge113\). To conclude constant rank exactly 113, one also needs a uniform proof that the six global \(SE(3)\) generators and the Stachel tangent are defined and independent throughout the interval; that gives nullity at least seven and hence rank at most 113.

The interval minor test is a rank lower-bound certificate for the ideal analytical hinge model. It is not a global assembly-uniqueness theorem and says nothing about CAD tolerances or physical realization.
## Polynomially equivalent Jacobian

The normalized floating-point hinge Jacobian contains square-root normalizations and a conditional orthonormal basis transverse to each hinge axis. For rank, these choices are unnecessary.

Write \(s^2(t)=3t^2-3t+1\). Direct symbolic expansion gives, for every signed face \(f=(s_x,s_y,s_z)\),
\[
n_f(t)=s^2(t)(s_x,s_y,s_z).
\]
In particular \(s^2(t)\ge1/4\) on the target interval, so all face normals are nonzero and their directions are constant. The angular constraint rows can replace normalized transverse vectors by
\[
q_1=n_f\times r,\qquad q_2=n_f\times q_1,
\]
with a fixed coordinate vector \(r\) not parallel to \(n_f\). The point rows are transformed by nonzero row scalings and inverse translational-column scalings to remove the common \(\sqrt2\,s(t)\) denominator. These are invertible transformations on the interval. The resulting \(120\times120\) matrix has polynomial entries in \(t\) and exactly the same rank as the original hinge Jacobian.

The script checks the normal identity and the nonvanishing panel-frame turning identity symbolically for all eight faces. For the first panel edge,
\[
e_f(t)\times e_f'(t)=(s_y s_z,s_x s_z,s_x s_y)\ne0.
\]

## Interval lower bound: finite minor atlas

A single midpoint-selected minor could not be interval-certified with direct interval LU because dependency growth caused pivot intervals to contain zero. That failure belongs to the enclosure method, not to the underlying determinant.

The revised certificate uses a finite atlas of local \(113\times113\) minors. For each subinterval \(I\), rank-revealing QR at its midpoint selects a minor \(A_I(t)\). Set \(B=A_I(m)^{-1}\), with \(m\) the midpoint. The polynomial \(B A_I(t)\) is expanded about \(m\). Its coefficient matrices are computed with explicit floating-point dot-product error bounds. Binary-float endpoints and coefficient enclosures are converted through their exact rational representations before outward-rounded interval evaluation; the row-sum decision is accumulated and compared to one as an exact rational bound. If
\[
\sup_{t\in I}\|I-BA_I(t)\|_\infty<1,
\]
the Neumann lemma implies \(BA_I(t)\), and hence \(A_I(t)\), is nonsingular throughout \(I\). A finite cover of the closed target interval therefore proves \(\operatorname{rank}J(t)\ge113\) everywhere. The script records each interval, selected row/column sets, midpoint conditioning, and strict Neumann bound. Any unresolved interval fails the audit. The executable certificate is a lower-bound certificate; the separate analytic kernel argument in the next section supplies the upper bound.

## Exact upper bound

The Stachel construction is an analytic one-parameter family of exact ideal hinge configurations, so its derivative is a Jacobian-kernel vector. It is not a global rigid-body mode: the face normals have fixed, pairwise nonparallel directions, while the first in-plane edge direction of each panel turns nontrivially. A global rigid angular velocity would have to be parallel to every fixed panel normal; two nonparallel normals force it to vanish, contradicting the nonzero panel-frame turning. Thus the six independent global \(SE(3)\) modes plus the Stachel tangent give nullity at least seven, and \(\operatorname{rank}J(t)\le113\).

Combining the interval lower bound with this exact upper bound gives rank exactly 113 on the closed interval, if and only if the interval audit reports a complete cover.

## Scope

This is a constant-rank result for the declared ideal analytical 20-body/24-revolute-joint model on \(t\in[1/4,3/4]\). It does not prove global assembly uniqueness, exclude other disconnected assembly branches, or validate a CAD/physical realization.
