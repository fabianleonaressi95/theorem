# Q6 permutohedral AHK-to-Giesler bridge through ambient cohomology

**Status:** canonical graded-ring map specified under the resolved toric-model data; image/kernel and Lefschetz compatibility OPEN. This is a geometric bridge, not an identification of the AHK ring with the interior Jacobian ring.

## 1. Geometric data

Let (X=X_{\Pi_6}) be the smooth projective five-dimensional permutohedral toric variety. The full Q6 Hodge-12 matroid Chow ring is canonically identified with its toric Chow ring:
[
A^*(M_{12}^{\mathrm{full}})_{\mathbb Q}\cong A^*(X)_{\mathbb Q}
\cong H^{2*}(X,\mathbb Q).
]

For a nondegenerate Laurent polynomial (f) with Newton polytope (\Pi_6), let (P) be the Giesler minimal toric model and let (\pi:P\to X) be the toric birational morphism recorded in the existing Q6 Giesler theorem. Choose a smooth projective toric resolution (\rho:\widetilde P\to P) for which the strict transform / resolved hypersurface (i:Y\hookrightarrow\widetilde P) is smooth, as in the functorial resolution used in Giesler's infinitesimal-Torelli theorem. Put (\widetilde\pi=\pi\circ\rho).

The maps (\widetilde\pi) and (i) induce pullback and restriction maps on rational cohomology.

## 2. The canonical ambient restriction map

**Proposition 2.1 (ambient AHK-to-hypersurface map).** Under the smooth projective resolution data above, the composite
[
\mathcal R_Y:=i^*\circ\widetilde\pi^*:
H^{2*}(X,\mathbb Q)\longrightarrow H^{2*}(Y,\mathbb Q)
]
is a graded ring homomorphism. Via the AHK/permutohedral identification, it gives
[
\boxed{
\mathcal R_Y:
A^*(M_{12}^{\mathrm{full}})_{\mathbb Q}
\longrightarrow H^{2*}(Y,\mathbb Q).
}
]

**Proof.** Pullback in cohomology for continuous maps and restriction to a smooth subvariety preserve cup products and the unit. Their composite is therefore a graded ring homomorphism. The source identification is the established Q6 full-Hodge-12 AHK theorem. \(\square\)

This is the correct first bridge: it uses the common permutohedral ambient geometry, not the 62 facet polynomials as putative independent Jacobian classes.

## 3. Immediate dimension obstruction and quotient

Since (\dim_{\mathbb C}Y=4), one has (H^{2k}(Y,\mathbb Q)=0) for (k>4). In particular,
[
\mathcal R_Y(A^5(M_{12}^{\mathrm{full}}))=0.
]
But (\dim A^5(M_{12}^{\mathrm{full}})=1). Hence the full six-degree AHK ring cannot inject as a graded ring into the cohomology of the fourfold hypersurface.

Define the homogeneous ideal
[
I_Y:=\ker\mathcal R_Y\subset A^*(M_{12}^{\mathrm{full}}).
]
Then the actual ambient subring on (Y) is exactly
[
A^*(M_{12}^{\mathrm{full}})/I_Y
\cong\operatorname{im}\mathcal R_Y
\subset H^{2*}(Y,\mathbb Q).
]
This is a formal first-isomorphism-theorem statement; it does not yet compute (I_Y).

## 4. Ambient versus variable Hodge structure

The source of (\mathcal R_Y) consists of classes pulled back from the toric ambient space. These are the ambient algebraic classes. Giesler's 2026 Jacobian-ring / infinitesimal-Torelli theorem, by contrast, describes the relevant Hodge pieces and the differential of the period map using the Batyrev Jacobian ring and the interior module (R_{\mathrm{Int},f}), including deformation directions not induced by varying the hypersurface equation inside a fixed ambient model.

Thus the two theories meet in the cohomology of (Y), but play different roles:
- the AHK ring supplies ambient algebraic classes and its own degree/Lefschetz structure;
- the Jacobian/interior module describes the hypersurface's variable Hodge-theoretic data and the infinitesimal period map.

No direct graded-ring map (A^*_{\mathrm{AHK}}\to R_{\mathrm{Int},f}) is asserted. Nor is the variable Hodge part assumed to be a canonical direct-sum complement to the ambient image: that requires a primitive decomposition and a specified polarization in the actual resolved model.

## 5. What can be concluded from weak Lefschetz

If, in addition, (Y\subset\widetilde P) is a smooth ample divisor in a smooth projective fivefold (\widetilde P), the weak Lefschetz theorem gives
[
H^q(\widetilde P,\mathbb Q)\longrightarrow H^q(Y,\mathbb Q)
]
as an isomorphism for (q<4) and an injection for (q=4). In particular, it is injective in even degrees (0,2,4).

However, the hypotheses “smooth ample divisor” must be verified for the actual Giesler resolution. A nondegenerate Laurent polynomial and a toric birational morphism alone do not establish ampleness on the chosen resolution. Without that verification, no injectivity claim is made for (\mathcal R_Y) in degrees one or two. In all cases degree five is killed by dimension.

## 6. Lefschetz compatibility is a separate theorem

Let (\ell\in A^1(X)\) be an ample permutohedral class. Its pullback (\widetilde\pi^*\ell) is nef, not automatically ample, on a birational toric resolution. Its restriction (i^*\widetilde\pi^*\ell) need not be ample on (Y). Consequently:
1. AHK Hard Lefschetz and Hodge–Riemann hold on (A^*(M_{12}^{\mathrm{full}})), by the established AHK/toric theorem.
2. They do not automatically descend to the quotient by (I_Y).
3. They do not automatically hold for the restricted class on (Y).
4. The Giesler period-map injectivity theorem is not a substitute for these missing Lefschetz/polarization checks.

The next exact geometric tasks are to compute the toric pullback of the 62 divisor classes on the chosen resolution, determine the kernel (I_Y) degree by degree, and verify whether the selected permutohedral class remains ample (or only nef and big) on the hypersurface.

## 7. Exact separation from the failed facet-generator map

The independent audit in [Q6 Giesler–AHK degree-one obstruction](Q6_GIESLER_AHK_DEGREE1_OBSTRUCTION.md) proves that the 62 affine facet expressions (g_S(f)) lie in the six-dimensional logarithmic-Jacobian span. Hence they vanish in the logarithmic-Jacobian quotient and cannot realize the 57-dimensional AHK degree-one component.

Proposition 2.1 avoids that failure: it uses the geometric pullback/restriction map on cohomology. It is not defined by sending (x_S) to (g_S(f)).

## 8. Status matrix

| Claim | Status |
|---|---|
| (A^*_{\mathrm{AHK}}\cong H^{2*}(X_{\Pi_6})) | **ESTABLISHED** |
| Resolved toric morphism and smooth hypersurface model | **CONDITIONAL ON THE CHOSEN RESOLUTION DATA** |
| Composite ambient restriction map (\mathcal R_Y) | **DEFINED / FORMAL** |
| (A^5_{\mathrm{AHK}}\to H^{10}(Y)) is zero | **PROVED BY DIMENSION** |
| Degreewise kernel (I_Y) and image dimensions | **OPEN** |
| Weak Lefschetz injectivity | **CONDITIONAL ON AMPLENESS** |
| Compatibility of AHK ample class with (Y) | **OPEN** |
| Identification with Giesler's (R_{\mathrm{Int},f}) | **NOT ASSERTED / OPEN** |
| Compatibility with Adiprasito's biased Poincaré pairing | **OPEN** |

## References

- Q6 full Hodge-12 AHK/permutohedral theorem: `theorems/Q6_FULL_HODGE12_AHK_PERMUTOHEDRAL_THEOREM.md`.
- Q6 Giesler/Kodaira–Spencer and infinitesimal Torelli theorem: `theorems/Q6_PERMUTOHEDRAL_KODAIRA_SPENCER_TORELLI_THEOREM.md`.
- Q6 exact Batyrev interior-Jacobian dimensions: `theorems/Q6_PERMUTOHEDRAL_BATYREV_INTERIOR_JACOBIAN_DIMENSIONS.md`.
- Giesler, *The Kodaira–Spencer map for minimal toric hypersurfaces*, arXiv:2203.01092.
- Giesler, *Jacobian rings and the infinitesimal Torelli Theorem*, arXiv:2601.17765.
