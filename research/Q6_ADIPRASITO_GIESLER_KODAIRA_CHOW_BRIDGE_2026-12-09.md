# Q6: Adiprasito–Giesler–Kodaira–Spencer bridge and exact missing comparison

**Date:** 2026-12-09  
**Status:** exact component theorems recorded; cross-theory comparison OPEN.  
**Purpose:** keep the combinatorial métro/Lefschetz programme and the permutohedral toric deformation/Torelli programme in one research plan without identifying algebraic objects that have not been compared.

## 1. Three distinct mathematical layers

The Q6 programme now has three complementary, but not yet formally identified, layers.

### A. Adiprasito: combinatorial Lefschetz on a rational manifold

The target is a triangulated rational `(d-1)`-manifold `M`, its Artinian reduction and quotient by the interior socle:
[
 B^*(M)=A^*(M)/operatorname{Soc}_{mathrm{int}}.
]
Theorem 9.2 asks for generic Lefschetz isomorphisms
[
 ell^{d-2i}:B^i(M)longrightarrow B^{d-i}(M)
]
and the stated biased Poincaré nondegeneracy. In the Q6 work, the candidate targets are (i) the genus-129 3-manifold double `#^{129}(S^1\times S^2)`, with `d=4,k=2`, and (ii) the 6-sphere with cubical 2-skeleton, with `d=7,k=3`. Their métro and Artinian/socle gates remain OPEN as detailed in [the two-target proof-obligation matrix](Q6_ADIPRASITO_9_2_TWO_TARGETS_AND_GATE_MATRIX_2026-12-09.md).

### B. Giesler 2022: toric Kodaira–Spencer map

For the standard five-dimensional permutohedron `Pi_6`, its normal fan is the type-`A_5` braid fan and the toric variety is the smooth permutohedral variety `X_{Pi_6}`. The existing theorem [Q6 permutohedral Kodaira–Spencer and infinitesimal Torelli theorem](../theorems/Q6_PERMUTOHEDRAL_KODAIRA_SPENCER_TORELLI_THEOREM.md), merged in PR #1172, verifies:
- all 62 braid-fan rays occur in the Fine support, hence the canonical-closure condition `C(Pi_6)=Pi_6`;
- six explicit interior lattice points affinely span the five-dimensional affine lattice, with a unimodular minor;
- the Giesler minimal-model fan has no Demazure roots, so its connected automorphism Lie algebra is the five-dimensional torus Lie algebra;
- for a nondegenerate Laurent polynomial with Newton polytope `Pi_6`, Giesler's 2022 theorem gives
  [
  \ker\kappa_{P,f}=\operatorname{Lie}(T)\cdot f,\qquad
  \dim\ker\kappa_{P,f}=5.
  ]
This is an exact kernel theorem conditional on nondegeneracy of the chosen Laurent polynomial. It is not a computation of the full Kodaira–Spencer image or cokernel.

### C. Giesler 2026: Jacobian rings and infinitesimal Torelli

The existing theorem also applies Giesler's *Jacobian rings and the infinitesimal Torelli Theorem* (arXiv:2601.17765) to the same `Pi_6`. The six interior points supply the non-hyperplane condition. For nondegenerate `f`, the differential of the period map on the resolved smooth birational model is injective:
[
 Phi_f:H^1(Y,T_Y)\longrightarrow
 \bigoplus_p\operatorname{Hom}
 (H^{4-p}(Y,\Omega_Y^p),H^{5-p}(Y,\Omega_Y^{p-1})).
]
This detects infinitesimal deformations, including ambient toric deformation directions that are not in the image of the hypersurface Kodaira–Spencer map.

The 2021 Fine-interior/plurigenera result is also recorded there: `dim F(Pi_6)=5`, `kappa(Y)=4`, with exact lattice-count formulae for plurigenera and canonical volume. These are combinatorial formulae; their final numerical evaluation is not claimed.

## 2. Exact Batyrev Jacobian calculations already in the repository

The companion exact Batyrev calculation is [Q6 permutohedral Batyrev interior-Jacobian dimension theorem](../theorems/Q6_PERMUTOHEDRAL_BATYREV_INTERIOR_JACOBIAN_DIMENSIONS.md), with executable audit and regression tests. Over the universal coefficient field
[
 K=\mathbb Q(A_x:x\in\Pi_6\cap M),
]
it records the exact support counts and dimensions:
[
 |\Pi_6\cap M|=2932,\quad |\operatorname{Int}(\Pi_6)\cap M|=560,
]
[
 \dim R_f^1=2926,\quad \dim R_{\mathrm{Int},f}^1=560,
]
[
 \dim R_f^2=45106,\quad
 \dim R_{\mathrm{Int},f}^2=23289,
]
[
 \dim R_{\mathrm{Int},f}^3=67984,quad
 \operatorname{rank}U_{f,3}=170308.
]
The corrected degree-two interior dimension is 23289; the former 5199 value is explicitly withdrawn. The degree-three result uses the exact face-resolution Euler characteristic, not an assumption that the displayed generators are independent.

These are dimensions over a universal rational-function field. They are not explicit rational coefficient matrices, not period-map matrices, and not a comparison with the AHK matroid Chow ring.

## 3. What the shared permutohedral geometry does and does not give

There is a legitimate common geometric object:
[
 A^*(M_{12}^{\mathrm{full}})\cong A^*(X_{\Pi_6}),
]
where the full Q6 Hodge-12 matroid Chow ring has Hilbert vector
[
 (1,57,302,302,57,1).
]
The Giesler hypersurface is also built from the same permutohedral normal fan. This lets us put the two theories on the same toric variety / braid-fan geometry.

It does **not** yet give a graded-ring isomorphism
[
 R_{\mathrm{Int},f}\stackrel{?}{\cong} A^*(M_{12}^{\mathrm{full}})
]
or identify the AHK degree functional with a Jacobian-ring residue, a period pairing, or a Chow degree. The dimensions already warn against an unqualified identification: for example, the recorded `dim R_Int,f^2=23289` is not the AHK degree-two dimension 302. A comparison could involve a quotient, subquotient, eigenspace, associated graded, or a different grading, but none may be asserted without constructing and proving the map.

Likewise, the AHK Chow ring belongs to the permutohedral toric variety and its fan; Giesler's `R_{Int,f}` depends on the hypersurface polynomial `f`. The common fan alone is not enough to identify them.

## 4. The actual bridge to construct

The cross-theory project should be stated as a sequence of exact maps, not a vague claim that the theorems reinforce one another.

1. **Fix the carrier and grading.** Specify the permutohedral toric variety, the chosen nondegenerate `f`, the AHK Chow ring, the Batyrev Jacobian ring, and the interior module, all with explicit grading conventions.
2. **Construct a candidate comparison.** Determine whether the relevant object is a quotient or subquotient of `R_{Int,f}`, a primitive/ambient piece of the Jacobian ring, or a deformation/period graded piece. Do not force a map solely from a dimension coincidence.
3. **Define the map on generators.** Use the 62 braid-fan rays, facet generators `g_S(f)`, logarithmic derivatives, and AHK divisor generators. State the image of each generator and prove the linear and Stanley–Reisner relations are respected.
4. **Check dimensions degree by degree.** Compare kernels and cokernels with the exact Hilbert vectors. The known dimensions above are hard constraints, not adjustable coefficients.
5. **Compare pairings.** Prove whether AHK's degree pairing corresponds to a residue/Jacobian pairing or to a polarization on the relevant Hodge piece. Verify nondegeneracy and normalization exactly.
6. **Only then connect to Adiprasito.** If the comparison yields a subquotient of the Artinian/socle algebra used in Theorem 9.2, prove compatibility of multiplication by the chosen Lefschetz element and the biased Poincaré pairing. Otherwise the Adiprasito and Giesler results remain parallel theorems on related but distinct structures.

## 5. Relation to the Chow vector task

The exact permutohedral Chow vector remains a separate concrete target:
[
 t_i=\deg_{AHK}(B_i).
]
It must be computed from the linear and Stanley–Reisner relations in the AHK Chow ring, with exact rational arithmetic. No coefficient may be inferred from the Giesler Jacobian dimensions or guessed from symmetry. Once the Chow vector and degree pairing are computed, they can be used as input for Step 5 above; they do not themselves prove the comparison.

## 6. Status matrix

| Component | Status |
|---|---|
| Adiprasito Theorem 9.2 statement and Q6 target split | **FORMALIZED / APPLICATION OPEN** |
| Q6 métro Conditions (1)–(3), (5′)–(6′) | **OPEN** |
| Permutohedral Fine-support and canonical-closure certificates | **EXACT_CERTIFICATE** |
| Giesler 2022 Kodaira–Spencer kernel, for nondegenerate `f` | **CONDITIONAL THEOREM APPLICATION** |
| Giesler 2026 infinitesimal Torelli, for nondegenerate `f` | **CONDITIONAL THEOREM APPLICATION** |
| Universal-field Batyrev Jacobian dimensions | **EXACT_CERTIFICATE** |
| Explicit rational specialization and period-map matrices | **OPEN** |
| Exact AHK Chow vector `t_i` | **OPEN** |
| AHK–Batyrev/Giesler graded comparison and pairing compatibility | **OPEN** |
| Transfer of Giesler data into Adiprasito's `B^*(M)` | **OPEN** |

## References

- K. Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, §§7.1, 9.2–9.4: https://arxiv.org/abs/1812.10454
- J. Giesler, *The Kodaira–Spencer map for minimal toric hypersurfaces*, arXiv:2203.01092v4: https://arxiv.org/abs/2203.01092
- J. Giesler, *Jacobian rings and the infinitesimal Torelli Theorem*, arXiv:2601.17765: https://arxiv.org/abs/2601.17765
- Existing Q6 theorem: `theorems/Q6_PERMUTOHEDRAL_KODAIRA_SPENCER_TORELLI_THEOREM.md`
- Existing exact Jacobian calculation: `theorems/Q6_PERMUTOHEDRAL_BATYREV_INTERIOR_JACOBIAN_DIMENSIONS.md`
- Existing Adiprasito target matrix: `research/Q6_ADIPRASITO_9_2_TWO_TARGETS_AND_GATE_MATRIX_2026-12-09.md`


## 7. Exact obstruction found: the naive facet-generator map collapses

The proposed degree-one assignment (x_S\mapsto[g_S(f_A)]) has now been audited exactly. For every nonempty proper subset (S\subset[6]), the existing facet expression satisfies
[
g_S(f_A)=
\left(\sum_{i\in S}b_i-\frac{|S|(|S|-1)}2\right)F_0+
\sum_{j=1}^5(\mathbf1_{j\in S}-\mathbf1_{6\in S})F_j.
]
This follows from the affine identity for the facet slack on the hyperplane \(\sum_i x_i=15\). Thus the 62 expressions span exactly the same six-dimensional space as the six logarithmic Jacobian generators. They all vanish in the quotient by \((F_0,\ldots,F_5)\).

The identity has been checked for all 62 facets and all 2,932 lattice support points (181,784 exact integer checks), with exact rank six for the 62-by-6 coefficient matrix. See [the exact obstruction theorem](../theorems/Q6_GIESLER_AHK_DEGREE1_OBSTRUCTION.md), its executable audit `scripts/q6_giesler_ahk_degree1_obstruction.py`, and regression test.

This rules out only the naive facet-to-Jacobian-quotient map. The next comparison must instead use a separately defined graded piece of the interior Jacobian module, a period/deformation space, or a residue/polarization construction. The exact dimensions \(57\) in AHK degree one and \(560\) in the interior Jacobian degree one remain constraints; no arbitrary quotient of dimension 57 is asserted.
