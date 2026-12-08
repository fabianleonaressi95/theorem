# Site-resolved PSU–Anti-Twin defect: V4 irreducible decomposition

**Date:** 2026-12-08  
**Status:** exact finite-group algebra plus finite-cutoff computation.

## 1. The object being decomposed

For each six-dimensional lattice index (n\in\mathbb Z^6), define the two acceptance functions on the 64 hexagram labels:
[
a_\pm(n,v)=\mathbf 1_W(P_\perp n\pm\lambda q(v)).
]
The label-resolved sheet defect is
[
d_n(v)=a_+(n,v)-a_-(n,v)\in\{-1,0,+1\}.
]
The site-aggregated defect from the previous study is
[
\mathcal D_{\rm sheet}(n)=\sum_{v=0}^{63}d_n(v).
]
Thus the previous L1 difference across sites is not the same quantity as the label-level L1 norm (\sum_{n,v}|d_n(v)|); this report records both.

## 2. V4 action and projectors

Let (C(v)=63-v) be global yin/yang complement and (T(v)=8L+U) exchange the two 3-bit trigrams in (v=L+8U). They commute and are involutions, so (V_4=\{e,C,T,CT\}).

For a label function (f\in\mathbb R^{64}), the four orthogonal character projectors are:
[
P_{\chi_C,\chi_T}f(v)=\frac14\left[
f(v)+\chi_C f(Cv)+\chi_T f(Tv)+\chi_C\chi_T f(CTv)
\right].
]
The four irreps are (++), (-+), (+-), (--), with the implementation labels shown in the JSON report. These are exact orthogonal idempotents and satisfy:
[
f=\sum_\chi P_\chi f,\qquad
\|f\|_2^2=\sum_\chi\|P_\chi f\|_2^2.
]

The trivial isotypic component is invariant under C and T, hence constant on each V4 orbit. This action has 20 orbits, not one transitive orbit, so its invariant subspace has dimension 20 rather than 1. The scalar site defect is the sum of these orbit-constant values:
[
\\mathcal D_{\\rm sheet}(n)=\\sum_{v=0}^{63}(P_{++}d_n)(v).
]
The three nontrivial isotypic components have zero total sum over the 64 labels at each site. Thus the scalar site defect depends only on the trivial isotypic component, but it does not determine that component: orbit-to-orbit variations within the trivial sector are lost by summation. The three nontrivial components describe label-pattern asymmetries invisible to the scalar site count.

## 3. Numerical protocol

Compute (d_n(v)) directly for all labels in (n\in[-R,R]^6), chunked in memory. Report:
- total PSU and Anti-Twin accepted label pairs;
- label-resolved L1 defect and number of sites with any label mismatch;
- site-aggregated defect sum, L1, and maximum magnitude;
- squared L2 energy and support count for each V4 irrep;
- Parseval residual for the four projected components.

Cutoffs R=5,6 use the same (w=0.6), \(\lambda=0.15\). No reciprocal grid is needed: this isolates the combinatorial origin of the odd channel before further diffraction calculations.

## 4. Interpretation rules

- A nonzero site sum means unequal PSU/Anti-Twin acceptance counts at that lattice site; the trivial isotypic component additionally resolves the imbalance orbit by orbit.
- Nontrivial irreps identify label-resolved mismatch patterns that cancel when summed over all 64 labels at a site.
- Equal global sheet counts do not imply sitewise equality or vanishing defect.
- V4 decomposition is a representation-theoretic classification, not a physical identification of a new field or particle.
- Finite R=5,6 energies do not establish an infinite-volume limit, a diffraction theorem, ZPE, or a spacetime wormhole model.

## 5. Reproduction

```bash
pytest -q tests/test_q6_sheet_defect_v4.py
python -m src.q6_sheet_defect_v4 --bounds 5 6 --window 0.6 --coupling 0.15 --output q6_sheet_defect_v4_R5_R6.json
```
