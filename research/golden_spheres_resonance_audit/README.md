# GSR / Pellis — shell geometry and spectrum audit (phase I)

**Issue:** #1483  
**Status:** PARTIAL AUDIT — independent calculations are reproducible; complete primary-source transcription remains OPEN.  
**Classification:** PROVED / EXACT_CONSTRUCTION / NUMERIC / CONDITIONAL / OPEN / HYPOTHESIS.

## 1. Scope and source control

Primary source: Stergios Pellis, *Fine-Structure Constant via the Golden Spheres Resonance*, written 11 September 2025, 52-page SSRN manuscript, DOI 10.2139/ssrn.5473588. Records: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5473588 and author-uploaded full-text rendering https://www.researchgate.net/publication/396140582_Fine-Structure_Constant_via_the_Golden_Spheres_Resonance.

The available ResearchGate rendering exposes substantial text and equation numbers, but mathematical glyphs are missing in several displayed equations and the retrieved rendering does not provide a dependable page-by-page transcription. Accordingly, equation numbers below are source locators, not a claim that every symbol has been checked against the PDF page image. Page numbers are not invented. The full PDF must still be checked visually before this is labelled a complete full-text audit.

This audit supplements the existing notes:
- collaborations/pellis/04_pellis_functions_golden_spheres_resonance.md
- collaborations/pellis/14_FULL_TEXT_AUDIT_AND_THEOREM_CROSSWALK.md

## 2. Source claims and traceability

| Manuscript location | Recoverable statement | Audit status |
|---|---|---|
| §4, fundamental idea | φ-scaled nested spheres; negative indices are said to denote smaller spheres | SOURCE-TRANSCRIBED; conflicts with later indexing |
| §6, equations (71)–(77) | Standing-wave condition, radius scaling and eigenfrequencies; text says spectrum grows exponentially with n | CONDITIONAL; displayed glyphs incomplete in extraction |
| §7, equations (78)–(96) | Pellis series, surface/volume terms, shell between n and n+1; a,b,c are free in example-fit discussion | SOURCE-TRANSCRIBED; not a first-principles coefficient derivation |
| §8–9, equations (99)–(107) | Spherical harmonics, spherical Bessel radial modes and boundary roots; later standing-wave formula | SOURCE-TRANSCRIBED; exact boundary condition needs page-image check |
| §10–11, equations (112)–(131) | Golden Resonance Operator, φ-scaled eigenvalues, normalized collective state and weights chosen to encode Pellis coefficients | SOURCE-TRANSCRIBED; representability is not independent prediction |
| §12, equation (132) | Extracted text explicitly gives k_(n,m)=(mπ/R_0)φ^n | Strong clue for shrinking-radius ball, ℓ=0 Dirichlet scaling; equation image still required |

### 2.1 Radius/frequency indexing discrepancy

The early discussion says smaller spheres use negative indices, suggesting a convention in which increasing positive index means increasing radius. Its displayed table lists radii approximately 1, 1.6180, 2.6180, 4.2361, 6.8541, 11.0902, 17.9443, 28.0345, 43.9789, 68.0134, while frequencies decrease approximately as 1, 0.6180, 0.3819, 0.2361, 0.1459, 0.0902, 0.0557, 0.0340, 0.0215, 0.0139.

Later, §6 and §12 use shrinking-radius notation R_n=R_0 φ^(-n), with wavenumber increasing as φ^n. These conventions can be reconciled by reversing the index, but the manuscript does not do so consistently in the extracted text.

For R_n=φ^n, the exact sequence through n=9 is 1, 1.6180339887, 2.6180339887, 4.2360679775, 6.8541019662, 11.0901699437, 17.9442719100, 29.0344418537, 46.9787137637, 76.0131556175. The last three displayed manuscript values (28.0345, 43.9789, 68.0134) do not match these powers.

Do not silently rewrite the author's indexing. For independent calculations here we choose R_n=R_0 φ^(-n), explicitly as our convention, and retain the alternate source table as a discrepancy.

### 2.2 Frequency exponent

For fixed dimensionless mode and propagation speed, dimensional scaling gives k proportional to R^(-1). Therefore:
- R_n=R_0 φ^(-n) implies k_n proportional to φ^n;
- R_n=R_0 φ^n implies k_n proportional to φ^(-n).

A statement f_n proportional to φ^(-2n), if that is indeed the exponent in the source text, is not inverse-radius cavity-frequency scaling under either convention. It could describe an area-like quantity, not a cavity frequency. The exact glyph/exponent must be checked on the source PDF before issuing a formal correction.

## 3. Geometry: sphere, ball and shell

Fix φ=(1+√5)/2, R_0>0 and R_n=R_0 φ^(-n). Define:
- sphere surface S²_(R_n) = {x: |x|=R_n};
- ball B_(R_n) = {x: |x|<R_n};
- shell D_n = {x: R_(n+1)<|x|<R_n}.

The shell thickness is exactly
d_n=R_n-R_(n+1)=R_n(1-φ^(-1))=R_n φ^(-2).

The shell volume and its two boundary areas are
|D_n|=(4π/3)(R_n³-R_(n+1)³),
|∂D_n|=4π(R_n²+R_(n+1)²).

Both interfaces are included in each shell boundary area. If one sums boundary areas of adjacent shells, their common interface is counted twice.

For N consecutive shells:
Σ_(n=0)^(N-1)|D_n|=(4π/3)(R_0³-R_N³).

Ten shells D_0,...,D_9 require eleven radii R_0,...,R_10. Ten radii determine only nine complete inter-surface shells.

**Classification: EXACT_CONSTRUCTION.**

## 4. Three distinct spectral problems

Their common φ-scaling does not make the spectra interchangeable.

### 4.1 Laplacian on a spherical surface

For spherical harmonics:
-Δ_(S²_R)Y_lm = l(l+1)Y_lm/R².
Thus k^(S)_(n,l)=√(l(l+1))/R_n. The first nonzero level is l=1, degeneracy 2l+1=3. There is no radial quantum number in this two-dimensional problem.

**Classification: PROVED.**

### 4.2 Dirichlet Laplacian in a solid ball

For a scalar Helmholtz mode in a ball:
u(r,θ,φ)=j_l(kr)Y_lm(θ,φ), with j_l(kR_n)=0.
Writing ζ_(lq) for the positive roots of j_l:
k^(B)_(n,l,q)=ζ_(lq)/R_n.

For l=0, j_0(z)=sin(z)/z, so the first root is π:
k^(B)_(n,0,1)=π/R_n.
The fundamental is nondegenerate.

**Classification: PROVED for the stated Dirichlet ball problem.**

### 4.3 Dirichlet Laplacian in a spherical shell

For a<r<R, the radial solution is A j_l(kr)+B y_l(kr). Dirichlet conditions at both radii have a nonzero solution exactly when
j_l(kR)y_l(ka)-y_l(kR)j_l(ka)=0.

For l=0, setting u(r)=r f_0(r) reduces the radial equation to a one-dimensional Dirichlet interval of length d=R-a, giving
k_q=qπ/(R-a).

For golden shells a=R/φ:
k^(D)_1=πφ²/R.

**Classification: PROVED for the stated shell and Dirichlet conditions.** These conditions are an independent model choice; available text does not establish them as Pellis's intended boundary conditions.

## 5. Ten-level comparison and scaling

For R_0=1, n=0,...,9 and c=1, the script compares:
- surface first positive mode l=1: k=√2/R_n, degeneracy 3;
- ball first mode l=0,q=1: k=π/R_n, degeneracy 1;
- shell first mode l=0,q=1: k=π/(R_n-R_(n+1)), degeneracy 1.

Angular frequencies are ω=ck; cyclic frequencies are f=ck/(2π). The generated CSV and JSON label these conventions and the unit choice c=1.

The exact prefactors at level zero are √2, π and πφ². Therefore
k^(D)_(0,1)/k^(B)_(0,0,1)=φ².
This factor comes solely from shell thickness R-a=R/φ²; it is not a new spectral law.

For each fixed dimensionless mode in any one of these self-similar problems,
k_(n+1)/k_n=φ.
That ratio follows from scaling all lengths by φ^(-1); it does not select one boundary-value problem.

## 6. Which model is closest to the source's explicit formula?

The text extracted from §12, equation (132), gives
k_(n,m)=(mπ/R_0)φ^n.
Under our shrinking-radius convention R_n=R_0 φ^(-n), this becomes
k_(n,m)=mπ/R_n.

That is exactly the l=0 radial Dirichlet spectrum of a **solid ball**, not the fundamental of a shell with two Dirichlet walls.

This is the strongest current source-to-model clue, but remains CONDITIONAL because:
1. the equation's page image and preceding boundary-condition equation (71) have not been checked glyph by glyph;
2. the manuscript also discusses shells between consecutive spheres in equations (94)–(96);
3. the general spherical-cavity discussion in §9 invokes Bessel roots and boundary conditions, but the complete boundary condition is not fixed in the available text extraction.

## 7. Independent Fourier calculation for the first radial shell mode

This is a new derivation for the explicitly defined shell Dirichlet problem; it is **not** attributed to Pellis.

Let d=R-a, p=π/d and Y_00=1/√(4π). The normalized first l=0 shell mode is
ψ(r,Ω)=√(2/d) sin(p(r-a))Y_00(Ω)/r, for a<r<R.

It is normalized because
∫|ψ|²d³x=(2/d)∫_a^R sin²(p(r-a))dr=1.

With Fourier convention ψ̂(k)=∫exp(-ik·x)ψ(x)d³x, rotational symmetry gives
ψ̂(k_vec)=F(k)Y_00(k_hat),
where
F(k)=√(8π/d) p[sin(kR)+sin(ka)]/[k(p²-k²)].

The apparent singularities are removable:
F(0)=√(8π/d)(R+a)/p,
F(p)=√(8π/d)d cos(pa)/(2p).

The implementation evaluates these limits separately to avoid floating-point cancellation.

**Classification: EXACT_CONSTRUCTION** for the stated mode and Fourier convention; not a source formula.

## 8. Pellis Function: exact arithmetic versus physical derivation

The fixed expression recorded in the existing audit is
P_core(φ)=360φ^(-2)-2φ^(-3)+(3φ)^(-5)
=(264373-88447√5)/486.

This is an exact algebraic identity. Its numerical closeness to α^(-1) is a NUMERIC comparison, not a derivation.

The source's §7 discussion says a,b,c are free in its example-fit construction and require physical/experimental justification or a selection rule. It gives an example fit (a,b,c)=(202,-145,0). Thus coefficients 360, -2 and 1 must not be described as consequences of the spectral calculations in this audit. Their independent geometric or dynamical derivation remains OPEN.

The source's level-contribution table also needs fresh numerical reconstruction from the PDF: the displayed successive ratios are not consistently the exact factor φ^(-2) implied by a pure surface-area hierarchy. Do not treat the table as a verified geometric series.

## 9. Golden Resonance Operator: conditional convexity obstruction

If the operator in §10–11 is diagonal with eigenvalues λ_n=φ^(-n), n≥0, and Ψ=Σc_n e_n is normalized, then
⟨Ψ,AΨ⟩=Σ|c_n|²φ^(-n), with |c_n|²≥0 and Σ|c_n|²=1.
Hence 0<⟨A⟩≤1.

Such an expectation cannot equal approximately 137 without a further scale factor, a different spectrum or another contribution. The source discusses absorbing a normalization into the operator or selecting coefficients; unless that scale is fixed independently, it is not a prediction.

This is CONDITIONAL: the complete operator and all prefactors in equations (112)–(130) must be checked against the PDF before asserting that this is the complete spectrum. Representing a chosen series by selected weights is not a dynamical state-selection theorem.

## 10. Reproducibility

From the repository root, run:
- python -m research.golden_spheres_resonance_audit.gsr_shell_spectrum --output-dir research/golden_spheres_resonance_audit/generated
- python -m unittest tests.test_gsr_shell_spectrum -v
- python -m audits.pellis_gsr_exact_audit
- python -m unittest tests.test_pellis_gsr_exact_audit -v

Files:
- research/golden_spheres_resonance_audit/gsr_shell_spectrum.py — calculations and JSON/CSV writer;
- tests/test_gsr_shell_spectrum.py — unit tests;
- research/golden_spheres_resonance_audit/generated/gsr_shell_spectrum.json — generated data;
- research/golden_spheres_resonance_audit/generated/gsr_shell_spectrum.csv — generated table.

Tests cover shell count/radius indexing, volume telescoping, φ-scaling, the φ² ball/shell prefactor, degeneracies, invalid inputs, and the zero/resonant Fourier limits. Passing tests validate this implementation only, not the physical GSR model.

## 11. Questions for Stergios Pellis

1. Which radius convention is authoritative: increasing R_n=R_0φ^n or shrinking R_n=R_0φ^(-n)? Can the manuscript use one convention throughout with explicit index reversal?
2. In equations (71)–(77) and (99)–(107), is each resonator a solid ball, a spherical surface or a shell? What exact boundary condition is imposed?
3. Is k_(n,m)=mπ/R_n in equation (132) intended as the l=0 Dirichlet ball spectrum or as an approximation for another cavity?
4. Which exact observable is meant by the reported f_n proportional to φ^(-2n) text, if that exponent is confirmed in the PDF?
5. What independent geometric/dynamical argument fixes the Pellis coefficients before comparison with α^(-1)?
6. What fixes the normalized collective state and any operator scale without using α^(-1) as an input?

## 12. Current disposition

**Established in this phase**
- exact geometry of the chosen golden shell hierarchy;
- exact surface, ball and shell spectral formulas under their stated boundary conditions;
- exact φ-scaling and ball/shell φ² prefactor difference;
- independent normalized shell Fourier transform, including removable limits;
- reproducible ten-level numerical output and unit tests.

**Not established**
- that the chosen shell Dirichlet problem is Pellis's intended physical system;
- a complete page/equation transcription of the 52-page primary manuscript;
- the physical origin of the Pellis coefficients;
- a predictive, independently selected Golden Resonance state/operator;
- a derivation of the fine-structure constant from GSR.

No merge is authorized by this audit.


## 13. More precise source locators from the author-uploaded rendering

The public ResearchGate rendering exposes text line locators that can be used until the PDF page images are available:
- §4, equations (42)–(44), radius definition, negative indices for smaller spheres, and inverse-radius frequency statement: ResearchGate rendering lines 975–988.
- §6, equations (71)–(77), standing-wave boundary-condition heading and the explicit shrinking-radius convention R_n=R_0 φ^(-n): lines 1362–1382.
- §7, coefficient fitting and explicit statement that a,b weights need physical/experimental justification or selection rules: lines 1451–1504.
- §8–9, shell definition and shell volume references (94)–(96), spherical Bessel roots and boundary conditions (99)–(101): lines 1567–1624.
- §9, fundamental standing-wave mode and harmonic labels (107)–(111): lines 1743–1779.
- §11, normalized state, arbitrary series representability, normalization rescaling and eigenvalues φ^(-n): lines 1865–1928.
- §11, source's own requested first-principles coefficient derivation and independent predictions: lines 1970–1999.
- §12, shrinking radii, surface area A_n, and k_(n,m)=(mπ/R_0)φ^n: lines 2001–2018.
- §12, source statement about energy convergence and the choice c_(n,m) proportional to k²A_n: lines 2020–2042.

These are line locators in the public HTML text extraction, not PDF page numbers. They improve traceability but do not replace checking the original PDF images where equation glyphs are omitted.

## 14. Additional conditional energy-scaling diagnostic

The §12 text identifies A_n=4πR_n² and k_(n,m)=(mπ/R_0)φ^n, while also stating that R_n=R_0φ^(-n). Hence k_(n,m)=mπ/R_n. Therefore, for every fixed m,
[
A_n k_{n,m}^2
=4πR_n^2\frac{m^2π^2}{R_n^2}
=4π^3m^2,
]
which is independent of n.

The numerical report includes this quantity for m=1 at all ten levels and the test checks the invariant value 4π³.

This gives a specific conditional consistency check on the source's convergence claim: **if** the energy formula (132) is proportional to A_n k² with an amplitude independent of n, then the geometric decrease of A_n is exactly cancelled by the increase of k². The per-level contribution does not decay, so summing the same mode over infinitely many levels would not converge. Convergence would require an additional n-dependent amplitude/weight, a different dependence on k, or a restriction on the levels/modes.

The OCR rendering omits the actual displayed formula (132), so this is not yet a definitive contradiction of the author's energy expression. It is an exact consequence of the two definitions visible in the text and a precise question for the author. **Classification: CONDITIONAL.**

Question to Pellis: what is the n-dependence of the mode amplitude/normalization in (132), and where is the summable decay factor introduced in the energy per level?


The same cancellation also affects the §12 prescription at lines 2031–2039, where the rendering says the modal coefficients are chosen proportional to k_(n,m)^2 A_n. For each fixed m this prescription is constant in n under the stated radius and wavenumber laws. If these coefficients are amplitudes in an orthonormal infinite-level Hilbert basis, the resulting sequence is not in ℓ² unless the proportionality constant is zero. If they are nonnegative modal weights, their sum over infinitely many levels also diverges. A finite cutoff N can be normalized, but the normalization then depends on N and has no nonzero fixed-level limit as N tends to infinity. This is a second CONDITIONAL consistency issue; it disappears only if an additional level-dependent factor or a different coefficient meaning is specified.
