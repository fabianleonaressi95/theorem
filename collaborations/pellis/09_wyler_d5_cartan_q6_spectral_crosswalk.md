# Wyler–Cartan \(D_5^{IV}\)–Pellis GSR–Q6: geometric and spectral crosswalk

**Date:** 20 December 2026  
**Status:** research note / conditional mathematical crosswalk; no physical identification claimed.  
**Related audits:** \`14_FULL_TEXT_AUDIT_AND_THEOREM_CROSSWALK.md\`, \`08_gsr_source_equation_corrections.md\`, and the geometric-coefficient audit in PR #1644.

## 1. Purpose and epistemic rule

This note puts four objects into one auditable chain without identifying unlike geometries:

1. Wyler's bounded-domain volume expression for the fine-structure constant;
2. the Cartan domain of type IV in complex dimension five, \(D_5^{IV}\), also called the Lie ball;
3. Pellis's concentric golden-sphere hierarchy and its proposed radial operator;
4. the finite Q6 state space and its representation/spectral data.

The proposed bridge is **operator-theoretic and spectral**, not a direct equality of spaces. A valid connection must specify maps, measures, operators, domains, boundary conditions and a convergence or intertwining statement. Numerical proximity alone is not such a statement.

Epistemic labels used below:

- **EXACT / PROVED:** follows from the stated mathematical definitions.
- **NUMERIC:** numerical evaluation only.
- **CONDITIONAL:** valid under explicitly stated conventions or hypotheses.
- **OPEN:** requires a construction or proof not supplied by the cited sources.

## 2. What \(D_5^{IV}\) means

The notation \(D_5^{IV}\) means the **type-IV Cartan bounded symmetric domain with complex dimension five**. It does not mean the root system \(D_5\).

A standard normalization is
\[
D_m^{IV}=\left\{z\in\mathbb C^m:
\|z\|^2<1,\quad
1-2\|z\|^2+\left|\sum_{j=1}^m z_j^2\right|^2>0
\right\}.
\]
For \(m=5\), the domain has:

- complex dimension \(d=5\) (real dimension \(10\));
- rank \(r=2\);
- characteristic multiplicities \(a=m-2=3\), \(b=0\);
- genus \(\gamma=m=5\), consistently with
  \[
  \gamma=(r-1)a+b+2.
  \]

The rank is two, not five. The boundary has two geometrically distinct orbits: the smooth boundary stratum \(E_1\) and the Shilov boundary \(E_2\). This boundary stratification is potentially relevant to a two-sector or boundary/bulk discussion, but it is **not** by itself a two-sheet wormhole, an antipodal map, or a PSU throat.

The connected automorphism group is locally related to \(SO_0(5,2)\); its complexified Lie algebra is \(\mathfrak{so}(7,\mathbb C)\), of type \(B_3\). Do not confuse this with \(\mathfrak{so}(10)\), whose root system is \(D_5\).

**Status:** the dimension, rank, genus and boundary-orbit statements are standard Cartan-domain facts.

## 3. Hua polynomial: the concrete \(D_5^{IV}\) invariant

For an irreducible bounded symmetric domain with rank \(r\), parameters \(a,b\), the Hua polynomial is
\[
\chi(s)=\prod_{j=1}^{r}
\left(s+1+\frac{(j-1)a}{2}\right)_{1+b+(r-j)a},
\]
where \((x)_k=x(x+1)\cdots(x+k-1)\) is the Pochhammer symbol.

For \(D_5^{IV}\), \(r=2,a=3,b=0\). Therefore
\[
\boxed{\chi_{D_5^{IV}}(s)=(s+1)_4\left(s+\frac52\right)}
\]
or, expanded,
\[
\chi_{D_5^{IV}}(s)
=(s+1)(s+2)(s+3)(s+4)\left(s+\frac52\right).
\]
It has degree five, equal to the complex dimension. This is a genuine exact polynomial invariant of the domain.

**Important distinction:** \(\chi(s)\) is not automatically a Q6 characteristic polynomial, a Pellis shell polynomial, or a particle-mass polynomial. Such an identification would require a representation or an explicitly constructed operator whose spectral multiplicities reproduce it.

### A testable Q6 comparison

Q6 has a 64-dimensional permutation/state module with a four-dimensional invariant sector and a 60-dimensional quotient. The known quotient decomposition is
\[
60=6+6+6+6+36.
\]
The dimensions \(5\), \(2\), and the factors \(6,36,60\) are not interchangeable. In particular, the five factors of \(\chi\) do not match the five Q6 quotient summands in a way that establishes an equivalence.

A legitimate test is to ask whether a chosen Q6 operator has a characteristic/minimal polynomial, graded trace, or spectral zeta function related to \(\chi_{D_5^{IV}}\) through a stated representation. At present that map is **OPEN**.

## 4. Volume and Wyler expression

In the standard unit-radius normalization, the Euclidean volume of the type-IV Lie ball is
\[
\operatorname{Vol}(D_n^{IV})
=\frac{\pi^n}{2^{n-1}n!}.
\]
Thus
\[
\operatorname{Vol}(D_5^{IV})=\frac{\pi^5}{2^4\,5!}
=\frac{\pi^5}{1920}.
\]

Wyler's expression is commonly written
\[
\alpha_W=
\frac{9}{8\pi^4}
\left(\operatorname{Vol}(D_5^{IV})\right)^{1/4},
\]
hence
\[
\alpha_W^{-1}
=\frac{8\pi^4}{9}
\left(\frac{\pi^5}{1920}\right)^{-1/4}
\approx 137.0360824481643.
\]
This numerical value is **NUMERIC**, not a derivation of the measured coupling.

A radius rescaling \(z\mapsto rz\) changes the ten-real-dimensional volume by \(r^{10}\), so its fourth root scales as \(r^{5/2}\). Consequently the Wyler expression depends on the radius convention. Robertson's 1971 critique explicitly noted that agreement requires choosing radius one and that no physical reason for that choice was known. The normalization must therefore be justified independently in any physical use.

## 5. Comparison with the Pellis core expression

The audited Pellis expression is
\[
P_{\mathrm{P}}(\varphi)
=360\varphi^{-2}-2\varphi^{-3}+(3\varphi)^{-5},
\qquad \varphi=\frac{1+\sqrt5}{2},
\]
with
\[
P_{\mathrm{P}}(\varphi)
\approx137.0359991647656393.
\]
The difference from the unit-radius Wyler value is
\[
P_{\mathrm{P}}(\varphi)-\alpha_W^{-1}
\approx-8.32833986981\times10^{-5},
\]
about \(-0.60775\) ppm relative to the Wyler inverse value.

This is a numerical comparison only. It does not show that the two constructions are equivalent, nor that one corrects the other. The Pellis geometric audit already established that the concentric-sphere hierarchy naturally supplies powers associated with area (\(R^2\)) and volume (\(R^3\)), but does not, without extra structure, derive the multipliers \(360\), \(-2\), or the factor \((3\varphi)^{-5}\). The negative term also cannot arise as a positive area/volume measure; a signed or topological functional would have to be introduced and justified.

The shared exponent \(5\) is not enough to identify the two fifth-order structures:
- in \(D_5^{IV}\), five is the complex dimension and the degree of the Hua polynomial;
- in Pellis, the displayed correction contains a fifth power of \(3\varphi\).

A derivation would need to explain why the same integer enters both settings and how the relevant operators are intertwined. No such derivation is currently known.

## 6. The appropriate spectral bridge

The defensible research route is:

\[
D_5^{IV}
\longrightarrow
\begin{matrix}
\text{Bergman kernel}\\[-2pt]
\text{Hua polynomial}\\[-2pt]
\text{invariant Laplace--Beltrami operator}
\end{matrix}
\longrightarrow
\text{radial/spherical spectral data}
\longrightarrow
\text{Pellis shell problem}
\longrightarrow
\text{Q6 finite operator}.
\]

Each arrow is a separate mathematical obligation.

### 6.1 Cartan side

Fix the invariant metric and normalization on \(D_5^{IV}\). Derive the radial part of the invariant Laplace–Beltrami operator and specify the measure. The Bergman kernel has the type-IV form with exponent \(m=5\); the Hua polynomial controls a different, precise part of the domain's analytic structure. These should not be conflated.

### 6.2 Pellis side

Use the corrected shell geometry, not an unspecified “sphere mode”:
\[
R_n=R_0\varphi^{-n},\qquad
d_n=R_n-R_{n+1}=R_0\varphi^{-(n+2)}.
\]
For a three-dimensional Euclidean shell and radial \(\ell=0\) Dirichlet conditions at both boundaries,
\[
k_{n,q}=\frac{q\pi}{d_n}
=\frac{q\pi\varphi^{n+2}}{R_0},
\qquad
\omega_{n,q}=c\,k_{n,q}.
\]
This is a shell eigenvalue problem, not the spectrum of the Cartan domain. To compare it with \(D_5^{IV}\), one must first choose a radial reduction or a geometric embedding and derive the induced measure and operator. The dimensions and curvature structures differ.

### 6.3 Q6 side

Let \(A_{Q6}\) be a precisely specified self-adjoint operator on the 64-state space or on a declared invariant subspace/quotient. The Q6 quotient module gives a useful representation-theoretic decomposition, but it does not itself specify a Laplacian or a Cartan-domain representation.

A strong finite test would be to compute:
1. the characteristic and minimal polynomials of \(A_{Q6}\);
2. the multiplicities and symmetry sectors of its eigenvalues;
3. the heat trace \(\operatorname{Tr}(e^{-tA_{Q6}})\) and spectral zeta function where defined;
4. whether the Q6 operator commutes with the proposed symmetry action;
5. whether a sequence of Q6 operators admits a refinement/limit with a proven spectral correspondence to the selected Cartan or shell operator.

A single 64-state matrix can test finite algebraic identities, but cannot by itself establish continuum convergence.

## 7. A precise two-boundary question — and its limit

The decomposition \(\partial D_5^{IV}=E_1\cup E_2\) suggests a mathematically meaningful question: can a boundary operator or a boundary-value problem distinguish the smooth boundary orbit from the Shilov boundary, and can a discretization encode that distinction?

This is a better starting point than declaring \(E_1,E_2\) to be the PSU two sheets. To make the latter claim, one would need:
- an explicit involution exchanging the proposed sheets;
- a proof of its action on the chosen operator and boundary data;
- a fixed-set/throat analysis if a fixed locus is claimed;
- a metric and causal structure before using wormhole language.

No such identification is established here. The rank-two property and the two boundary orbits are **EXACT**; their physical interpretation as PSU/Anti-Twin sectors is **OPEN**.

## 8. Proposed repository verification sequence

The next computational/theorem cycle should be deliberately narrow.

**D5-A — exact Cartan data**
- Encode \(r=2,a=3,b=0,\gamma=5,d=5\).
- Expand \(\chi(s)=(s+1)_4(s+5/2)\) over \(\mathbb Q[s]\).
- Test degree five and the genus identity \(\gamma=(r-1)a+b+2\).
- Verify the unit-ball volume expression symbolically as \(\pi^5/1920\).

**D5-B — independent numerical comparison**
- Recompute Wyler and Pellis values at high precision.
- Store the absolute and relative difference.
- Label the result NUMERIC and do not treat it as a fit or physical derivation.

**D5-C — Q6 operator test**
- Select one existing Q6 operator by its actual construction; do not invent an operator solely to match \(\chi\).
- Compute its characteristic/minimal polynomial and symmetry commutant.
- Compare invariants only after the operator is frozen.

**D5-D — shell spectral test**
- Use the explicit shell boundary-value problem above.
- Compare dimensionless spectral ratios, not raw eigenvalues with arbitrary scale.
- Keep Cartan, shell and Q6 spectra in separate data files until a map is proved.

No numerical or software test is claimed by this document. The identities in Sections 2–4 are standard mathematical formulas; the comparison in Section 5 is a numerical diagnostic; the proposed crosswalk is a research programme.

## 9. Literature

1. E. Cartan, *Sur les domaines bornés homogènes de l'espace de n variables complexes*, Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg **11** (1935), 116–162. Foundational classification of bounded symmetric domains.
2. L. K. Hua, *Harmonic Analysis of Functions of Several Complex Variables in the Classical Domains*, Translations of Mathematical Monographs 6, AMS (1963). Bergman kernels and analysis on classical domains.
3. J. Faraut and A. Korányi, *Analysis on Symmetric Cones*, Oxford Mathematical Monographs (1994). Symmetric-domain and Jordan-theoretic framework.
4. Y. Hao et al., *On holomorphic isometric immersions of nonhomogeneous Kähler–Einstein manifolds into the infinite dimensional complex projective space*, Journal of Mathematical Analysis and Applications **423** (2015), 547–560. Table of Cartan-domain parameters and Hua polynomial.
5. *Bergman-Harmonic Functions on Classical Domains*, International Mathematics Research Notices (2021), 17220 ff. Type-IV Lie ball, rank-two boundary stratification and Shilov boundary.
6. U. S. Rakhmonov and J. Sh. Abdullayev, *On Volumes of Matrix Ball of Third Type and Generalized Lie Balls*, Mathematics **29** (2019), no. 4, 548–557, DOI: 10.20537/vm190406. Volume formula for the Lie ball.
7. B. Robertson, “Wyler's Expression for the Fine-Structure Constant \(\alpha\),” Physical Review Letters **27** (1971), 1545, DOI: 10.1103/PhysRevLett.27.1545. Radius-normalization critique.
8. S. Pellis, “Fine-Structure Constant via the Golden Spheres Resonance,” SSRN 5473588 (2025), DOI: 10.2139/ssrn.5473588. Source of the GSR hierarchy and core expression; see the separate full-text audit in this repository.

## 10. Final status

- **EXACT:** Cartan parameters of \(D_5^{IV}\); Hua polynomial; rank-two boundary stratification; unit-ball volume formula.
- **NUMERIC:** Wyler value, Pellis value, and their difference.
- **CONDITIONAL:** Pellis radial shell spectrum under the stated decreasing-radius convention and Dirichlet boundary conditions.
- **OPEN:** a Cartan-to-shell operator map; a shell-to-Q6 intertwiner or convergence theorem; a derivation of Pellis coefficients; a physical identification of the Cartan boundary strata with PSU/Anti-Twin sheets; a first-principles derivation of \(\alpha\).

The central conclusion is deliberately conservative: \(D_5^{IV}\) supplies a precise rank-two, five-complex-dimensional analytic geometry and a degree-five Hua polynomial. Pellis supplies a distinct golden-radial ansatz. Q6 supplies a finite representation-theoretic state space. Their connection becomes mathematics only when the proposed operator maps and spectral statements are constructed and tested.
