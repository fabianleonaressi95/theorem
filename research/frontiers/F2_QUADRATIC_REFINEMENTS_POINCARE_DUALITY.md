# F2 — Quadratic refinements and Poincaré duality

**Status:** standard algebraic framework plus a proposed comparison; no new RGS quadratic invariant is claimed.

## Source motivation

The supplied group scrape links a work on braiding and quadratic refinements of translation-invariant stabilizer codes in arbitrary spatial dimensions: [arXiv:2609.25767](https://arxiv.org/abs/2609.25767). The post emphasizes Poincaré duality and quadratic refinements over a sphere of ray directions. The precise hypotheses and definitions must be extracted from the paper before importing the result.

## Algebraic core

Let A be an abelian group and let
\[
B:A\times A\to G
\]
be a bilinear pairing. A quadratic refinement is a function q:A→G' whose polarization recovers B. In a common additive convention,
\[
q(x+y)-q(x)-q(y)+q(0)=B(x,y).
\]
For F₂-valued quadratic forms one often writes
\[
q(x+y)=q(x)+q(y)+B(x,y).
\]
The convention, target group, and nondegeneracy assumptions are part of the definition.

A refinement is not determined uniquely by B in general. Distinct refinements can encode distinct topological or statistical data.

## Poincaré-duality interface

For a suitable oriented n-manifold (or a finite chain complex satisfying the relevant duality hypotheses), cap product with the fundamental class relates cohomology and homology:
\[
H^k(X;R)\cong H_{n-k}(X;R).
\]
For finite cell complexes, combinatorial duality requires an appropriate manifold-like cellulation and coefficient assumptions. It must not be inferred merely from a graph being regular or highly symmetric.

## Q6 tests

1. Specify the cell complex: graph, 2-skeleton, or full cube.
2. Compute chain and cochain groups over chosen coefficients.
3. Define an explicit intersection/cup-product pairing.
4. Test that the pairing is well-defined on homology classes and nondegenerate on the relevant quotient.
5. If q is proposed, verify its polarization identity exhaustively on a basis and then on all elements for small finite groups.
6. Compute invariance under the actual automorphism subgroup preserving the chosen complex.

## RGS correspondence: open

**RGS-HYPOTHESIS:** a quadratic refinement may encode a discrete braiding or two-sheet exchange invariant.

This requires an actual bilinear pairing, a well-defined refinement, and a physical interpretation of the associated sectors. The existing Q6 antipodal pairing or a Vesica construction does not automatically provide these objects.

## Deliverables

A source-definition extraction, exact pairing matrix, refinement classification, symmetry action, and a small executable exhaustive audit. No Berry phase, anyon statistics, or PSU–Anti-Twin invariant should be claimed until an operator protocol or topological field theory identifies it.
