# Q6: Adiprasito–Giesler–Kodaira–Chow bridge

**Status:** OPEN — component theorems are recorded; the cross-theory comparison is not yet proved.

## 1. Three distinct layers

### Adiprasito: manifold Lefschetz

Theorem 9.2 concerns the Artinian reduction of a triangulated rational manifold, modulo its interior socle:
\[
B^*(M)=A^*(M)/\operatorname{Soc}_{\mathrm{int}}.
\]
It asserts generic Lefschetz isomorphisms
\[
\ell^{d-2i}:B^i(M)\longrightarrow B^{d-i}(M)
\]
and the stated biased Poincaré nondegeneracy. The two Q6 targets and their separate proof obligations are recorded in Q6_ADIPRASITO_9_2_TWO_TARGETS_AND_GATE_MATRIX_2026-12-09.md. The métro conditions and the Artinian/socle calculations remain open.

### Giesler 2022: Kodaira–Spencer

The existing Q6 permutohedral theorem verifies the Fine-support and canonical-closure hypotheses for the standard five-dimensional permutohedron \(\Pi_6\), the affine spanning of six interior lattice points, and the absence of Demazure roots in the Giesler minimal-model fan. For a nondegenerate Laurent polynomial \(f\) with Newton polytope \(\Pi_6\), it applies Giesler's theorem to obtain
\[
\ker\kappa_{P,f}=\operatorname{Lie}(T)\cdot f,\qquad
\dim\ker\kappa_{P,f}=5.
\]
This is conditional on nondegeneracy of \(f\); it is a kernel statement, not a computation of the full Kodaira–Spencer image or cokernel.

### Giesler 2026: infinitesimal Torelli

The same polytope satisfies the non-hyperplane condition on its interior lattice points. For nondegenerate \(f\), Giesler's infinitesimal-Torelli theorem gives injectivity of the differential of the period map on the specified resolved smooth model. Its Hodge-theoretic description uses the Batyrev Jacobian ring and the interior module \(R_{\mathrm{Int},f}\), including ambient deformation directions not induced by varying the hypersurface equation.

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
The former degree-two interior value 5199 is withdrawn; the corrected value is 23289. These are universal-field dimensions, not explicit period-map matrices or an identification with the AHK Chow ring.

## 3. The common toric geometry is not an algebra identification

The full Q6 Hodge-12 matroid Chow ring is
\[
A^*(M_{12}^{\mathrm{full}})\cong A^*(X_{\Pi_6})
\]
with Hilbert vector
\[
(1,57,302,302,57,1).
\]
Giesler's hypersurface is built from the same permutohedral geometry, but \(R_{\mathrm{Int},f}\) depends on \(f\). The common fan alone does not identify these graded algebras. The dimension 23289 in Jacobian degree two, for example, is not the AHK degree-two dimension 302.

## 4. Correct geometric bridge: ambient restriction

A more natural comparison is the cohomological map
\[
A^*(M_{12}^{\mathrm{full}})
\simeq H^{2*}(X_{\Pi_6},\mathbb Q)
\xrightarrow{\ \widetilde\pi^*\ }
H^{2*}(\widetilde P,\mathbb Q)
\xrightarrow{\ i^*\ }
H^{2*}(Y,\mathbb Q),
\]
where \(\widetilde P\to X_{\Pi_6}\) is the resolved Giesler toric birational model and \(Y\subset\widetilde P\) is the smooth resolved hypersurface. This is a graded ring map under the stated smooth projective resolution data. Its kernel and image have not yet been computed.

Since \(Y\) is a fourfold, its degree-ten cohomology vanishes, so the top AHK degree \(A^5\) maps to zero. The full AHK ring therefore cannot inject into \(H^{2*}(Y)\). The actual ambient image is the quotient by the kernel of restriction. Weak Lefschetz gives further injectivity only if the resolved hypersurface is verified to be a smooth ample divisor; nondegeneracy alone does not establish that hypothesis.

The ambient image and the variable Hodge-theoretic part described by Giesler's Jacobian/interior module are different pieces of the cohomology problem. No direct map from the AHK ring to \(R_{\mathrm{Int},f}\), and no canonical direct-sum decomposition, is asserted.

## 5. Exact obstruction to the naive facet map

The audit in Q6_GIESLER_AHK_DEGREE1_OBSTRUCTION.md proves that the 62 affine facet expressions \(g_S(f)\) lie in the six-dimensional span of \(f\) and its five logarithmic derivatives. They vanish in the corresponding Jacobian quotient. Therefore \(x_S\mapsto[g_S(f)]\) cannot realize the 57-dimensional AHK degree-one component.

The ambient restriction map above avoids this collapsed assignment. It is the current candidate bridge.

## 6. Next proof obligations

1. Fix the actual smooth projective toric resolution and the strict-transform hypersurface used by Giesler.
2. Compute the pullback of the 62 toric divisor classes to the resolution.
3. Compute the restriction map degree by degree and its kernel \(I_Y\).
4. Verify ampleness (or determine the precise nef-and-big situation) of the restricted permutohedral class.
5. Identify the ambient and variable Hodge pieces and their polarization.
6. Only then test compatibility with Adiprasito's biased Poincaré pairing and the Q6 métro construction.

## References

- Adiprasito, Combinatorial Lefschetz Theorems Beyond Positivity, §§7.1 and 9.2–9.4: https://arxiv.org/abs/1812.10454
- Giesler, The Kodaira–Spencer map for minimal toric hypersurfaces: https://arxiv.org/abs/2203.01092
- Giesler, Jacobian rings and the infinitesimal Torelli Theorem: https://arxiv.org/abs/2601.17765
- Q6 Giesler/Kodaira theorem: theorems/Q6_PERMUTOHEDRAL_KODAIRA_SPENCER_TORELLI_THEOREM.md
- Q6 exact Jacobian dimensions: theorems/Q6_PERMUTOHEDRAL_BATYREV_INTERIOR_JACOBIAN_DIMENSIONS.md
- Q6 ambient cohomology bridge: theorems/Q6_AHK_GIESLER_AMBIENT_COHOMOLOGY_BRIDGE.md
