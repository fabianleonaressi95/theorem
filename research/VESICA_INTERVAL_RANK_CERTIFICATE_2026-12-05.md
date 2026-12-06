# Interval-certified rank of the Stachel M_O hinge Jacobian

**Date:** 5 December 2026  
**Target interval:** \(t\in[1/4,3/4]\).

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
the Neumann lemma implies \(BA_I(t)\), and hence \(A_I(t)\), is nonsingular throughout \(I\). A finite cover of the closed target interval therefore proves \(\operatorname{rank}J(t)\ge113\) everywhere. The script records each interval, selected row/column sets, midpoint conditioning, and strict Neumann bound. Any unresolved interval fails the audit.

## Exact upper bound

The Stachel construction is an analytic one-parameter family of exact ideal hinge configurations, so its derivative is a Jacobian-kernel vector. It is not a global rigid-body mode: the face normals have fixed, pairwise nonparallel directions, while the first in-plane edge direction of each panel turns nontrivially. A global rigid angular velocity would have to be parallel to every fixed panel normal; two nonparallel normals force it to vanish, contradicting the nonzero panel-frame turning. Thus the six independent global \(SE(3)\) modes plus the Stachel tangent give nullity at least seven, and \(\operatorname{rank}J(t)\le113\).

Combining the interval lower bound with this exact upper bound gives rank exactly 113 on the closed interval, if and only if the interval audit reports a complete cover.

## Scope

This is a constant-rank result for the declared ideal analytical 20-body/24-revolute-joint model on \(t\in[1/4,3/4]\). It does not prove global assembly uniqueness, exclude other disconnected assembly branches, or validate a CAD/physical realization.
