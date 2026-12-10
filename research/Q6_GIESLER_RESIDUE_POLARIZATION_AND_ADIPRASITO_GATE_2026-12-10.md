# Q6: residue polarization and the Adiprasito métro gate

**Date:** 2026-12-10  
**Status:** exact pairing structure PROVED; explicit residue-coordinate matrices OPEN; Adiprasito métro bridge OPEN.

## 1. Geometric setting and the already established bridge

Keep the notation of `Q6_AHK_GIESLER_PRIMITIVE_HODGE_ISOMORPHISM.md`: (X=X_{\Pi_6}) is the smooth projective permutohedral toric fivefold, (Y_A\subset X) is the smooth ample fourfold cut out by the universal generic nondegenerate Laurent polynomial, (Z_f=Y_A\cap(\mathbb C^*)^5), and
[
P^4(Y_A)=\ker(i_*:H^4(Y_A,\mathbb Q)\to H^6(X,\mathbb Q)).
]
The boundary-kernel theorem gives
[
P^4(Y_A)\xrightarrow{\sim}W_4H^4(Z_f),
qquad
P^4(Y_A)^{5-k,k-1}\cong R^k_{\mathrm{Int},f},
quad k=1,\ldots,5.
]
The primitive Hodge dimensions are
[
(560,23289,67984,23289,560).
]
These are vector-space/Hodge-component identifications; they do not assert a ring isomorphism with the interior Jacobian module.

## 2. The exact polarization pairing that follows formally

Let
[
Q_Y(\alpha,\beta)=\int_{Y_A}\alpha\smile\beta,
qquad \alpha,\beta\in P^4(Y_A,\mathbb Q).
]
Because (Y_A) is a smooth projective complex fourfold, Poincaré duality makes (Q_Y) nondegenerate on (H^4(Y_A)). The ambient summand (i^*H^4(X)) is nondegenerate, and (P^4(Y_A)) is its orthogonal complement. Therefore (Q_Y|_{P^4(Y_A)}) is nondegenerate.

The Hodge decomposition is orthogonal except for complementary types. In the Giesler index convention, this gives exact perfect pairings
[
oxed{
R^k_{\mathrm{Int},f}\times R^{6-k}_{\mathrm{Int},f}
\longrightarrow\mathbb C,
\qquad k=1,\ldots,5,
}
]
defined by transporting (Q_Y) through the Hodge-component isomorphisms. The only nonzero Hodge-type blocks are
[
(4,0)\times(0,4),quad
(3,1)\times(1,3),quad
(2,2)\times(2,2),
]
and their reversed blocks. Thus the index involution is exactly (k\leftrightarrow6-k), not (k\leftrightarrow5-k).

For a primitive class (\alpha\in H^{p,q}(Y_A)), the Hodge–Riemann sign in complex dimension four is
[
i^{p-q}\,Q_Y(\alpha,\overline\alpha)>0
quad(\alpha\ne0).
]
Consequently the Hermitian forms have signs:
- (p-q=4), type ((4,0)): (+Q_Y(\alpha,\bar\alpha)>0);
- (p-q=2), type ((3,1)): (-Q_Y(\alpha,\bar\alpha)>0);
- (p-q=0), type ((2,2)): (+Q_Y(\alpha,\bar\alpha)>0);
with the conjugate types giving the same real positivity statement.

This proves perfectness and the Hodge–Riemann signature pattern of the transported Giesler pairing. It does **not** yet give a numerical matrix in a chosen monomial/residue basis.

## 3. What an explicit residue matrix requires

Choose, for each (k), a certified basis (e^{(k)}_1,\ldots,e^{(k)}_{d_k}) of (R^k_{\mathrm{Int},f}), where
[
(d_1,d_2,d_3,d_4,d_5)=(560,23289,67984,23289,560).
]
Choose explicit residue representatives and the corresponding comparison maps
[
\rho_k:R^k_{\mathrm{Int},f}\longrightarrow P^4(Y_A)^{5-k,k-1}.
]
The matrix block is then, by definition,
[
M^{(k)}_{ab}
=\int_{Y_A}\rho_k(e^{(k)}_a)\smile
\rho_{6-k}(e^{(6-k)}_b),
]
of size (d_k\times d_{6-k}). It is nonsingular by §2. For (k=1,2,3), the block sizes are respectively
[
560\times560,quad23289\times23289,quad67984\times67984.
]
The opposite blocks are transposes under the chosen dual bases.

An actual entry-by-entry certificate requires all of the following, none of which is supplied merely by the dimension vector:
1. a fixed monomial or Gröbner basis for each interior Jacobian quotient over the universal coefficient field;
2. explicit residue representatives and a normalization convention for the residue map;
3. a reduction of wedge/residue products to the top trace functional;
4. an exact arithmetic representation of the resulting coefficients and a reproducible test of nonsingularity/signature.

Until those data exist, the matrix entries and normalization constants are **OPEN**. In particular, do not call the matrices rational, diagonal, identity, or numerically known. The abstract perfect pairing above is the strongest consequence currently justified.

## 4. AHK and Adiprasito: the precise non-identification

The AHK source ring is the Chow ring of the braid fan. Its simplicial complex is the order complex of the proper nonempty subsets of ([6]), the barycentric subdivision of (partial\Delta^5), hence a PL (4)-sphere. The AHK degree-five functional and its 126 (S_6)-orbit coordinates are exact. Restricting this ambient ring to (Y_A) gives the Gorenstein algebra
[
Q_Y=\operatorname{im}(H^{2*}(X)\to H^{2*}(Y_A)),
\qquad \operatorname{Hilb}(Q_Y)=(1,57,302,57,1).
]
Its Lefschetz operator is the ample class (i^*D), and its Hodge–Riemann forms come from the smooth projective fourfold.

This does not construct the Adiprasito object. For the Q6 three-manifold target
[
M_3=D(H)\cong\#^{129}(S^1\times S^2),
qquad d=4, k=2,
]
the métro conditions (5′) and (6′) require the specified (H_0)-inclusion maps. The separate (S^6) target has (d=7,k=3) and requires the corresponding checks through (H_1). These are homological conditions on an actual codimension-zero railway; they cannot be inferred from the braid fan, the toric hypersurface, or the Hodge numbers.

The exact AHK–Giesler bridge also does not create a graded algebra map from (Q_Y) to (R_{\mathrm{Int},f}): positive-degree ambient classes vanish under restriction to (Z_f), while the Giesler module is identified with the primitive complement. Any proposed comparison must therefore be a separately constructed map, correspondence, or controlled degeneration, with its source, target, grading, multiplication, and Lefschetz compatibility specified.

## 5. Next decisive tests

| Gate | Exact test | Current status |
|---|---|---|
| Residue bases | Gröbner-certified bases of all five (R^k_{\mathrm{Int},f}) | OPEN |
| Residue comparison | Explicit ρ_k and normalization | OPEN |
| Polarization blocks | Compute (M^{(k)}), verify nonsingularity and Hodge–Riemann signs | Abstract perfectness PROVED; entries OPEN |
| (M_3) métro | Construct railway and verify Conditions (1)–(3), then both (H_0) inclusions (5′)–(6′) | OPEN |
| (S^6) métro | Construct railway and verify Conditions (1)–(3), then inclusions through (H_1) | OPEN |
| Algebra comparison | Give an explicit graded map/correspondence/degeneration compatible with the Lefschetz element | OPEN |

## 6. Classification

- **PROVED:** transported Giesler pairings (R^k_{\mathrm{Int},f}\times R^{6-k}_{\mathrm{Int},f}\to\mathbb C) are perfect.
- **PROVED:** Hodge–Riemann sign pattern on the three primitive Hodge blocks is (+,-,+) for types ((4,0),(3,1),(2,2)).
- **OPEN:** explicit residue representatives, normalization constants, and all numerical pairing-matrix entries.
- **OPEN:** Q6 (M_3) and (S^6) métro constructions and their required homology inclusions.
- **OPEN:** any algebra map connecting the permutohedral AHK quotient to the Q6 métro Artinian/socle algebra.

## References

- Q6 AHK–Giesler primitive Hodge isomorphism: `theorems/Q6_AHK_GIESLER_PRIMITIVE_HODGE_ISOMORPHISM.md`.
- Q6 AHK ambient cohomology bridge: `theorems/Q6_AHK_GIESLER_AMBIENT_COHOMOLOGY_BRIDGE.md`.
- Q6 exact toric-boundary kernel: `theorems/Q6_AHK_GIESLER_TORUS_RESTRICTION_OBSTRUCTION.md`.
- Q6 exact AHK degree-five vector: `theorems/Q6_AHK_DEGREE5_EXACT_CHOW_VECTOR.md`.
- Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, Theorem 9.2, arXiv:1812.10454.
- Deligne, *Théorie de Hodge II*, Publ. Math. IHÉS 40 (1971).
