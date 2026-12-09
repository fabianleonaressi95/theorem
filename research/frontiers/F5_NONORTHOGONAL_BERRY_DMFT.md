# F5 — Non-orthogonal coherent orbitals, Berry geometry, and DMFT

**Status:** source claim awaiting primary-paper identification; mathematical comparison proposal. No TBG result is reproduced here.

## Source motivation

A post in the supplied group scrape describes a single-site DMFT treatment of twisted bilayer graphene (TBG) using localized but non-orthogonal coherent orbitals. It reports:
- a model with an interaction parameter U and an orbital-overlap control parameter;
- an inverse relation between overlap and Berry-curvature variance;
- reproduction of cascade and sawtooth features in inverse compressibility;
- an overlap-driven Mott transition at nonzero integer filling;
- a heavy Fermi liquid below a coherence scale and a bad metal above it;
- an anti-Hund coupling and additional ancilla fermions producing a pseudogap metal near a stated doping range.

The scrape does not provide the paper title, authors, or a primary URL. All these points are **SOURCE-REPORTED**, not independently verified. Obtain the original preprint before citing them as established results.

## Non-orthogonal basis: exact linear algebra

For localized orbitals |w_i⟩, define the Gram matrix
\[
G_{ij}=\langle w_i|w_j\rangle.
\]
For linearly independent orbitals, G is Hermitian positive definite. In a non-orthogonal basis, the one-particle eigenproblem is generalized:
\[
Hc=E Gc.
\]
The overlap matrix is not itself a Berry curvature. A Berry connection requires a parameter-dependent family of normalized states or projectors and a specified gauge convention.

For a smooth family of occupied projectors P(k), the non-Abelian Berry curvature can be expressed using derivatives of P, for example through the commutator form involving P[∂_aP,∂_bP]P. In a non-orthogonal basis, derivatives of the basis and the metric/overlap must be handled consistently.

## Reproduction questions

1. Identify the primary paper and its precise orbital construction.
2. Recover the definition of the overlap parameter and its allowed range.
3. Derive the Berry-curvature-variance relation, including normalization and momentum-space measure.
4. Reproduce inverse-compressibility curves from the stated DMFT equations and parameters.
5. Establish whether the overlap-driven Mott transition persists under numerical convergence and alternative impurity solvers.
6. Separate heavy-Fermi-liquid, bad-metal, and pseudogap regimes using explicit observables (self-energy, spectral function, compressibility, and Fermi-volume diagnostics).
7. Test whether the ancilla representation is a fit/parameterization or a derivation of emergent degrees of freedom.

## Possible Q6/RGS interface — open

**RGS-HYPOTHESIS:** a Gram matrix can provide a finite-dimensional metric on a family of Q6-associated states, and a projected connection may define a Berry curvature.

To test this:
- construct an explicit family of normalized states |w_i(λ)⟩;
- calculate G(λ) exactly or with controlled numerical error;
- define the projector onto their span;
- compute the gauge-covariant connection/curvature;
- compare any scalar overlap statistic with curvature variance;
- test invariance under basis changes.

A relation such as “overlap is inversely proportional to Berry-curvature variance” must be derived for the chosen model; it is not a general identity of Gram matrices.

## Physical boundary

A finite Q6 Gram/connection audit cannot establish TBG phenomenology, a Mott transition, a heavy Fermi liquid, or a pseudogap. Those require a specified Hamiltonian, filling, interaction, DMFT self-consistency, and comparison to observables.

## Deliverables

Primary-source identification, basis/metric derivation, gauge-covariant Berry calculation, reproducible DMFT benchmark, and a separate note stating exactly which quantities (if any) admit a mathematically justified Q6 representation.
