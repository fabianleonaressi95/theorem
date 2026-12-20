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
The four singleton orbits are one in each product-orbit block. They split
off the four-dimensional invariant submodule. The remaining six orbits
have size 6 and the remaining two have size 12. Therefore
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
The six-point permutation module is the induced module
(\operatorname{Ind}_{C_2}^{A_4}\mathbf1). Each 12-point orbit is
free and hence gives the regular module.

## Proof

1. The diagonal (A_4) action preserves each of the four product-orbit
   blocks, since it preserves whether each coordinate is zero.
2. The exact orbit enumeration gives four singleton orbits, six orbits
   of size 6, and two orbits of size 12.
3. By orbit-stabilizer, the stabilizer orders are respectively 12, 2,
   and 1. Thus the nontrivial orbits give six copies of
   (\mathbb F_2[A_4/C_2]) and two regular copies.
4. The quotient map to the four block-parity coordinates is an
   (A_4)-equivariant retraction onto (Inv). Each singleton orbit is
   one in a different block, so these four singleton basis vectors map
   to the four coordinate vectors. Every other (A_4)-orbit has even
   size and its orbit-constant vector has zero block parity. Thus the
   quotient removes exactly the four singleton summands and leaves
   precisely the 60-dimensional sum displayed above.

The orbit sizes and stabilizers are recomputed by the standard-library
Python audit; the script asserts the group order, orbit profile,
stabilizer orders, and dimension identity.

## Comparison with the C60 vertex module

The rotational (A_5) action on the 60 vertices is regular. Restricting
to a point-stabilizer (A_4\le A_5) gives five regular (A_4)-orbits:
[
\mathbb F_2[C_{60}]\!\downarrow_{A_4}
\cong 5\,\mathbb F_2[A_4].
]
This differs from the Q6 restriction: Q6 has six induced six-point
modules and two regular modules, not five regular modules. In particular,
the fixed-space dimensions are 8 and 5, respectively (T276-J).

## Reproduction

```bash
PYTHONPATH=. python3 scripts/audits/t276k_a4_module_decomposition.py
PYTHONPATH=. python3 -m unittest tests.test_t276k_a4_module_decomposition -v
PYTHONPATH=. python3 -m unittest tests.test_t276j_a4_restricted_quotient -v
```

## Epistemic ledger

- **EXACT_COMBINATORIAL:** diagonal (A_4) orbit partition (1^4 6^6 12^2).
- **EXACT_CERTIFICATE:** stabilizer orders (12,2,1) and orbit-parity splitting.
- **EXACT_PERMUTATION_MODULE_DECOMPOSITION:** six induced (C_2)-modules plus two regular modules.
- **EXACT_COMPARISON:** C60 vertex module restricts to five regular (A_4)-modules.
- **OPEN:** geometric map, Q6 cubical/Hamming chain-map compatibility, and any alternative module correspondence.
- **NOT CLAIMED:** this permutation-module decomposition is not a decomposition into simple or indecomposable modules over GF(2).
