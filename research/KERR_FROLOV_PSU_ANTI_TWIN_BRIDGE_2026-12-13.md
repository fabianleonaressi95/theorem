# Kerr–Frolov–PSU: a reproducible research bridge

**Date:** 2026-12-13  
**Status:** OPEN — research specification; no PSU–Anti-Twin rotating solution is claimed.  
**Scope:** Kerr–Schild geometry, the nonlocal Kerr construction of Frolov–Pinedo Soto, a horizon-shift boundary-value problem, and the proposed interface to Fibonacci coronas and Q6.

## 1. Epistemic boundary

This note separates four objects that must not be conflated:

1. The exact vacuum Kerr metric of general relativity.
2. The nonlocal Kerr–Schild metric constructed by Frolov and Pinedo Soto (FPS) from a nonlocal modification of a flat-space Poisson problem.
3. The first-order boundary-value problem (BVP) for the displacement of the FPS event horizon when the nonlocal correction is small.
4. A future two-ended PSU–Anti-Twin geometry with a throat and a possible rotating connection.

FPS explicitly state that their constructed metric is **not** a solution of the full fundamental nonlinear nonlocal-gravity equations. Their horizon displacement is a perturbative result. It is not a wormhole construction and does not establish a regular throat or a two-ended extension.

Repository status: **OPEN**. No theorem-register promotion is justified by this note.

## 2. Kerr and Kerr–Schild variables

Set (G=c=1). For Kerr mass (M) and angular momentum per unit mass (a=J/M), define
[
\Sigma=r^2+a^2\cos^2\theta=r^2+y^2,\qquad y=a\cos\theta,
]
[
\Delta_K=r^2-2Mr+a^2.
]
The classical horizons are
[
r_\pm=M\pm\sqrt{M^2-a^2},\qquad |a|\le M.
]
The Kerr–Schild representation is
[
g_{\mu\nu}=\eta_{\mu\nu}+\Phi\,l_\mu l_\nu,
]
where (l) is the shear-free null Kerr congruence. In the local Kerr limit,
[
\Phi_0=\frac{2Mr}{r^2+y^2}.
]

The oblate coordinates used by FPS are related to cylindrical coordinates by
[
\rho=\sqrt{r^2+a^2}\sin\theta,\qquad z=r\cos\theta.
]
Thus a constant-(r) surface is an oblate spheroid in the auxiliary flat spatial geometry. The expression (r_n^2+a^2\cos^2\theta) is the Kerr scalar (\Sigma), not by itself a complete specification of an embedded corona or of its induced metric.

## 3. Nonlocal potential in the FPS model

FPS replace the flat Laplacian in the complex-shifted point-source problem by a nonlocal operator:
[
f(\Delta)\Delta G=\delta,\qquad
f(\Delta)=\exp[(-\ell^2\Delta)^N].
]
Here (N\) is a positive integer and the branch/complex-source prescription is part of their construction. The potential is obtained from the real part of the corresponding Green function. For their displayed construction,
[
\Phi=\mu\,\Re\!\left(\frac{\operatorname{erf}(\zeta)}{\zeta}\right),
\qquad \mu=\frac{M}{\ell},
]
with a piecewise definition of (\zeta) across the surface (r=|y|). The nonlocal correction is written (\Phi=\Phi_0+\Psi).

At the Kerr ring (r=y=0), their model gives
[
\Phi_{\rm ring}=\frac{2\mu}{\sqrt{\pi}},
]
finite and independent of (a). This is a statement about the **potential** in this model; it is not, on its own, a proof that every curvature invariant of the full geometry is regular.

For the horizon perturbation below, the relevant exterior branch is
[
\zeta_H(x)=\frac{r_H+i a x}{2\ell},\qquad x=\cos\theta,
\]
because (r_H>|a x|) for a subextremal Kerr horizon. Hence
[
\Psi_H(x)=-\mu\,\Re\!\left[
\frac{\operatorname{erfc}(\zeta_H(x))}{\zeta_H(x)}
\right].
]
The formula is to be evaluated with a numerically stable complex complementary error function.

## 4. FPS first-order horizon-shift BVP

Let
[
b=\sqrt{M^2-a^2},\qquad r_H=M+b,
\qquad r_{H,\ell}=r_H+h(y).
]
To leading order in the small nonlocal correction, FPS derive
[
\frac{d}{dy}\left[(a^2-y^2)\frac{dh}{dy}\right]
-(\alpha+\widetilde\beta y^2)h
=\varpi\Psi,
\tag{1}
]
where
[
\alpha=\frac{b}{4M^2r_H^2}
\left[M(4M^2+7Mb+4b^2)+b^3\right],
\]
[
\widetilde\beta=\frac{b^2}{4M^2r_H^2},\qquad
\varpi=-\frac{r_H^2+y^2}{2b}
(\alpha+\widetilde\beta y^2).
]

For numerical work use the dimensionless variables
[
\chi=\frac{a}{M},\quad \widehat b=\sqrt{1-\chi^2},
\quad x=\cos\theta=\frac ya,\quad
\widehat h=\frac hM.
]
Then the BVP is
[
\frac{d}{dx}\left[(1-x^2)\frac{d\widehat h}{dx}\right]
-(\alpha+\beta x^2)\widehat h=F(x),
\tag{2}
]
with
[
\alpha=\frac{\widehat b}{4(1+\widehat b)^2}
(4+7\widehat b+4\widehat b^2+\widehat b^3),
]
[
\beta=\frac{\widehat b^2(1-\widehat b^2)}
{4(1+\widehat b)^2},
]
[
F(x)=-\frac{(1+\widehat b)^2+
(1-\widehat b^2)x^2}{2\widehat b}
(\alpha+\beta x^2)\Psi_H(x).
]
For the even solution, impose the equatorial condition
[
\widehat h'(0)=0.
]
Regularity at the symmetry axis is not a naive Dirichlet condition. FPS obtain the endpoint relation
[
\left[
\widehat h'(x)+\frac14(\alpha+\beta)\widehat h(x)
-\frac14F(x)
\right]_{x=1}=0.
\tag{3}
]
The solution on (x\in[0,1]) extends evenly to the other hemisphere.

**Numerical caution:** (\chi\to1) sends (\widehat b\to0), so the displayed perturbative coefficients and source representation require a separate near-extremal analysis. Do not silently include the extremal endpoint in a solver validated only for subextremal spins.

## 5. Benchmark spin grid and exact derived parameters

Use the dimensionless grid
[
\chi=0,\ 0.3,\ 0.5,\ 0.7,\ 0.9.
]
For each value, compute (r_H/M=1+\sqrt{1-\chi^2}), (\widehat b), (\alpha), and (\beta) from the exact formulas above. These are geometric coefficients, not a computed horizon spectrum. Direct evaluation of the displayed closed formulas gives:

| \\(\\chi=a/M\\) | \\(\\widehat b\\) | \\(r_H/M\\) | \\(\\alpha\\) | \\(\\beta\\) |
|---:|---:|---:|---:|---:|
| 0.0 | 1.000000000 | 2.000000000 | 1.000000000 | 0.000000000 |
| 0.3 | 0.953939201 | 1.953939201 | 0.948576275 | 0.005362926 |
| 0.5 | 0.866025404 | 1.866025404 | 0.852563509 | 0.013461894 |
| 0.7 | 0.714142843 | 1.714142843 | 0.692880445 | 0.021262398 |
| 0.9 | 0.435889894 | 1.435889894 | 0.417228833 | 0.018661062 |

The table is a numerical evaluation of the analytic coefficients only; it is **not** a solution of the horizon-shift BVP, an eigenvalue spectrum, or a throat-matching calculation. The BVP outputs should be reported only after convergence tests in angular resolution and in the small parameter controlling (\\Psi_H).

Required numerical diagnostics:
- BVP residual in the interior and both endpoint conditions;
- convergence under at least three angular resolutions;
- comparison with the local limit (\ell/M\to0), for which (\Psi_H\to0) and (\widehat h\to0);
- parity check (\widehat h(-x)=\widehat h(x));
- sensitivity to the stable evaluation of (\operatorname{erfc}(z)).

The GF1 first-order horizon-shift BVP has now been solved numerically for the benchmark grid documented in §11. These results remain perturbative model calculations, not a solution of the full nonlocal field equations.

## 6. Important symmetry obstruction: (a\) versus (-a)

Equation (2) depends on the spin through (\chi^2), (\widehat b), and (\beta), and the horizon source depends on (a) through (\zeta_H=(r_H+i a x)/(2\ell)). Under simultaneous reversal (a\mapsto-a), (x\mapsto-x), the even horizon-shift problem is unchanged. Therefore this scalar BVP cannot by itself distinguish two caps with equal and opposite spin.

The proposed comparison
[
(a_+,a_-)=(a,a)\quad\hbox{versus}\quad(a,-a)
]
must be made using orientation-sensitive data at the gluing surface: tetrad orientation, the sign convention for the axial Killing field, the pullback of the connection, and azimuthal/holonomy transport. A difference in (g_{t\varphi}) is coordinate- and orientation-convention-sensitive; the comparison must specify a common oriented throat chart and matching map before assigning physical meaning to a sign flip.

This is a central test for PSU–Anti-Twin, but remains **OPEN**.

## 7. Fibonacci coronas: proposed discretization, not a Kerr result

The previously proposed radial benchmark
[
r_n=r_0\frac{F_{3+n}}{F_3}
\quad\Rightarrow\quad
r_n/r_0=1,\ 1.5,\ 2.5,\ 4,\ 6.5
]
is a chosen sampling sequence. It is not derived from Kerr or FPS. In oblate coordinates, constant-(r_n) surfaces can be sampled using
[
\rho_{n,j}=\sqrt{r_n^2+a^2}\sin\theta_j,
\qquad z_{n,j}=r_n\cos\theta_j.
]
A triangulation must use the induced/ambient metric consistently; simply inserting (\Sigma_n=r_n^2+a^2\cos^2\theta) into a spherical FEM mass matrix is not a justified Kerr discretization.

The square-to-two-triangle decomposition can define the combinatorial mesh, but the metric weights, face areas, cotangents, and boundary terms must be computed in the chosen oblate geometry. A convergence study against the continuum axisymmetric BVP is required before coupling to the radial corona index.

## 8. Q6 interface: a hypothesis to test, not a built-in identification

Retain the Q6 decomposition
[
64=1+7+7+49
]
as the proposed discrete state-space organization. Do not identify the 49-dimensional mixed sector with Kerr rotation by dimension counting. A valid bridge requires:
1. an explicit map between the Q6 basis and functions/sections on the triangulated oblate domain;
2. a stated inner product and mass matrix;
3. a Galerkin or other explicitly defined projection;
4. measured leakage between the (1,7,7,49) sectors under the projected operator;
5. convergence and basis-change tests.

The scalar horizon-shift operator is axisymmetric and even in (x); it does not encode the full azimuthal frame-dragging dynamics. A Q6 representation of rotation must include the axial/azimuthal sector and orientation data, not only the scalar (h(x)).

## 9. PSU–Anti-Twin matching problem

A rotating two-ended geometry cannot be obtained by merely setting (a_-=-a_+) in two copies of Kerr. A future construction must specify:
- the two manifolds and the throat hypersurface;
- the induced metric and extrinsic curvature on each side;
- the orientation-reversing or orientation-preserving identification map;
- the tetrad and spin-connection matching conditions;
- whether torsion is present and which field equations determine it;
- the matter/energy condition or modified-gravity source supporting the throat;
- regularity of curvature and connection invariants;
- asymptotic charges and the normalization of the two axial Killing fields.

Only after these choices can one compute junction residuals and decide whether the two caps carry concordant or opposite angular momentum in a coordinate-invariant sense.

## 10. Verification status and next deliverables

| Item | Status |
|---|---|
| Kerr identities and oblate coordinates | STANDARD |
| FPS nonlocal Kerr–Schild construction | LITERATURE RESULT; not a full nonlinear field-equation solution |
| FPS horizon-shift ODE and endpoint conditions | LITERATURE RESULT; first-order perturbative BVP |
| GF1 horizon-shift BVP on the five-spin grid, \u03bc=3,4 | NUMERIC; convergence-tested; see §11 and CSV |
| Fibonacci-oblate FEM operator | OPEN |
| Q6 (1+7+7+49) operator projection | OPEN |
| Opposite-spin two-cap throat matching | OPEN |
| Regular rotating PSU–Anti-Twin solution | OPEN |

### Acceptance criteria for a future implementation

A computational contribution may be labelled **NUMERIC** only after it includes executable source, pinned numerical dependencies, test cases, convergence data, and machine-readable output. A symbolic identity may be labelled **PROVED** only with its assumptions and derivation. No numerical fit or finite-resolution spectrum is a proof of a physical wormhole.


## 11. Reproducible GF1 horizon-shift calculation (NUMERIC)

The FPS equations (99), (103), (104), (106), and (110) were implemented directly for the GF1 model. In dimensionless variables, for \(0<\chi<1\),
\[
\zeta(x)=\frac{\mu}{2}\left[(1+\widehat b)+i\chi x\right],
\quad
f(x)=\frac{\mu}{2\widehat b}
\left[(1+\widehat b)^2+\chi^2x^2\right]
\Re\left(\frac{\operatorname{erfc}(\zeta)}{\zeta}\right),
\]
\[
F(x)=(\alpha+\beta x^2)f(x).
\]
We solved the equivalent half-domain equation in \(\theta\in[\varepsilon,\pi/2]\):
\[
h_{\theta\theta}+\cot\theta\,h_\theta
-(\alpha+\beta\cos^2\theta)h
=F(\cos\theta),
\]
with equatorial evenness \(h_\theta(\pi/2)=0\) and the FPS axis regularity condition (106) imposed at \(\theta=\varepsilon\) using \(h_x=-h_\theta/\sin\theta\). The calculation uses \(\varepsilon=10^{-5}\), SciPy `solve_bvp`, tolerance \(10^{-8}\), and initial meshes of 80, 160, and 320 points. The \(\chi=0\) row is the analytic spherical limit \(h=-2\operatorname{erfc}(\mu)\).

### Computed horizon displacement

All entries are \(h/M\). “Pole” denotes the regular-axis limit and “equator” the value at \(\theta=\pi/2\).

| \(\mu=M/\ell\) | \(a/M\) | \(h_{pole}/M\) | \(h_{eq}/M\) | Range of \(h/M\) |
|---:|---:|---:|---:|---:|
| 3 | 0.0 | -4.4180994e-5 | -4.4180994e-5 | constant |
| 3 | 0.3 | 3.7948991e-5 | 4.9928485e-6 | [4.99285e-6, 3.79490e-5] |
| 3 | 0.5 | -9.0427963e-5 | -6.1363645e-5 | [-9.65879e-5, -5.98878e-5] |
| 3 | 0.7 | -2.4805830e-4 | -7.7727341e-5 | [-2.48058e-4, -5.91807e-5] |
| 3 | 0.9 | 3.2408508e-3 | 1.6255399e-3 | [1.62554e-3, 3.24085e-3] |
| 4 | 0.0 | -3.0834516e-8 | -3.0834516e-8 | constant |
| 4 | 0.3 | 1.6684764e-7 | 4.2183670e-8 | [4.21837e-8, 1.66848e-7] |
| 4 | 0.5 | -5.9086185e-7 | -2.6527460e-7 | [-5.90862e-7, -2.65268e-7] |
| 4 | 0.7 | 3.2127672e-6 | 1.6483386e-6 | [1.64834e-6, 3.21277e-6] |
| 4 | 0.9 | 1.7784203e-5 | 2.5167293e-5 | [1.77842e-5, 3.19426e-5] |

### Numerical checks

- The largest reported maximum collocation RMS residual over the nonzero-spin cases is \(1.00\times10^{-8}\), consistent with the requested BVP tolerance.
- The largest absolute change in the sampled profile between the 160- and 320-point initial meshes is below \(8.0\times10^{-13}\) for \(\mu=3\) and below \(7.1\times10^{-14}\) for \(\mu=4\).
- For \((\chi,\mu)=(0.9,3)\), varying the polar cutoff from \(10^{-4}\) to \(10^{-6}\) changes the pole value from \(3.24085030\times10^{-3}\) to \(3.24085082\times10^{-3}\), supporting endpoint-cutoff stability at the displayed precision.
- The local limit is consistent: as \(\mu=M/\ell\to\infty\), the complementary-error-function source tends to zero and the displacement tends to zero.

Machine-readable results: `research/data/FPS_KERR_HORIZON_SHIFT_GF1_2026-12-13.csv`. Reproduction script: `scripts/audit_fps_kerr_horizon_shift.py`.

**Interpretation limit:** these are numerical solutions of the FPS *linearized, first-order horizon-shift BVP* for a prescribed GF1 nonlocal Kerr–Schild potential. They are not the spectrum of a Kerr operator, not a solution of the exact infinite-derivative nonlinear gravity equations, and not a PSU–Anti-Twin throat. The scalar result remains even under spin reversal and cannot distinguish co-rotating from counter-rotating caps.


## References

1. V. P. Frolov and J. Pinedo Soto, “Nonlocal Modification of the Kerr Metric,” *Symmetry* **15** (2023), 1771. DOI: [10.3390/sym15091771](https://doi.org/10.3390/sym15091771); arXiv: [2308.00114](https://arxiv.org/abs/2308.00114). In particular, §§2–5 and Eq. (102)–(106).
2. L. Buoninfante, A. S. Cornell, G. Harmsen, A. S. Koshelev, G. Lambiase, J. Marto, and A. Mazumdar, “Towards nonsingular rotating compact object in ghost-free infinite derivative gravity,” *Phys. Rev. D* **98** (2018), 084041. DOI: [10.1103/PhysRevD.98.084041](https://doi.org/10.1103/PhysRevD.98.084041); arXiv: [1807.08896](https://arxiv.org/abs/1807.08896).
3. A. S. Cornell, G. Harmsen, G. Lambiase, and A. Mazumdar, “Rotating metric in nonsingular infinite derivative theories of gravity,” *Phys. Rev. D* **97** (2018), 104006. DOI: [10.1103/PhysRevD.97.104006](https://doi.org/10.1103/PhysRevD.97.104006).

---
**Repository classification:** research specification / OPEN. No new theorem, physical prediction, or validated numerical spectrum is claimed.
