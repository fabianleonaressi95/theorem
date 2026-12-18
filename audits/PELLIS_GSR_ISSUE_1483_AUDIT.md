# Pellis GSR — independent geometry and spectral audit (Issue #1483)

**Status:** working audit, not a complete source transcription.

**Primary source:** Stergios Pellis, *Fine-Structure Constant via the Golden Spheres Resonance*, dated 11 September 2025, SSRN DOI [10.2139/ssrn.5473588](https://doi.org/10.2139/ssrn.5473588). The SSRN record identifies a 52-page preprint posted 2 October 2025. An author-uploaded full-text page is available on [ResearchGate](https://www.researchgate.net/publication/396140582_Fine-Structure_Constant_via_the_Golden_Spheres_Resonance).

**Access limitation:** the browser-readable full text was inspected, but the PDF binary could not be downloaded in this audit session. The text extraction omits the mathematical contents of several displayed equations and does not provide dependable PDF page numbers. This document therefore records section/equation locators where visible, does not invent page locators, and marks exact source transcription as pending direct PDF verification.

## 1. Executive findings

1. **The source contains incompatible radius/frequency conventions.** The ten-level table in §5 lists radii increasing as 1, 1.6180, 2.6180, 4.2361, ... while frequencies decrease as 1, 0.6180, 0.3819, 0.2361, ... . This is the convention R_n/R_0=φ^n and f_n/f_0=φ^-n (table indexed from 1). In contrast, §6, eqs. (71)–(74), explicitly substitutes R_n=R_0 φ^-n and says the spectrum grows exponentially. §12, eqs. (132) onward, again describes smaller spheres with R_n=R_0 φ^-n and k_nm=(mπ/R_0)φ^n. The table cannot be combined with the shrinking nested-sphere model without reversing one convention.
2. **The table is not a nested sequence of concentric spheres.** Its radii increase with the index. The source's descriptions “nested” and “smaller” instead require decreasing radii. A relabeling alone does not reconcile the paired (R_n,f_n) data with the stated inverse-radius wave law.
3. **Ten shells require eleven boundary radii.** Ten listed spheres provide only nine adjacent annuli. This audit uses R_0,...,R_10 for ten shells and keeps the central ball separate.
4. **There are three different spectral problems.** The Laplacian on a spherical surface, in a ball, and in a finite-thickness spherical shell have different domains, characteristic equations, and degeneracies.
5. **The energy-scaling claim needs a convergence check.** In §12 the text gives A_n=4πR_n² and k_nm=(mπ/R_0)φ^n. Thus A_n k_nm² is independent of n. If the mode energy in eq. (132) is proportional to this product, a sum over infinitely many levels does not converge without an additional level weight or cutoff. The exact displayed eq. (132) must be checked in the PDF before treating this as a definitive source contradiction.
6. **The Fourier-series language is under-specified.** The accessible text names a “Pellis Fourier Series” but does not fix a transform convention, measure, basis normalization, or boundary-value problem sufficient to verify a unique transform. This audit supplies one explicitly labeled standard ball-mode benchmark, not a formula attributed to Pellis.

## 2. Source discrepancy ledger

| Source location | Text/data visible in author-uploaded full text | Mathematical consequence | Status |
|---|---|---|---|
| §5, eqs. (59)–(66), ten-level table | Rows 1–10 start R=1, 1.6180, 2.6180, 4.2361, 6.8541, 11.0902; frequencies 1, 0.6180, 0.3819, 0.2361, 0.1459, 0.0902 | R/R0=φ^(n-1), f/f0=φ^-(n-1); radii grow while frequencies fall | SOURCE_CONFLICT |
| §6, eqs. (71)–(74) | Explicit R_n=R_0 φ^-n; text says spectrum grows exponentially | For fixed dimensionless cavity root ζ, k_n=ζ/R_n ∝ φ^n and f_n ∝ φ^n | SOURCE_CONFLICT with table |
| §8, eq. (93) and prose | Each next sphere described as smaller; radius, area, volume said to decay | Consistent with R_n=R_0φ^-n | SOURCE_CONFLICT with table |
| §9, eqs. (99)–(105) | Surface harmonics and 3-D spherical-cavity Bessel modes; Dirichlet/Neumann mentioned | Distinct operators and boundary conditions required | PARTLY_SPECIFIED |
| §9, table after eq. (101) | Radius, frequency, volume, area columns reproduce expanding-radius table | Listed V and S are those of radii φ^(n-1) | SOURCE_CONFLICT with shrinking-sphere prose |
| §12, eqs. (132) onward | Smaller spheres, R_n=R_0φ^-n, A_n=4πR_n², k_nm=(mπ/R_0)φ^n | Shrinking radii and increasing wavenumbers are mutually consistent; energy convergence depends on full energy formula | CONDITIONAL / SOURCE CHECK REQUIRED |
| §3.11, eqs. (25)–(27); §10–11 | “Pellis Fourier Series” and operator expectation construction | No fully specified Fourier convention or independently fixed state/weight rule visible | OPEN |

The source table is indexed from n=1; the shrinking hierarchy here is indexed from n=0. Mapping table row n_source=1 to hierarchy index n=0 does not remove the reciprocal trend.

## 3. Geometry: ten shells, eleven radii

Fix the shrinking convention only as a **benchmark choice**, not as a silent correction of the source:
\[
\varphi=(1+\sqrt5)/2,\qquad R_n=R_0\varphi^{-n},\quad n=0,\ldots,10.
\]
The ten shells are
\[
D_n=\{x\in\mathbb R^3:R_{n+1}\le |x|\le R_n\},\quad n=0,\ldots,9.
\]
Their thickness and volume are
\[
\Delta R_n=R_n-R_{n+1}=R_0\varphi^{-(n+2)},
\]
\[
V(D_n)=\frac{4\pi}{3}(R_n^3-R_{n+1}^3).
\]
The volumes telescope:
\[
\sum_{n=0}^{9}V(D_n)=\frac{4\pi}{3}(R_0^3-R_{10}^3).
\]
The union excludes the central ball B_(R_10); including that ball gives 4πR_0³/3.

The sum of boundary areas of individual shells counts each internal interface twice:
\[
\sum_{n=0}^{9}(4\pi R_n^2+4\pi R_{n+1}^2)
=4\pi(R_0^2+2\sum_{n=1}^{9}R_n^2+R_{10}^2).
\]
The unique interfaces are the eleven spheres R_0,...,R_10, each counted once. For ten spheres rather than ten shells, there are nine adjacent shells plus the innermost ball.

## 4. Three separate spectral problems

These are standard conditional benchmark problems, not claims about Pellis's intended boundary-value problem until eqs. (71), (100), and (103) are inspected in the PDF.

### 4.1 Laplacian on S²_R

For the positive Laplacian -Δ_(S²_R):
\[
\lambda_\ell(R)=\ell(\ell+1)/R^2,\qquad \mathrm{mult}=2\ell+1.
\]
For R_n=R_0φ^-n:
\[
\lambda_{\ell,n}=\ell(\ell+1)\varphi^{2n}/R_0^2.
\]
The angular degeneracy remains 2ℓ+1. For a wave equation, ω_(ℓ,n)=c√(ℓ(ℓ+1))/R_n.

### 4.2 Laplacian in the 3-D ball B_R

Separation gives radial functions j_ℓ(kr). Dirichlet:
\[
j_\ell(kR)=0,\qquad k_{\ell q}=\zeta_{\ell q}/R,
\]
where ζ_(ℓq) is the q-th positive zero of j_ℓ. Angular degeneracy is 2ℓ+1.

For ℓ=0, j_0(x)=sin(x)/x and ζ_(0q)=qπ; the first wavenumber is π/R. Neumann instead requires j'_ℓ(kR)=0. For ℓ=0, the first nonzero root solves tan(x)=x and is approximately 4.4934094579; the constant zero mode is separate.

For shrinking radii, fixed dimensionless roots scale as k_(ℓq,n)=ζ_(ℓq)φ^n/R_0.

### 4.3 Laplacian in a finite-thickness shell

For a<r<b, radial solutions combine j_ℓ(kr) and y_ℓ(kr). Dirichlet conditions at both boundaries give
\[
j_\ell(ka)y_\ell(kb)-y_\ell(ka)j_\ell(kb)=0.
\]
For ℓ=0, u(r)=r f(r) reduces the radial problem to a 1-D Dirichlet interval of length b-a:
\[
k_{q,0}=q\pi/(b-a).
\]
For the golden shell [R_(n+1),R_n]:
\[
k_{q,n}^{shell}=q\pi/(R_n-R_{n+1})=q\pi\varphi^{n+2}/R_0.
\]
This differs from the ball's qπ/R_n by φ². Shell thickness, not outer radius alone, sets this radial spectrum.

## 5. Fourier normalization benchmark (independent construction)

The source's Fourier terminology does not fully specify a transform convention, measure, or normalized basis. Take the first ℓ=0 Dirichlet mode in a 3-D ball:
\[
\psi(r)=C\sin(\pi r/R)/r,\quad 0<r<R,\qquad C=(2\pi R)^{-1/2}.
\]
Indeed, 4πC²∫_0^R sin²(πr/R)dr=1.

For the explicitly **unnormalized** radial transform
\[
F(p)=4\pi\int_0^R\psi(r)j_0(pr)r^2dr,\qquad j_0(z)=\sin(z)/z,
\]
\[
F(p)=\frac{2\pi C}{p}\left[
\frac{\sin((\pi/R-p)R)}{\pi/R-p}
-\frac{\sin((\pi/R+p)R)}{\pi/R+p}
\right].
\]
The removable limits are
\[
F(0)=4CR^2,\qquad F(\pi/R)=2CR^2.
\]
With this unnormalized convention, Parseval reads
\[
\int|\psi(x)|^2d^3x=(2\pi)^{-3}\int|F(|p|)|^2d^3p.
\]
A unitary convention changes the prefactor. This is an independent benchmark, not a Pellis formula.

## 6. Reproducibility

The accompanying script audits ten levels and writes a JSON report. It records eleven radii for ten shells, thicknesses, areas, volumes, surface ℓ=1 eigenvalues and degeneracy, ball Dirichlet ℓ=0 wavenumbers, shell Dirichlet ℓ=0 wavenumbers, the source-table convention, boundary-area double counting, and Fourier endpoint limits.

Run from repository root:
    python -m audits.pellis_gsr_spectral_audit > audits/data/pellis_gsr_spectral_audit.json
    python -m unittest tests.test_pellis_gsr_spectral_audit -v

These tests validate the declared benchmark constructions. They do not prove that the source intended these boundary conditions or that GSR is a physical resonator.

## 7. Open items

1. Obtain the source PDF and inspect displayed equations/tables (especially eqs. (1), (10)–(14), (25)–(27), (59)–(74), (78)–(92), (99)–(115), (121)–(138)). Add PDF page locators only after direct inspection.
2. Ask Pellis which radius/frequency convention is intended and whether the table has an inverted radius column, inverted index, or different interpretation.
3. Determine whether the objects are surfaces, balls, finite shells, or independent cavities. State the field equation and boundary conditions.
4. Verify the complete energy expression in eq. (132). Under the visible definitions A_n∝φ^-2n and k_nm²∝φ^2n, their product is level-independent. An infinite sum over levels therefore needs a further decaying factor, finite cutoff, or different energy law.
5. Recover the exact Fourier definitions and normalizations.
6. Specify the Golden Resonance Operator's Hilbert space, domain, normalized basis, eigenvalues, and interaction terms. The source's §11 normalization freedom is not an independent state-selection rule.
7. Derive coefficients 360, -2, 1 and factor 3 in (3φ)^-5 from independently specified geometry or dynamics. Numerical agreement with α^-1 is insufficient.

## 8. Evidence classification

| Claim | Classification |
|---|---|
| Table radius and frequency columns follow opposite powers of φ | EXACT_ARITHMETIC from source table |
| §5 table conflicts with §6/§12 shrinking-radius convention | SOURCE_CONFLICT |
| Ten shells require eleven boundary radii | EXACT_CONSTRUCTION |
| Shell volumes telescope | PROVED |
| Surface, ball, shell spectra above | CONDITIONAL_STANDARD_BVP |
| Ball ℓ=0 normalization and Fourier endpoint limits | EXACT_CONSTRUCTION |
| Exact source Fourier convention | OPEN |
| Energy convergence in §12 | OPEN pending exact eq. (132) transcription |
| Physical derivation of α | OPEN |

## References

1. S. Pellis, *Fine-Structure Constant via the Golden Spheres Resonance* (11 September 2025), SSRN DOI [10.2139/ssrn.5473588](https://doi.org/10.2139/ssrn.5473588), 52-page preprint posted 2 October 2025. Source locations above are section/equation locators; PDF page numbers await direct inspection.
2. Author-uploaded full-text transcription: [ResearchGate record](https://www.researchgate.net/publication/396140582_Fine-Structure_Constant_via_the_Golden_Spheres_Resonance). OCR omits displayed equation bodies in multiple locations.
3. Existing audit: [04_pellis_functions_golden_spheres_resonance.md](../collaborations/pellis/04_pellis_functions_golden_spheres_resonance.md). This new audit does not replace or overwrite it.
