# Q6: Adiprasito–Giesler–Kodaira–Chow bridge

**Status:** PARTIALLY PROVED — the permutohedral ambient restriction theorem is now exact; the comparison to Giesler's minimal model and to the Adiprasito métro algebra remains OPEN.

## 1. Three theories, three algebraic objects

### Adiprasito: manifold Lefschetz and métros

For a triangulated rational \((d-1)\)-manifold \(M\), Theorem 9.2 of Adiprasito concerns generic Artinian/socle reductions of its face ring. Its generic Lefschetz maps are
\[
\mathcal B^k(M)\xrightarrow{\ \ell^{d-2k}\ }\mathcal B^{d-k}(M).
\]
Its biased Poincaré assertion is a separate nondegeneracy statement on squarefree monomial ideals, with the combinatorial-manifold / degree-range qualification in the theorem. A métro is not just a manifold: it is a codimension-zero railway satisfying Conditions (1)–(3), (5′), and (6′), where (5′) and (6′) are homology-inclusion conditions through degree \(k-2\).

The Q6 3-manifold target \(M_3=D(H)\cong\#^{129}(S^1\times S^2)\) has \(d=4,k=2\), so the métro gates (5′)–(6′) are H0 gates. The separate six-sphere target has \(d=7,k=3\), so those gates must be checked through H1. Neither target is replaced by the permutohedral hypersurface below.

### Giesler 2022: Kodaira–Spencer

The existing Q6 permutohedral theorem verifies the Fine-support and canonical-closure hypotheses for \(\Pi_6\), the affine spanning of six interior lattice points, and the absence of Demazure roots in the Giesler minimal-model fan. For a nondegenerate Laurent polynomial \(f\) with Newton polytope \(\Pi_6\),
\[
\ker\kappa_{P,f}=\operatorname{Lie}(T)\cdot f,\qquad
\dim\ker\kappa_{P,f}=5.
\]
This is a kernel theorem, not a computation of the full Kodaira–Spencer image or cokernel.

### Giesler 2026: infinitesimal Torelli

The six interior lattice points give the non-hyperplane condition. For nondegenerate \(f\), Giesler's infinitesimal-Torelli theorem gives injectivity of the differential of the period map on the specified resolved minimal-model hypersurface. Its Jacobian/interior-module formalism describes the variable mixed-Hodge side; it is not the AHK ambient Chow ring.

## 2. Exact Batyrev dimensions already certified

Over the universal coefficient field
\[
K=\mathbb Q(A_x:x\in\Pi_6\cap M),
\]
the exact Q6 calculation gives
\[
|\Pi_6\cap M|=2932,\qquad
|\operatorname{Int}(\Pi_6)\cap M|=560,
\]
\[
\dim R_f^1=2926,\quad \dim R_{\mathrm{Int},f}^1=560,
\]
\[
\dim R_f^2=45106,\quad \dim R_{\mathrm{Int},f}^2=23289,
\]
\[
\dim R_{\mathrm{Int},f}^3=67984,\quad
\operatorname{rank}U_{f,3}=170308.
\]
The former degree-two interior value 5199 is withdrawn; the corrected value is 23289. These are universal-field dimensions, not an identification with the AHK Chow ring.

## 3. Exact AHK-to-hypersurface restriction theorem

Let \(X=X_{\Pi_6}\) be the smooth projective permutohedral toric fivefold. The polytope \(\Pi_6\) defines an ample divisor \(D\). The universal generic Laurent polynomial is nondegenerate with respect to \(\Pi_6\), so its toric closure is a smooth ample fourfold \(i:Y_A\hookrightarrow X\).

The restriction map
\[
r=i^*:A^*(M_{12}^{\mathrm{full}})
\simeq H^{2*}(X,\mathbb Q)\longrightarrow H^{2*}(Y_A,\mathbb Q)
\]
has the exact degreewise data
\[
\begin{array}{c|rrrrrr}
k&0&1&2&3&4&5\\ \hline
\dim A^k(X)&1&57&302&302&57&1\\
\operatorname{rank}r_k&1&57&302&57&1&0\\
\dim\ker r_k&0&0&0&245&56&1.
\end{array}
\]
Therefore the ambient image
\[
Q_Y:=\operatorname{im}r\cong A^*(X)/\ker r
\]
has Hilbert vector
\[
\boxed{(1,57,302,57,1).}
\]

The proof uses weak Lefschetz in degrees \(0,2,4\), Poincaré duality and the Gysin map in degrees \(6,8\), and vanishing in degree \(10\). In degree 3, the transpose Gysin map is \(H^2(Y_A)\to H^4(X)\), identified with multiplication by \(D\) on \(H^2(X)\), which is injective by hard Lefschetz. In degree 4, the transpose is \(1\mapsto D\), hence rank one. The complete proof and the induced Gorenstein/Lefschetz structure are in the theorem card Q6_AHK_GIESLER_AMBIENT_COHOMOLOGY_BRIDGE.md.

The quotient \(Q_Y\) is a Poincaré-duality algebra with degree functional
\[
\deg_Y(\bar a)=\int_{Y_A}i^*a=\int_X aD.
\]
Multiplication by \(\bar D=i^*D\) gives isomorphisms
\[
\bar D^4:Q_Y^0\overset{\sim}{\longrightarrow}Q_Y^4,\qquad
\bar D^2:Q_Y^1\overset{\sim}{\longrightarrow}Q_Y^3,
\]
and the identity in degree 2. Its primitive pairings inherit the ordinary Hodge–Riemann relations from the smooth projective fourfold \(Y_A\).

The exact degree-five AHK functional has also now been computed in the 126-element S6-invariant orbit-sum basis of degree-five splines. Its 126 coordinates are committed in data/q6_ahk_degree5_chow_vector.csv and generated/checked by scripts/q6_ahk_degree5_chow_vector.py and tests/test_q6_ahk_degree5_chow_vector.py; the independent check is D_{Π6}^5=5!·6^4=155520. The remaining analytic task is the 126×126 Bergman-spherical Gram matrix, not the algebraic degree vector.

## 4. Ambient versus variable primitive cohomology

The middle cohomology splits orthogonally:
\[
H^4(Y_A,\mathbb Q)
=i^*H^4(X,\mathbb Q)\perp P^4(Y_A,\mathbb Q),
\qquad
P^4(Y_A)=\ker\!\left(i_*:H^4(Y_A)\to H^6(X)\right).
\]
The ambient summand has dimension 302. A further exact result now determines what happens when we pass to the open torus hypersurface \(Z_f=Y_A\cap(\mathbb C^*)^5\): every positive-degree ambient toric class restricts to zero on \(Z_f\), because the toric Chow ring is generated by boundary divisors. Thus the natural map \(Q_Y^2\to H^4(Z_f)\), and hence its composite to Giesler's \(R^3_{\mathrm{Int},f}\), is identically zero.

The boundary-support calculation is now exact: the kernel of \(H^4(Y_A)\to H^4(Z_f)\) is precisely \(i^*H^4(X)\), not a larger boundary subspace. Thus restriction induces an isomorphism of pure Hodge structures \(P^4(Y_A)\cong W_4H^4(Z_f)\). Giesler identifies the weight-four mixed-Hodge components \(H^{5-k,k-1}_{\mathrm{wt}=4}(Z_f)\) with \(R^k_{\mathrm{Int},f}\), so we obtain componentwise isomorphisms \(P^4(Y_A)^{5-k,k-1}\cong R^k_{\mathrm{Int},f}\). The primitive Hodge vector is exactly \((560,23289,67984,23289,560)\), with total primitive dimension 115,682. Adding the 302-dimensional ambient \((2,2)\) summand gives \(h^{2,2}(Y_A)=68,286\) and \(b_4(Y_A)=115,984\). The proof is in Q6_AHK_GIESLER_TORUS_RESTRICTION_OBSTRUCTION.md. The full proof is in Q6_AHK_GIESLER_TORUS_RESTRICTION_OBSTRUCTION.md.

The compactification \(Y_A\subset X\) is smooth and ample. The Giesler minimal-model compactification is a separate birational model; one must not transfer its cohomology or period-map statements to \(Y_A\) without checking the induced birational maps and their exceptional contributions.

## 5. Exact obstruction and corrected Giesler generators

The audit in Q6_GIESLER_AHK_DEGREE1_OBSTRUCTION.md proves that the 62 repository facet-slack expressions lie in the six-dimensional span of \(f\) and its five logarithmic derivatives. They vanish in the corresponding Jacobian quotient and cannot realize the 57-dimensional AHK degree-one component.

They are not Giesler's actual root Laurent polynomials \(w_{-\alpha}(f)\). Those are indexed by Demazure roots; the Q6 minimal-model fan has no such roots. The existing Giesler card now distinguishes these two constructions.

## 6. The precise Adiprasito boundary

The normal fan's underlying simplicial complex is the order complex of the proper nonempty subsets of \([6]\), hence the barycentric subdivision of \(\partial\Delta^5\), a PL 4-sphere. Its Stanley–Reisner ring modulo a linear system of parameters is the permutohedral Chow ring. This identifies the AHK source with a sphere-level face-ring algebra.

The quotient \(Q_Y\), however, is obtained by restricting ambient cohomology to a smooth complex fourfold. It is not thereby an Artinian/socle reduction of the face ring of \(M_3\), and it does not supply a métro. Its ordinary geometric Hard Lefschetz and Hodge–Riemann package is stronger in positivity but different in logical content from Adiprasito's generic biased pairing.

The next comparison must be an explicit graded map or controlled degeneration between \(Q_Y\) (or its primitive complement) and the Artinian/socle algebra of the Q6 3-manifold target. It must preserve the relevant Lefschetz operator and identify the squarefree ideals on which biased Poincaré nondegeneracy is required. Until that is constructed, Theorem 9.2 is not claimed for Q6.

## 7. Next proof obligations

1. Compare \(Y_A\subset X_{\Pi_6}\) with Giesler's minimal-model hypersurface and its chosen resolution; calculate exceptional contributions to cohomology.
2. Write the exact residue maps from the graded pieces of \(R_{\mathrm{Int},f_A}\) to the primitive Hodge components, with degree indexing and pairings.
3. Compute the rational AHK degree vector in a fixed monomial basis from \(a\mapsto\deg_X(aD)\).
4. Continue the separate \(M_3\) métro construction: verify Conditions (1)–(3) and the H0 inclusions (5′)–(6′). Keep the \(S^6\) target separate, with H0 and H1 inclusions.
5. Construct and audit a comparison map between the geometric ambient/primitive algebra and the Q6 métro Artinian/socle algebra. Do not infer this map from the shared braid fan.

## References

- Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, Theorems 9.1–9.2, §§9.3–9.4: https://arxiv.org/abs/1812.10454
- Giesler, *The Kodaira–Spencer map for minimal toric hypersurfaces*: https://arxiv.org/abs/2203.01092
- Giesler, *Jacobian rings and the infinitesimal Torelli Theorem*: https://arxiv.org/abs/2601.17765
- Q6 AHK restriction theorem: theorems/Q6_AHK_GIESLER_AMBIENT_COHOMOLOGY_BRIDGE.md
- Q6 exact AHK degree vector: theorems/Q6_AHK_DEGREE5_EXACT_CHOW_VECTOR.md
- Q6 AHK-to-Giesler open-restriction obstruction: theorems/Q6_AHK_GIESLER_TORUS_RESTRICTION_OBSTRUCTION.md
- Q6 exact Jacobian dimensions: theorems/Q6_PERMUTOHEDRAL_BATYREV_INTERIOR_JACOBIAN_DIMENSIONS.md
