# Geometric and quantum quantization of sphere models

## Scope and separation

Two distinct constructions are implemented; neither is claimed to be the unique quantization of the classical sphere.

1. Geometric discretization: integer radial shells and a selectable LQG-style area spectrum.
2. Operator quantization: finite-dimensional spin representations, fuzzy-sphere coordinates, matrix-harmonic Laplacian and a truncated rotor spectrum.

## A. Geometric layer

For a chosen positive length unit ell, radial shells are r_n=n ell, n in N_0. The Euclidean area is 4 pi r_n^2; the code stores its rational coefficient 4 r_n^2 separately from pi.

The model-specific spin-area spectrum is

A_j = 8 pi gamma ell_P^2 sqrt(j(j+1)),  j in (1/2)N_0.

The function returns the exact symbolic pair (8 gamma ell_P^2, j(j+1)), representing prefactor times pi times square root of the radicand. No floating-point square root is silently substituted. Magnetic labels are m=-j,...,j.

This is an adopted LQG-style model, not a universal theorem about every sphere. The radial-shell index n and spin j are not automatically identified.

## B. Operator and spectral layer

For spin j, Hilbert-space dimension is 2j+1 and generators satisfy

[J_i,J_j]=i epsilon_ijk J_k,   sum_i J_i^2=j(j+1)I.

For j>0, fuzzy coordinates are X_i=R J_i/sqrt(j(j+1)). Hence

sum_i X_i^2=R^2 I,
[X_i,X_j]=i R/sqrt(j(j+1)) epsilon_ijk X_k.

The matrices are numerical complex arrays; Hermiticity, Casimir and commutator identities are checked with a stated tolerance. Spin labels and Casimir values are exact.

The matrix algebra decomposes into l=0,...,2j. Its fuzzy Laplacian has eigenvalues l(l+1) with multiplicity 2l+1. A truncated rigid rotor has

E_l = hbar^2 l(l+1)/(2I), l<=2j,

with degeneracy 2l+1. Energies are exact rational multiples of the supplied hbar^2/(2I).

## Degenerate alternatives

- j=0: one-dimensional trivial representation; fuzzy coordinates collapse to a point and the area eigenvalue is zero.
- R=0: zero coordinate matrices, classified as a degenerate point.
- Negative radius, non-half-integer spin, nonpositive area parameters, negative shell index or nonpositive inertia are rejected.
- No silent identification between radial and spin quantization.

## Status

- EXACT: rational shell radii; symbolic area prefactor/radicand; half-integer labels; matrix-harmonic eigenvalue labels, multiplicities and rotor energies.
- NUMERIC: complex matrix entries and Hermiticity/Casimir/commutator audits.
- CONDITIONAL: physical interpretation of the area spectrum depends on adopting the stated LQG-style model and Barbero-Immirzi parameter gamma.
- OPEN: coupling spectra to the multi-sphere intersection solver; quantizing arbitrary intersection constraints; exact algebraic matrix entries; selecting a unique physical quantization from classical sphere geometry.

Run: python -m pytest -q tests/test_sphere_quantization.py
