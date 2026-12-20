# T276-L — Equal composition factors, distinct A4 modules

**Status: EXACT_COMPOSITION_FACTOR_COMPARISON over GF(2).**

## Result

T276-K gives
[
Q_{\mathrm{GAP}}\!\downarrow_{A_4}
\cong
6\,\operatorname{Ind}_{C_2}^{A_4}\mathbf1
\oplus
2\,\mathbb F_2[A_4].
]
The C60 vertex module gives
[
\mathbb F_2[C_{60}]\!\downarrow_{A_4}
\cong 5\,\mathbb F_2[A_4].
]

Although these modules are not isomorphic (T276-J), their composition
factors are identical:
[
\boxed{20\text{ copies of the 1D simple}
\quad+\quad
20\text{ copies of the 2D simple}.}
]
The total dimension is (20+2\cdot20=60).

## Why there are exactly two simple modules

In characteristic 2, the normal Sylow 2-subgroup
(V_4\triangleleft A_4) acts trivially on every simple
\(\mathbb F_2[A_4]\)-module. Indeed, a finite 2-group acting on a
nonzero vector space in characteristic 2 has a nonzero fixed vector;
normality makes the fixed subspace A4-stable, so simplicity forces the
whole simple module to be fixed by V4.

Thus the simple modules factor through
(A_4/V_4\cong C_3). Over GF(2),
[
x^3-1=(x-1)(x^2+x+1),
]
where the quadratic factor is irreducible. There are exactly two
simples: the trivial one-dimensional module and one irreducible
two-dimensional module.

Restriction to C3 is semisimple by Maschke's theorem, since 3 is
invertible in GF(2). Restriction is exact, and each A4-simple restricts
to its corresponding C3-simple. Therefore the multiplicities of these
two C3 constituents give the A4 composition-factor multiplicities.

## Count the factors in the transitive permutation modules

For the six-point module
(\operatorname{Ind}_{C_2}^{A_4}\mathbf1=\mathbb F_2[A_4/C_2]),
the C3 subgroup acts freely on six cosets: a subgroup of order 3 has
trivial intersection with every conjugate of C2. There are therefore
two C3-orbits of size 3. The restricted module contains two trivial
C3 simples and two irreducible two-dimensional C3 simples:
[
\operatorname{cf}(\mathbb F_2[A_4/C_2])=(2,2).
]

On the regular A4 module, C3 acts freely on 12 elements, giving four
orbits of size 3:
[
\operatorname{cf}(\mathbb F_2[A_4])=(4,4).
]

Consequently,
[
\begin{aligned}
\operatorname{cf}(Q_{\mathrm{GAP}}\downarrow_{A_4})
&=6(2,2)+2(4,4)=(20,20),\\
\operatorname{cf}(\mathbb F_2[C_{60}]\downarrow_{A_4})
&=5(4,4)=(20,20).
\end{aligned}
]

## Interpretation

The common composition factors do **not** imply that the modules are
isomorphic. T276-J already gives the exact obstruction
[
\dim Q_{\mathrm{GAP}}^{A_4}=8
\ne
5=\dim\mathbb F_2[C_{60}]^{A_4}.
]
T276-K further distinguishes their transitive permutation-module
decompositions. T276-L shows that the distinction is invisible at the
level of Jordan–Hölder factors: it lies in the module's extension and
indecomposable structure.

## Reproduction

```bash
PYTHONPATH=. python3 scripts/audits/t276l_a4_composition_factors.py
PYTHONPATH=. python3 -m unittest tests.test_t276l_a4_composition_factors -v
```

## Epistemic ledger

- **EXACT_GROUP_THEORY:** the two simple GF(2)[A4]-modules have dimensions 1 and 2.
- **EXACT_COMBINATORIAL:** C3 orbit profiles are (3,3) on A4/C2 and (3,3,3,3) on A4.
- **EXACT_COMPOSITION_FACTORS:** both 60-dimensional modules have multiplicities (20,20).
- **EXACT_NONISOMORPHISM:** fixed-space dimensions remain 8 versus 5 (T276-J).
- **OPEN:** full indecomposable decomposition and explicit extension-class comparison.
- **NOT CLAIMED:** equal composition factors do not imply module isomorphism.
