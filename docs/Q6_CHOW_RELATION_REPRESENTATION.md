# Q6 Chow ring — exact representation on the linear relations

## 1. Degree-one presentation

Let (E=E(Q_6)), with (|E|=192), and let (mathcal F^circ) be the
nonempty proper flats of the graphic matroid (M(Q_6^{(1)})). The degree-one
presentation starts with the permutation module
[
P_1=\mathbb Q^{\mathcal F^\circ}
]
and the linear relation map
[
\delta: \mathbb Q^E_0\longrightarrow P_1,qquad
(a_e)_{e\in E}\longmapsto
\sum_{e\in E}a_e\left(\sum_{F\ni e}x_F\right),
\quad \mathbb Q^E_0=\{a:\sum_e a_e=0\}.
]
The degree-one Chow space is (A^1=P_1/\operatorname{im}\delta).

## 2. Injectivity is proved without enumerating all flats

The graphic matroid is simple: every singleton ({e}) is a rank-one flat.
If (delta(a)=0), its coefficient at (x_{\{e\}}) is (a_e).
Thus all (a_e=0). In particular (delta) is injective and
[
\dim\operatorname{im}\delta=191.
]
This gives an exact description of the relation representation without
materializing the (very large) set of all flats.

## 3. Equivariant structure

The cube automorphism group (G=C_2^6\rtimes S_6) permutes (E) and
preserves the incidence relation. Therefore (delta) is (G)-equivariant,
and the relation module is the augmentation representation
[
\mathbb Q^E_0\cong\{(a_e):\sum_ea_e=0\}.
]
In the integral basis (b_i=e_i-e_0), (i=1,\ldots,191), each edge
permutation gives an explicit (191\times191) integer matrix. The script
checks the 6 coordinate-flip and 15 coordinate-swap generators, their
permutation property, exact inverse matrices, and
[
\operatorname{tr}(g|\mathbb Q^E_0)=|E^g|-1.
]

For reference, the expected traces are:
- coordinate flip: 32 fixed edges, trace 31;
- coordinate transposition: 64 fixed edges, trace 63.

## 4. What this does and does not achieve

This is a genuine representation-theoretic component of the Chow
presentation: the full 191-dimensional relation submodule is now explicit.
It is not the whole (A^1) representation, because the permutation module
on all proper flats has not yet been decomposed. It also says nothing by
itself about (A^k) for (k\ge2) or the Lefschetz blocks.

The next exact step is to compute the permutation character on all flats
(or a complete orbit/stabilizer model for them), subtract the relation
character in degree one, and then construct the degree-two monomial and
relation modules equivariantly.

## 5. Reproduction

```bash
python scripts/q6_chow_relation_representation.py
```

The generated JSON is an exact finite certificate. It contains generator
traces and confirms the 191-dimensional augmentation action. It intentionally
does not report a full Chow-ring basis or Lefschetz rank.
