# T276-S — GAP–T225 equivariant homology bridge

**Status: DESIGN / OPEN. No new GAP or Python computation is claimed in this note.**
**Base data:** T225 integral relative homology; Q6 permutation-module audit Q6-REP-001.

## 1. The compatibility issue

The full group G = GL(3,2)_L × GL(3,2)_R acts on X = F_2^3 × F_2^3, with orbit decomposition 1+7+7+49. Its quotient module is Q_GAP = F_2[X]/Inv, of dimension 60.

However, the standard cubical structure on the six bit coordinates is not invariant under all of G: a general element of GL(3,2) need not preserve the set of weight-one vectors. Therefore the full product group does not automatically act cellularly on the standard Q6 cube or on the T225 relative pair.

## 2. The natural cellular subgroup

Fix the ordered standard basis in each copy of F_2^3. The subgroup preserving the set of three weight-one vectors in each factor is the coordinate-permutation subgroup K = S_3 × S_3 ≤ GL(3,2)_L × GL(3,2)_R.

It acts by permuting the first three and last three cube coordinates separately. This preserves Hamming weight on all six coordinates, the lower induced subcomplex A (weight at most 3), the relative pair (K_6,A) and its T224 two-sheet subdivision pair (D,A_0), and the oriented cellular chain complex with the appropriate orientation signs.

This is the first rigorously compatible group for comparing the cubical topology with the restriction of the GAP module.

## 3. T225 chain complex and the induced module

T225 gives relative chain groups C_2 = Z^165, C_1 = Z^96, C_0 = Z^22, with ∂_1∂_2 = 0, rank(∂_1)=22 and rank(∂_2)=74.

The unimodular-minor certificate proves H_2(D,A_0;Z) = ker(∂_2) ≅ Z^91 and H_1=H_0=0.

Because K=S_3×S_3 preserves the pair, it acts on each relative chain group and commutes with the boundary maps. It therefore acts on H_2(D,A_0;Z) and, by reduction modulo 2, on the 91-dimensional module Hbar_2 = H_2(D,A_0;Z) ⊗ F_2. The vanishing of integral H_1 ensures that the universal-coefficient sequence introduces no Tor(H_1,F_2) term in degree 2.

## 4. The comparison target

Restrict the already constructed 60-dimensional GAP quotient along K ↪ G: Q_GAP↓_K.

The concrete comparison is now well-typed: Hbar_2 versus Q_GAP↓_K.

The first tests should be:
1. construct the signed permutation matrices of K on relative cells in degrees 0, 1 and 2;
2. verify equivariance of ∂_1 and ∂_2 generator by generator;
3. compute an integral basis of ker(∂_2) and the induced 91-dimensional matrices;
4. reduce those matrices modulo 2 and verify the group relations;
5. restrict the 60-dimensional GAP module to the same generators;
6. compute Hom_K(Hbar_2,Q_GAP), the reverse Hom space, and composition-factor data.

A nonzero Hom space would establish an equivariant map; only a full-rank map (or a separate dimension-compatible argument) could establish an isomorphism. The dimensions 91 and 60 already rule out an isomorphism of the full modules. The useful outcomes are instead a submodule, quotient, common factor, or explicit exact sequence.

## 5. Implementation artifacts added

The branch now contains:
- `scripts/audits/t276s_t225_h2_module.py`: signed coordinate-permutation action on the cubical representative (K_6,A), exact boundary-equivariance checks, an integral kernel basis, and induced H2 matrices;
- `tests/test_t276s_t225_h2_module.py`: regression tests for the chain action and group relations;
- `scripts/audits/t276s_gap_hom_compare.g`: GAP adapter for the H2 module and the 60-dimensional orbit-quotient restriction;
- `.github/workflows/t276s-gap-t225-equivariant-homology.yml`: CI entry point;
- `research/T276S_IMPLEMENTATION.md`: implementation and epistemic-status notes.

Important scope distinction: the Python source constructs the action on the cubical pair (K_6,A) used to present the T225 chain groups. T225 records a chain-homotopy equivalence with the subdivided pair (D,A_0); an equivariant chain-homotopy equivalence to the subdivision has not yet been constructed here.

The scripts and tests have been committed, but have not yet been executed in this session. Their status remains OPEN / NOT YET RUN.

## 6. What this does not claim
## 5. What this does not claim

- No identification H_2 ≅ Q_GAP is asserted.
- The full group GL(3,2) × GL(3,2) is not asserted to act on the cubical pair.
- The 60-dimensional quotient is not identified with a 60-dimensional summand of the 91-dimensional homology.
- No new numerical Hom dimensions, composition factors, or GAP test results are reported here.

## 7. Reproducibility targets
## 6. Reproducibility targets

Proposed artifacts for the implementation stage:
- scripts/audits/t276s_q6_cellular_action.g
- scripts/audits/t276s_t225_h2_module.g
- tests/test_t276s_gap_t225_bridge.py
- research/T276S_GAP_T225_EQUIVARIANT_HOMOLOGY.md
- .github/workflows/t276s-gap-t225-equivariant-homology.yml

The implementation must archive the exact cell orderings, generator matrices, orientation conventions, integral kernel basis, induced action matrices, and SHA-256 checksums. Until those artifacts are generated and their tests pass, this note remains a design specification only.