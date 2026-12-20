# T276-K — Exact decomposition of the Q6 quotient under diagonal A4

**Status: EXACT_PERMUTATION_MODULE_DECOMPOSITION over GF(2).**

## Result

Let (Q_{\mathrm{GAP}}=\mathbb F_2[X]/Inv), where
(X=\mathbb F_2^3\times\mathbb F_2^3), and (Inv) is the
four-dimensional span of the indicator vectors of the four
(GL(3,2)\times GL(3,2))-orbits of sizes (1,7,7,49).

For the diagonal subgroup (A_4\le GL(3,2)), acting by
(h(u,v)=(hu,hv)), the 64 states split into
[
1^4\,6^6\,12^2.
]
There is one singleton A4-orbit in each product-orbit block. The six
remaining size-6 orbits and two size-12 orbits give
[
\boxed{
Q_{\mathrm{GAP}}\!\downarrow_{A_4}
\cong
6\,\mathbb F_2[A_4/C_2]
\oplus
2\,\mathbb F_2[A_4].
}
]
The dimensions are (6\cdot6+2\cdot12=60).

Here (A_4/C_2) denotes the six left cosets of a subgroup of order 2.
The six-point permutation module is
(\operatorname{Ind}_{C_2}^{A_4}\mathbf1). Each 12-point orbit is
free and hence gives the regular module.

## Proof of the quotient decomposition

Write (B) for one of the four product-orbit blocks, and let (s_B)
be its unique A4-fixed singleton. Let (W_B) be the span of all
standard basis vectors indexed by (B\setminus\{s_B\}).

- (W_B) is A4-stable: the action preserves the block and fixes (s_B).
- The block indicator (\mathbf1_B) is A4-invariant and has coefficient
  1 at (s_B), so (\mathbf1_B\notin W_B).
- Since (\dim W_B=|B|-1), we have the direct sum of A4-modules
  [
  \mathbb F_2[B]=\mathbb F_2\mathbf1_B\oplus W_B.
  ]

Summing over the four blocks gives
(R=Inv\oplus W), where (W=\bigoplus_B W_B). Therefore the quotient
(R/Inv) is A4-isomorphic to (W).

The complement (W) is exactly the direct sum of the six size-6
A4-orbit permutation modules and the two size-12 regular orbit modules.
Orbit-stabilizer gives stabilizer orders (2) and (1), respectively.
Thus
[
Q_{\mathrm{GAP}}\!\downarrow_{A_4}
\cong
6\,\operatorname{Ind}_{C_2}^{A_4}\mathbf1
\oplus
2\,\mathbb F_2[A_4].
]

## Comparison with the C60 vertex module

The rotational (A_5) action on the 60 vertices is regular. Restricting
to a point-stabilizer (A_4\le A_5) gives five regular (A_4)-orbits:
[
\mathbb F_2[C_{60}]\!\downarrow_{A_4}
\cong 5\,\mathbb F_2[A_4].
]
This differs from the Q6 restriction. In particular, the fixed-space
dimensions are 8 and 5, respectively (T276-J).

## Reproduction

```bash
PYTHONPATH=. python3 scripts/audits/t276k_a4_module_decomposition.py
PYTHONPATH=. python3 -m unittest tests.test_t276k_a4_module_decomposition -v
PYTHONPATH=. python3 -m unittest tests.test_t276j_a4_restricted_quotient -v
```

## Epistemic ledger

- **EXACT_COMBINATORIAL:** diagonal A4 orbit partition (1^4 6^6 12^2).
- **EXACT_CERTIFICATE:** one fixed singleton in each product-orbit block and the A4-stable complements (W_B).
- **EXACT_PERMUTATION_MODULE_DECOMPOSITION:** six induced (C_2)-modules plus two regular modules.
- **EXACT_COMPARISON:** C60 vertex module restricts to five regular A4-modules.
- **OPEN:** geometric map, Q6 cubical/Hamming chain-map compatibility, and any alternative module correspondence.
- **NOT CLAIMED:** this is not yet a decomposition into simple or indecomposable modules over GF(2).
