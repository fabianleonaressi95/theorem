# Pellis GSR — independent geometry and spectral audit (Issue #1483)

**Status:** working audit with direct inspection of the author-supplied 52-page PDF; not a complete physical derivation.

**Primary source:** Stergios Pellis, *Fine-Structure Constant via the Golden Spheres Resonance*, dated 11 September 2025, SSRN DOI [10.2139/ssrn.5473588](https://doi.org/10.2139/ssrn.5473588). The SSRN record identifies a 52-page preprint posted 2 October 2025. An author-uploaded full-text page is available on [ResearchGate](https://www.researchgate.net/publication/396140582_Fine-Structure_Constant_via_the_Golden_Spheres_Resonance).

**Source-access history:** the first audit tranche used the browser-readable transcription because the PDF binary was not then available. The author-supplied PDF has since been uploaded and inspected directly; the exact equations, page locators, and additional contradictions are recorded in §9 below. §9 supersedes earlier provisional OPEN labels where direct verification is now complete.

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

1. Extend direct-PDF transcription to the remaining displayed equations (especially eqs. (1), (10)–(14), (78)–(115), and the later operator/energy sections); page locators already verified are listed in §9.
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
| Exact source Fourier convention | See §9.5: SOURCE_FORMULA_TRANSCRIBED; interpretation OPEN |
| Energy convergence in §12 | See §9.3: EXACT_CONTRADICTION_WITHIN_PRINTED_EQUATIONS |
| Physical derivation of α | OPEN |

## References

1. S. Pellis, *Fine-Structure Constant via the Golden Spheres Resonance* (11 September 2025), SSRN DOI [10.2139/ssrn.5473588](https://doi.org/10.2139/ssrn.5473588), 52-page preprint posted 2 October 2025. Source locations above are section/equation locators; PDF page numbers await direct inspection.
2. Author-uploaded full-text transcription: [ResearchGate record](https://www.researchgate.net/publication/396140582_Fine-Structure_Constant_via_the_Golden_Spheres_Resonance). OCR omits displayed equation bodies in multiple locations.
3. Existing audit: [04_pellis_functions_golden_spheres_resonance.md](../collaborations/pellis/04_pellis_functions_golden_spheres_resonance.md). This new audit does not replace or overwrite it.


## 9. Direct-PDF verification addendum (uploaded 52-page PDF)

The author-supplied PDF `5473588.pdf` is now available and has been inspected directly, including rendered page images. PDF page numbers below are 1-based.

### 9.1 Radius convention: exact conflict confirmed

- §4, eq. (42), PDF p. 15: `R_n=R_0 φ^{-n}`, n=0,1,2,...; eq. (43) gives `R_(n+1)/R_n=φ^{-1}` and `R_n→0`. The prose explicitly calls this a hierarchy of diminishing radii.
- §5, PDF p. 19: the printed table lists (R_n,f_n)=(1,1),(1.6180,0.6180),(2.6180,0.3819),...,(68.0134,0.0139). This is an expanding radius sequence with decreasing frequencies. The table therefore cannot represent the diminishing-radius hierarchy of eq. (42).
- §6, eqs. (71)–(74), PDF p. 21: the mode condition is `k_(n,m) R_n=mπ`; hence `k_(n,m)=mπ/R_n`, `ω_(n,m)=c mπ/R_n`; substituting `R_n=R_0 φ^{-n}` gives `ω_(n,m)=mπc φ^n/R_0`. This is internally consistent with shrinking radii and increasing frequencies, but opposite to the §5 table's paired trend.
- §12, PDF p. 31, repeats smaller spheres and the same shrinking convention.

### 9.2 The ten-row table does not sum to its claimed target

The ten displayed P_n values on PDF p. 19 are:
`137.036, 51.431, 19.284, 7.231, 2.709, 1.014, 0.380, 0.142, 0.053, 0.020`.
Their arithmetic sum is **219.300**, not 137.036. In addition, the final three printed radii are not the corresponding powers of φ; see §9.2a. The first row alone is already 137.036, and every subsequent displayed contribution is positive. Thus the printed statement that summing these ten P_n values approaches 137.036 is contradicted by the table as printed. This is an exact arithmetic check on the rounded printed entries; it does not depend on interpreting the missing equation glyphs.

### 9.2a The last three printed radii are not golden powers

The radius column also ceases to follow the claimed geometric progression in its final three rows. Comparing the printed values on PDF p. 19 with R_n/R_0=φ^(n−1) gives:

| Table row n | Printed radius | Golden power φ^(n−1) | Difference (printed − power) |
|---:|---:|---:|---:|
| 8 | 28.0345 | 29.0344 | −0.9999 |
| 9 | 43.9789 | 46.9787 | −2.9998 |
| 10 | 68.0134 | 76.0132 | −7.9998 |

Rows 1–7 agree with the corresponding golden powers to the displayed four-decimal precision; rows 8–10 do not. This is a second, independent arithmetic defect in the same table, beyond the global direction conflict with the shrinking-radius equations. The script records all ten printed-vs-expected differences and flags rows 8–10 at a 5×10⁻⁴ tolerance.

### 9.3 Eq. (132): energy does not decay across levels

Direct inspection of PDF p. 31 confirms:
[
E_{n,m}=\frac12\rho v^2 A_n k_{n,m}^{2},\quad
A_n=4\pi R_n^2,\quad
k_{n,m}=\frac{m\pi}{R_0}\varphi^n,
\quad R_n=R_0\varphi^{-n}.
]
Substitution gives
[
A_n k_{n,m}^2
=4\pi R_0^2\varphi^{-2n}
\frac{m^2\pi^2}{R_0^2}\varphi^{2n}
=4m^2\pi^3,
]
and therefore
[
E_{n,m}=2\rho v^2m^2\pi^3,
]
independent of n. For each fixed m, `sum_(n=0)^∞ E_(n,m)` diverges. Moreover, `sum_(m=1)^∞ m²` diverges. This directly contradicts the sentence following eq. (134) claiming convergence due to geometric decay of A_n and φ-scaling of k_nm. Classification: **EXACT_CONTRADICTION_WITHIN_THE_PRINTED_EQUATIONS**. A finite cutoff, an additional n-dependent occupation/amplitude factor, or a different energy law is required; none is included in eqs. (132)–(134).

Eq. (138), PDF p. 32, itself simplifies to a level-independent expression for each fixed m:
[
E_{n,m}\propto k_{n,m}^2 A_n
=4\pi\left(\frac{m\pi}{R_0}\right)^2R_0^2,
]
and the accompanying prose explicitly says the φ-scaling cancels. This confirms, rather than repairs, the non-decay.

### 9.4 The operator expectation cannot equal 137 under the stated normalization

The operator and expectation are explicit in §10–11, PDF pp. 27–29:
[
\widehat R_\varphi=\sum_{n=1}^{\infty}\varphi^{-n}|n\rangle\langle n|,
\quad
|\Psi\rangle=\sum_{n=1}^{\infty}c_n|n\rangle,
\quad \sum_n|c_n|^2=1,
]
[
R[\Psi]=\langle\Psi|\widehat R_\varphi|\Psi\rangle
=\sum_{n=1}^{\infty}\varphi^{-n}|c_n|^2.
]
Since `0 < φ^{-n} ≤ φ^{-1}`, every normalized state satisfies
[
0<R[\Psi]\le\varphi^{-1}\approx0.618034.
]
Thus eq. (130)'s identification `α^{-1}≈⟨Ψ|Rhat_φ|Ψ⟩` is impossible for the operator defined in eq. (122), because `α^{-1}≈137.036`. This is an operator-norm bound, not a numerical approximation issue.

There is a second obstruction in the proposed coefficient map. Eq. (126) requires block sums `sum_(n∈B_k)|c_n|²=a_k/N`. The specific Pellis expression in eq. (128) has coefficients `a_2=360`, `a_3=-2`, `a_5=3^{-5}`. With positive `N=Σa_k=358+3^{-5}`, the k=3 block sum would be negative, impossible because it is a sum of squared moduli. Numerically `P(φ)/N≈0.382778`, but this does not solve the negative-block problem or produce the claimed 137 expectation.

The text says N may instead be absorbed into the operator definition or the coefficients changed so N=1. That would define a different, rescaled operator or a different coefficient set; it does not establish eq. (130) for the operator in eq. (122). A physical derivation of the state and a positivity-compatible coefficient encoding remain OPEN. The source itself acknowledges on PDF p. 30 that the coefficients need first-principles derivation and the state needs a dynamical selection mechanism.

### 9.5 Fourier and spectral definitions: exact source formulas now transcribed

On PDF p. 12:
- Eq. (25): `P_F(x)=Σ_(n=1)^N a_n cos((nπ/φ^n) x)`.
- Eq. (26): `P_∞(x)=Σ_(n=1)^∞ 1/(φ^(n s) x^n)`, for `s∈R`.
- Eq. (27): `P_∞(φ)=Σ_(n=1)^∞1/φ^(n(s+1))=ζ_φ(s+1)`.

These are definitions/ansätze in the manuscript, not a fully specified Fourier transform theorem: no interval, measure, orthogonality statement, coefficient extraction rule, or boundary-value problem accompanies eq. (25). Eq. (27) is a geometric series in `φ^{-(s+1)}`; for real s it converges iff `s+1>0`, and its sum is `1/(φ^{s+1}-1)`. The notation `ζ_φ` is introduced by this equality but is not independently characterized as a standard zeta function in the inspected passage.

### 9.6 Evidence status updates

| Claim | Updated classification |
|---|---|
| §5 table vs shrinking-radius equations | SOURCE_CONFLICT — directly verified in PDF pp. 15, 19, 21, 31 |
| Sum of ten printed P_n entries | EXACT_ARITHMETIC: 219.300 |
| Eq. (132) energy scaling and claimed convergence | EXACT_CONTRADICTION_WITHIN_PRINTED_EQUATIONS |
| Eq. (130) expectation equals α⁻¹ for eq. (122) operator | EXACT_CONTRADICTION_BY_OPERATOR_NORM |
| Eq. (126) encodes negative Pell coefficient as squared modal weights | EXACT_CONTRADICTION_BY_POSITIVITY |
| Pellis Fourier ansatz eq. (25) | SOURCE_FORMULA_TRANSCRIBED; mathematical interpretation OPEN |
| Pellis zeta-like series eqs. (26)–(27) | EXACT_GEOMETRIC_SERIES_CONDITIONAL_ON s>-1 |
| Physical derivation of α | OPEN |



## 10. Minimal mathematically coherent reformulation (not a repair attributed to Pellis)

The source equations cannot all be retained unchanged. The following separates the mathematical objects and states what additional assumptions would be needed. It is a candidate framework for testing, not a derivation of the fine-structure constant.

### 10.1 Keep the shrinking geometry, but distinguish surface, ball, and shell modes

Choose nested radii
\[
R_n=R_0\varphi^{-n},\qquad n=0,\ldots,N.
\]
For a shell \(D_n=\{R_{n+1}<r<R_n\}\), specify a field \(u_n\), a differential operator, and boundary conditions on both interfaces. A radial Dirichlet shell mode has
\[
k_{q,n}=\frac{q\pi}{R_n-R_{n+1}}
=\frac{q\pi}{R_0}\varphi^{n+2}.
\]
This is not the same spectrum as a ball mode \(q\pi/R_n\), nor as a surface harmonic \(\ell(\ell+1)/R_n^2\). A physical model must choose one domain or explicitly couple the three.

### 10.2 Replace the divergent unweighted modal sum by a finite-energy condition

The printed formula (132), with no modal amplitude or occupation factor, gives
\[
E_{n,m}=2\rho v^2m^2\pi^3,
\]
independent of n. Thus the sum over infinitely many shells diverges for every occupied fixed m. Summing over all m also diverges.

A standard mathematical way to express a finite-energy field is to introduce actual modal amplitudes \(a_{n,m}\), not to insert a fitted decay after seeing the divergence:
\[
E_{\rm field}=C\sum_{n,m}m^2|a_{n,m}|^2,\qquad C>0.
\]
The admissible field space is the quadratic-form domain
\[
\mathcal Q=\left\{a:\sum_{n,m}m^2|a_{n,m}|^2<\infty\right\}.
\]
This is a well-defined finite-energy condition. It does **not** determine the amplitudes, prove a golden decay law, or reproduce Pellis's claimed convergence. The amplitudes must follow from a specified source, dynamics, or variational problem. A finite number of shells is another possible model, but it is a cutoff, not convergence of the infinite series.

### 10.3 The stated operator cannot have the stated expectation; its inverse is a distinct candidate

For the source operator
\[
\widehat R_\varphi=\sum_{n\ge1}\varphi^{-n}|n\rangle\langle n|,
\]
the spectrum lies in \((0,\varphi^{-1}]\). Hence every normalized-state expectation lies in \((0,\varphi^{-1}]\), proving the incompatibility with 137.036.

One can define a different, unbounded positive operator
\[
\widehat K_\varphi=\widehat R_\varphi^{-1}
=\sum_{n\ge1}\varphi^n|n\rangle\langle n|.
\]
Its quadratic-form expectation is
\[
\langle\Psi,\widehat K_\varphi\Psi\rangle
=\sum_{n\ge1}\varphi^n|c_n|^2,\qquad \sum_n|c_n|^2=1,
\]
provided the weighted sum is finite. Values larger than one, including 137.036, are mathematically possible for some states. But this does not predict 137.036: it transfers the problem to an independently justified state-selection law. Choosing coefficients to obtain 137.036 would be circular. The operator is unbounded, so its domain/finite-form condition must be stated explicitly.

### 10.4 Signed Pellis coefficients are not probabilities

If \(p_k=\sum_{n\in B_k}|c_n|^2\), then necessarily \(p_k\ge0\) and \(\sum_kp_k=1\). The source's coefficient \(-2\) cannot be such a block probability.

Two mathematically distinct alternatives are possible, neither equivalent to the printed probability interpretation:

1. Treat the signed coefficients as eigenvalues of a self-adjoint observable. The expectation is then a convex combination of those eigenvalues and depends on a separately specified normalized state.
2. Decompose each signed coefficient into differences of nonnegative weights. This requires extra positive and negative sectors and a new observable; it is not the source's equation (126).

Neither alternative supplies a state-selection principle or a derivation of α. The coefficients 360, −2, and the term \((3\varphi)^{-5}\) remain unexplained inputs until independently derived.

### 10.5 What would count as a genuine derivation

A predictive derivation would need, in this order:

1. A fixed geometric domain and boundary conditions, selected independently of α.
2. A self-adjoint field operator and its spectrum, including multiplicities.
3. A dynamical or variational principle selecting a normalized state, with no α-dependent fit.
4. A finite-energy condition and a proof that the relevant expectation exists.
5. A dimensionless observable whose normalization is fixed independently of α.
6. A derivation of every integer coefficient and the factor 3 in \((3\varphi)^{-5}\) from the preceding structure.
7. An uncertainty/error analysis and a blind prediction of α, not a post-hoc numerical match.

Until these conditions are met, the physical derivation of α remains **OPEN**. The inverse-operator construction is mathematically admissible but is not evidence that GSR predicts α.
