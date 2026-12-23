# Q6 as an octonion tensor-basis space: exact dimension audit

**Branch:** `research/q6-fano-octonion-audit`  
**Stacked on:** T276-F-Singer / Fano–Q6 audit (#1622).

## Exact result

Set (V_L=\mathbb F_2^3) and (V_R=\mathbb F_2^3). The Q6 state set is (V_L\times V_R), so it has 64 states. Identify the eight labels in each factor with a vector-space basis of the octonions:
[
\mathbb O=\mathbb R1\oplus\operatorname{Im}(\mathbb O),\qquad
\dim_{\mathbb R}\mathbb O=8.
]
The zero vector labels the real unit and the seven nonzero vectors label the seven imaginary basis vectors. Thus Q6 states are in bijection with the 64 tensor-product basis vectors of (\mathbb O_L\otimes_{\mathbb R}\mathbb O_R).

The four strata give the exact direct-sum decomposition
[
\mathbb O_L\otimes\mathbb O_R
=(\mathbb R1\otimes\mathbb R1)
\oplus(\operatorname{Im}\mathbb O_L\otimes\mathbb R1)
\oplus(\mathbb R1\otimes\operatorname{Im}\mathbb O_R)
\oplus(\operatorname{Im}\mathbb O_L\otimes\operatorname{Im}\mathbb O_R),
]
with dimensions (1+7+7+49=64).

## Critical limitation

This is an exact **vector-space and basis** correspondence, not an algebra isomorphism. No multiplication on the 64 Q6 states has been shown to reproduce octonion multiplication. Nor is it proved that the full (GL(3,2)_L\times GL(3,2)_R) action lifts to signed octonion algebra automorphisms.

The next nontrivial test is to construct the signed monomial action induced by Fano-preserving permutations and determine its lift or obstruction against the octonion multiplication table. The (E_7) 56-dimensional charge representation remains a distinct open problem.

## Reproduction

```bash
PYTHONPATH=. python3 scripts/audits/q6_octonion_tensor_basis_audit.py
PYTHONPATH=. python3 -m unittest tests.test_q6_octonion_tensor_basis_audit -v
```
