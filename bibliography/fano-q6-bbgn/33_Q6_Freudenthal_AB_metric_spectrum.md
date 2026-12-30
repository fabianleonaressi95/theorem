# Q6 A/B subspace sheaves — metric Laplacian comparison

**Status: NUMERIC** for the metric spectra below. The underlying cochain identities, ranks and Betti numbers remain **EXACT_CERTIFICATE** as recorded in dossier 32. The interpretation as a canonical BBGN/Fano model and any neural advantage remain **OPEN**.

## Metric choice

For each simplex \(\sigma\), the stalk is the rational subspace
\[
W_\sigma=\operatorname{span}_{\mathbb Q}(e_0,v_i:i\in I(\sigma))\subset\mathbb Q^4.
\]
Equip \(W_\sigma\) with the Euclidean inner product induced from the standard inner product on \(\mathbb R^4\). If \(B_\sigma\) is the deterministic local basis matrix whose columns are the selected ambient vectors, its local Gram matrix is
\[
G_\sigma=B_\sigma^{\mathsf T}B_\sigma.
\]
The cochain inner product is the orthogonal direct sum of these local metrics. This choice retains the actual relative geometry of the embedded subspaces; it does not declare the local coordinate bases orthonormal.

## Laplacian

For the coboundary \(\delta_k:C^k\to C^{k+1}\), let \(G_k\) be the block-diagonal Gram matrix on \(C^k\). The adjoint is
\[
\delta_k^*=G_k^{-1}\delta_k^{\mathsf T}G_{k+1}.
\]
We use
\[
\Delta_k=\delta_{k-1}\delta_{k-1}^*+\delta_k^*\delta_k.
\]
The numerical solver uses the equivalent generalized symmetric eigenproblem
\[
K_kx=\lambda G_kx,
\]
where
\[
K_k=G_k\delta_{k-1}G_{k-1}^{-1}\delta_{k-1}^{\mathsf T}G_k
+\delta_k^{\mathsf T}G_{k+1}\delta_k.
\]
Terms outside degrees 0–3 are omitted. The computation uses sparse shift-invert eigensolving near zero; the exact Betti numbers independently specify the expected harmonic nullities.

## First positive eigenvalues

| Degree | A | B | Comparison |
|---|---:|---:|---|
| \(\Delta_0\) | 8.9048097703 | 8.9048097703 | identical |
| \(\Delta_1\) | 0.1086021039 | 0.1611414899 | A < B |
| \(\Delta_2\) | 0.0519558416 | 0.0805804082 | A < B |

Values are numerical approximations, rounded for display. The complete computed eigenvalue windows and solver metadata are stored in `audits/Q6_FREUDENTHAL_AB_SPECTRAL.json`.

## Harmonic dimensions

The computed near-zero multiplicities agree with the exact cohomology:
- A: \((b_0,b_1,b_2,b_3)=(1,6,3,214)\).
- B: \((b_0,b_1,b_2,b_3)=(1,6,4,207)\).

In particular, the third-skeleton extension distinguishes A and B already by exact \(b_2\), and the induced-metric Laplacians also distinguish their low-energy spectra in degrees 0, 1 and 2.

## Interpretation and limits

1. **What is established:** for these two explicit rational subspace-sheaf constructions on the Freudenthal-triangulated Q6 3-skeleton, the exact cohomology differs; under the stated common metric, the degree-zero Laplacians have the same low spectrum, while the degree-one and degree-two Laplacians have different low spectra.
2. **What is not established:** the configurations are not claimed to be a representation of the Fano matroid over \(\mathbb Q\); they do not yet define a canonical BBGN/Fano sheaf; no advantage over GNNs or Sheaf Neural Networks has been shown.
3. **Metric dependence:** spectra depend on the chosen inner products. The induced ambient Euclidean metric is explicit and geometrically motivated, but other metrics must be treated as separate experiments. Cohomology is independent of this metric.
4. **Next mathematical test:** prove stability of the A/B spectral separation under controlled metric perturbations and compare against coordinate-orthonormalized stalk metrics. Only after that should these invariants be considered as candidate neural features.

