# T248 research note — curvature, excision, and the cycle double cover

T248 turns the three proposed routes after T247 into explicit mathematical models with separate epistemic status.

1. **Curvature:** extend the T117 edge signs to the full 1-skeleton by setting all unspecified edges to (+1). The resulting (F=\delta\omega) is globally defined and satisfies the discrete Bianchi identity (\delta F=0). Its pairing with the T247 filling (C_{24}) is odd by Stokes. The audit reports the support size for this chosen extension but does not call it minimal. A single isolated negative triangle is not a globally admissible curvature on the closed complex.
2. **Excision:** the complement of an unknotted (S^2\subset S^4) has (H_1\cong\mathbb Z), so it supports a nontrivial flat sign character. To apply this to T117, the removed (S^2) must link the specific (Z_{12}) oddly. No such embedded sphere is constructed yet; this route remains CONDITIONAL.
3. **Double cover:** the signed cycle graph has a connected two-sheeted cover that is one 24-cycle. This proves cycle-level closure after two turns, not a nontrivial cover of all (S^4). An ambient cover requires an excised base with nontrivial fundamental group.

Reproduce:
```bash
python -m pytest -q tests/test_q6_mobius_curvature_cover_t248.py
python scripts/audits/q6_mobius_curvature_cover_t248.py
```

The audit imports the T247 exact filling rather than duplicating its 24 flags. T117, T247, and T248 remain separate theorem cards.
