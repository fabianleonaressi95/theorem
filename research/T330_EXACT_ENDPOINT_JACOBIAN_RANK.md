# T330 — Exact rational ranks at the singular M_T endpoint

**Epistemic status: EXACT_CERTIFICATE**, conditional on the explicit ideal endpoint constraint model specified here.

## Purpose

T329 computed floating-point SVD ranks for all 64 endpoint pairing assignments. T330 replaces that numerical rank classification with exact linear algebra over \(\mathbb Q\).

## Rationalization

At \(\lambda=1/2\), the panel vertices are scaled edge-midpoint sums of the integer tetrahedron coordinates
\[
(1,1,1),\ (1,-1,-1),\ (-1,1,-1),\ (-1,-1,1).
\]
Multiplying positions by \(\sqrt2\) makes all endpoint coordinates rational. Rescaling angular twist coordinates by \(1/\sqrt2\) removes the remaining coordinate radicals from the point-coincidence rows. Each hinge axis is represented by an integer face normal; two integer vectors spanning its perpendicular plane replace an orthonormal angular-row basis. These are invertible row/column rescalings, so they preserve matrix rank.

Thus each endpoint constraint matrix is a \(120\times120\) matrix over \(\mathbb Q\).

## Symmetry reduction

The natural \(S_4\)-action permutes the four tetrahedron vertices and transports the six edge-pairing bits. The oriented face convention changes all branch labels simultaneously for odd permutations; this is a relabelling of the eight panel bodies. Therefore the exact Jacobian rank is constant on each of the 11 \(S_4\)-orbits found in T326–T328.

T330 computes exact rank over \(\mathbb Q\) for one representative of each orbit, checks that the exact six-dimensional global \(SE(3)\) mode space is annihilated, and transports the rank to all 64 assignments.

## Expected comparison with T329

T329's floating-point classification was:
- 48 assignments of rank 112 (quotient nullity 2);
- 8 assignments of rank 111 (quotient nullity 3);
- 8 assignments of rank 108 (quotient nullity 6).

T330 asserts this histogram as a regression check. If exact arithmetic disagrees, the workflow fails and the numerical classification must be revisited.

## Scope

An exact rank/nullity statement is an infinitesimal statement about the chosen endpoint constraint matrix. It does **not** show that extra kernel vectors integrate to nonlinear motions, that all 64 pairings are physically realizable, or that a finite path connects \(M_T\) to \(M_O\).
