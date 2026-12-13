# Q6 graphic matroid — symmetry compression: exact scope and next construction

## 1. Acting group

Write a cube vertex as (v=(v_1,\ldots,v_6)\in\mathbb F_2^6).
Every graph automorphism is a coordinate permutation followed by independent
coordinate flips:
[
(g_{\pi,\epsilon}v)_{\pi(i)}=v_i+\epsilon_i\pmod 2.
]
Thus
[
\operatorname{Aut}(Q_6)=C_2^6\rtimes S_6,
\qquad |\operatorname{Aut}(Q_6)|=2^6\,6!=46080.
]
This group acts on vertices, edges, square faces, flats, flags, and the
matroidal Chow presentation.

## 2. Exact orbit certificates already executable

The companion program `scripts/q6_cube_symmetry_certificate.py` enumerates
all (2^6 6!) signed coordinate permutations and verifies:

| Set | Cardinality | Orbits | Orbit size | Stabilizer |
|---|---:|---:|---:|---:|
| vertices | 64 | 1 | 64 | 720 |
| edges | 192 | 1 | 192 | 240 |
| square faces | 240 | 1 | 240 | 192 |

These are exact finite checks. They certify the group action on the
0-, 1-, and square-face sets; they do not yet enumerate the orbits of all
matroid flats.

## 3. What symmetry compression may and may not do

Let (A=A^*(M(Q_6^{(1)}))\otimes\mathbb Q), and let
(L:A^k\to A^{62-k}) be multiplication by a
(operatorname{Aut}(Q_6))-invariant ample class. Then (L) is equivariant.
Over characteristic zero, the representations are semisimple, so
[
A^k\cong\bigoplus_{\lambda} V_\lambda\otimes
\operatorname{Hom}_{G}(V_\lambda,A^k),
]
and (L) decomposes into maps on the multiplicity spaces:
[
L\cong\bigoplus_{\lambda}
I_{V_\lambda}\otimes L_\lambda.
]
Consequently
[
\operatorname{rank}(L)=
\sum_{\lambda}\dim(V_\lambda)\,
\operatorname{rank}(L_\lambda).
]
A mere quotient by flat orbits computes at most invariant data and is not
sufficient to recover the full rank. Any compressed Lefschetz certificate
must retain stabilizer representations / character data and multiplicities,
or use an independently proved basis reduction.

## 4. Correct construction pipeline

1. Represent a graphic flat by its connected-component partition of the
   64 cube vertices; its edge set is the union of all cube edges internal
   to the blocks.
2. Canonicalize partitions under (C_2^6\rtimes S_6), retaining the orbit
   size and stabilizer.
3. Build the *flag incidence* data between flat orbits, with exact
   multiplicities. Orbit counts alone are not incidence data.
4. Construct the degree-(k) part of the Chow presentation from variables
   (x_F), incomparability relations, and linear relations. The action on
   relation spaces must be retained, not just the action on generators.
5. Decompose each degree and relation space into rational irreducible
   representations (or use exact equivariant row reduction).
6. Construct multiplication by the invariant ample class on each
   multiplicity space and certify ranks over (mathbb Q).
7. For Hodge–Riemann, construct the primitive bilinear forms and certify
   their signatures exactly (e.g. via rational congruence / LDL decompositions).

## 5. Lefschetz statement versus explicit computation

For the graphic matroid (M), the rank is 63 and the Chow socle degree
is 62. The AHK theorem guarantees, for an ample class (ell),
[
\ell^{62-2k}:A^k(M)_\mathbb R\longrightarrow
A^{62-k}(M)_\mathbb R
]
is an isomorphism for (0\leq k\leq31), together with Hodge–Riemann.
This theorem application is distinct from a Q6-specific matrix certificate.
The latter remains open until the full quotient spaces, equivariant blocks,
and exact rank/signature certificates have been generated.

## 6. Reproduction

```bash
python scripts/q6_cube_symmetry_certificate.py
```

The program writes `q6_cube_symmetry_certificate.json`. Its claims are
limited to the group order and the three transitivity checks listed above.
